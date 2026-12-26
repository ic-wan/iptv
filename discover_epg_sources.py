#!/usr/bin/env python3
"""Discover public Indonesian XMLTV EPG files and keep only sources with schedules."""

import gzip
import json
import os
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUTPUT_FILE = "epg_discovered.txt"
API_ROOT = "https://api.github.com"
SEARCH_QUERIES = (
    "epg indonesia in:name,description",
    "xmltv indonesia in:name,description",
    "indonesia epg xmltv",
)
MAX_REPOSITORIES = 10
MAX_FILES_PER_REPOSITORY = 4
MAX_DISCOVERED_SOURCES = 20
MAX_FILE_SIZE = 15 * 1024 * 1024
USER_AGENT = "ic-wan-iptv-epg-discovery/1.0"
INDONESIAN_NAMES = (
    "rcti", "sctv", "indosiar", "mnctv", "antv", "trans7",
    "transtv", "metro tv", "tvone", "kompas tv", "tvri",
    "jaktv", "jtv", "garuda tv", "cnbc indonesia", "cnn indonesia",
)


def request_bytes(url, token=None, limit=MAX_FILE_SIZE):
    headers = {
        "Accept": "application/vnd.github+json" if "api.github.com" in url else "*/*",
        "User-Agent": USER_AGENT,
    }
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
        headers["X-GitHub-Api-Version"] = "2022-11-28"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read(limit + 1)


def request_json(url, token=None):
    payload = request_bytes(url, token)
    return json.loads(payload.decode("utf-8"))


def raw_file_url(owner, repo, branch, path):
    return (
        "https://raw.githubusercontent.com/"
        f"{owner}/{repo}/{urllib.parse.quote(branch, safe='/')}/"
        f"{urllib.parse.quote(path, safe='/')}"
    )


def is_indonesian_epg(payload):
    if payload[:2] == b"\x1f\x8b":
        try:
            payload = gzip.decompress(payload)
        except OSError:
            return False
    try:
        root = ET.fromstring(payload)
    except ET.ParseError:
        return False
    if root.tag.split("}")[-1] != "tv":
        return False

    channels = root.findall("channel")
    programmes = root.findall("programme")
    if not channels or not programmes:
        return False

    for channel in channels:
        channel_id = (channel.get("id") or "").casefold()
        display_names = " ".join(
            (node.text or "").casefold() for node in channel.findall("display-name")
        )
        if re.search(r"(?:^|[.@])id(?:@[^.]*)?$", channel_id):
            return True
        if any(name in display_names for name in INDONESIAN_NAMES):
            return True
    return False


def merge_sources(existing, found, limit):
    """Keep previously accepted sources first; append new unique sources up to the cap."""
    merged = []
    seen = set()
    for url in list(existing) + sorted(found):
        if url and url not in seen:
            seen.add(url)
            merged.append(url)
        if len(merged) >= limit:
            break
    return merged


def discover(token=None):
    existing = []
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, encoding="utf-8") as handle:
            existing = [line.strip() for line in handle
                        if line.strip() and not line.lstrip().startswith("#")]

    repositories = {}
    for query in SEARCH_QUERIES:
        search_url = API_ROOT + "/search/repositories?" + urllib.parse.urlencode({
            "q": query, "sort": "updated", "per_page": 20,
        })
        try:
            result = request_json(search_url, token)
        except Exception as exc:
            print(f"[WARN] Pencarian EPG gagal ({query}): {exc}")
            continue
        for item in result.get("items", []):
            if item.get("archived") or not item.get("default_branch"):
                continue
            full_name = item.get("full_name", "")
            if full_name:
                repositories[full_name] = item
            if len(repositories) >= MAX_REPOSITORIES:
                break
        if len(repositories) >= MAX_REPOSITORIES:
            break

    found = set()
    for full_name, item in list(repositories.items())[:MAX_REPOSITORIES]:
        owner, repo = full_name.split("/", 1)
        branch = item["default_branch"]
        tree_url = (
            f"{API_ROOT}/repos/{owner}/{repo}/git/trees/"
            f"{urllib.parse.quote(branch, safe='')}?recursive=1"
        )
        try:
            tree = request_json(tree_url, token)
        except Exception as exc:
            print(f"[WARN] Tree EPG gagal {full_name}: {exc}")
            continue
        if tree.get("truncated"):
            continue

        candidates = [
            node for node in tree.get("tree", [])
            if node.get("type") == "blob"
            and node.get("path", "").lower().endswith((".xml", ".xml.gz"))
            and 0 < node.get("size", 0) <= MAX_FILE_SIZE
            and re.search(r"(epg|xmltv|indonesia|indo|(?:^|[/_.-])id(?:[/_.-]|$))",
                          node.get("path", "").casefold())
        ]
        candidates.sort(key=lambda node: node.get("path", "").casefold())

        accepted = 0
        for node in candidates:
            if accepted >= MAX_FILES_PER_REPOSITORY or len(found) >= MAX_DISCOVERED_SOURCES:
                break
            url = raw_file_url(owner, repo, branch, node["path"])
            try:
                payload = request_bytes(url, limit=MAX_FILE_SIZE)
                if len(payload) > MAX_FILE_SIZE:
                    continue
                if is_indonesian_epg(payload):
                    found.add(url)
                    accepted += 1
                    print(f"[FOUND] {full_name}/{node['path']}")
            except Exception as exc:
                print(f"[WARN] File EPG dilewati {url}: {exc}")

    merged = merge_sources(existing, found, MAX_DISCOVERED_SOURCES)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write("# Automatically discovered Indonesian XMLTV sources with schedules\n")
        handle.write("\n".join(merged) + "\n")

    print(f"Repositori kandidat : {len(repositories)}")
    print(f"Sumber EPG baru     : {len(found)}")
    print(f"Sumber tersimpan    : {len(merged)}")


if __name__ == "__main__":
    discover(os.environ.get("GITHUB_TOKEN"))
