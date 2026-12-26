#!/usr/bin/env python3
"""Discover public GitHub M3U playlists related to Indonesia and validate their contents."""

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

OUTPUT_FILE = "m3u_discovered.txt"
API_ROOT = "https://api.github.com"
SEARCH_QUERIES = (
    "iptv indonesia in:name,description",
    "iptv indo in:name,description",
    "indonesia m3u in:name,description",
)
MAX_REPOSITORIES = 12
MAX_FILES_PER_REPOSITORY = 4
MAX_DISCOVERED_SOURCES = 30
MAX_FILE_SIZE = 5 * 1024 * 1024
USER_AGENT = "ic-wan-iptv-source-discovery/1.0"


def request_json(url, token=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))


def request_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=25) as response:
        return response.read(MAX_FILE_SIZE + 1).decode("utf-8-sig", errors="replace")


def raw_file_url(owner, repo, branch, path):
    encoded_path = urllib.parse.quote(path, safe="/")
    encoded_branch = urllib.parse.quote(branch, safe="/")
    return f"https://raw.githubusercontent.com/{owner}/{repo}/{encoded_branch}/{encoded_path}"


def is_indonesian_playlist(content):
    if "#EXTM3U" not in content[:4096]:
        return False
    explicit_markers = 0
    name_markers = (
        "indonesia", "rcti", "sctv", "indosiar", "mnctv", "antv",
        "trans7", "transtv", "metro tv", "tvone", "kompas tv",
        "tvri", "jaktv", "jtv", "bali tv", "nusantara tv",
        "garuda tv", "daai tv", "rodja", "sangaji", "stara tv",
    )
    for line in content.splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
        country = attrs.get("tvg-country", "").casefold()
        tvg_id = attrs.get("tvg-id", "").casefold()
        name = line.rsplit(",", 1)[-1].casefold() if "," in line else ""
        if country in {"id", "ind", "indonesia"}:
            explicit_markers += 1
        elif re.search(r"(?:^|[.@])id(?:@[^.]*)?$", tvg_id):
            explicit_markers += 1
        elif any(marker in name for marker in name_markers):
            explicit_markers += 1
        if explicit_markers >= 2:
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
        url = API_ROOT + "/search/repositories?" + urllib.parse.urlencode({
            "q": query, "sort": "updated", "per_page": 20,
        })
        try:
            result = request_json(url, token)
        except Exception as exc:
            print(f"[WARN] Pencarian repositori gagal ({query}): {exc}")
            continue
        for item in result.get("items", []):
            if item.get("archived") or not item.get("default_branch"):
                continue
            full_name = item.get("full_name", "")
            if full_name and full_name != "iptv-org/iptv":
                repositories[full_name] = item
            if len(repositories) >= MAX_REPOSITORIES:
                break
        if len(repositories) >= MAX_REPOSITORIES:
            break

    found = set()
    for full_name, item in list(repositories.items())[:MAX_REPOSITORIES]:
        owner, repo = full_name.split("/", 1)
        branch = item["default_branch"]
        tree_url = f"{API_ROOT}/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(branch, safe='')}?recursive=1"
        try:
            tree = request_json(tree_url, token)
        except Exception as exc:
            print(f"[WARN] Gagal membaca tree {full_name}: {exc}")
            continue
        if tree.get("truncated"):
            print(f"[WARN] Tree terlalu besar, dilewati: {full_name}")
            continue

        candidates = [
            node for node in tree.get("tree", [])
            if node.get("type") == "blob"
            and node.get("path", "").lower().endswith(".m3u")
            and 0 < node.get("size", 0) <= MAX_FILE_SIZE
        ]
        candidates.sort(key=lambda node: (
            0 if re.search(r"(?:^|[/_.-])(id|indo|indonesia)(?:$|[/_.-])",
                           node.get("path", "").casefold()) else 1,
            node.get("path", "").casefold(),
        ))

        accepted = 0
        for node in candidates:
            if accepted >= MAX_FILES_PER_REPOSITORY or len(found) >= MAX_DISCOVERED_SOURCES:
                break
            url = raw_file_url(owner, repo, branch, node["path"])
            try:
                content = request_text(url)
                if len(content.encode("utf-8")) > MAX_FILE_SIZE:
                    continue
                if is_indonesian_playlist(content):
                    found.add(url)
                    accepted += 1
                    print(f"[FOUND] {full_name}/{node['path']}")
            except Exception as exc:
                print(f"[WARN] File sumber dilewati {url}: {exc}")

    # Keep the last known discovery set if GitHub search is temporarily unavailable.
    merged = merge_sources(existing, found, MAX_DISCOVERED_SOURCES)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write("# Automatically discovered and content-checked M3U sources\n")
        handle.write("\n".join(merged) + "\n")

    print(f"Repositori kandidat : {len(repositories)}")
    print(f"Sumber baru         : {len(found)}")
    print(f"Sumber tersimpan    : {len(merged)}")


if __name__ == "__main__":
    discover(os.environ.get("GITHUB_TOKEN"))
