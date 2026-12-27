#!/usr/bin/env python3
"""Build a compact XMLTV EPG containing only mapped channels with usable schedules."""

import gzip
import io
import os
import re
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from difflib import SequenceMatcher

M3U_FILE = "ich-iptv.m3u"
OUTPUT_EPG = "epg-ich.xml.gz"
SOURCE_FILE = "epg_source.txt"
USER_AGENT = "Mozilla/5.0 (compatible; ic-wan-iptv-epg/1.0)"
TIMEOUT = 35


def load_sources(path):
    sources = []
    for source_path in (path, "epg_discovered.txt"):
        try:
            with open(source_path, encoding="utf-8") as handle:
                for line in handle:
                    url = line.strip()
                    if url and not url.startswith("#") and url not in sources:
                        sources.append(url)
        except FileNotFoundError:
            if source_path == path:
                print(f"[ERROR] Tidak dapat membaca {path}")
        except OSError as exc:
            print(f"[WARN] Tidak dapat membaca {source_path}: {exc}")
    return sources


def normalize_name(value):
    value = (value or "").casefold()
    value = re.sub(r"\([^)]*\)|\[[^]]*\]", " ", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return " ".join(value.split())


def parse_m3u_channels(path):
    channels = []
    current = None
    with open(path, encoding="utf-8-sig") as handle:
        for raw in handle:
            line = raw.strip()
            if line.startswith("#EXTINF:"):
                current = line
                continue
            if current and line and not line.startswith("#"):
                attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', current))
                name = attrs.get("tvg-name") or current.rsplit(",", 1)[-1].strip()
                channels.append({
                    "id": attrs.get("tvg-id", "").strip(),
                    "name": name.strip(),
                    "normalized": normalize_name(name),
                })
                current = None
    return channels


def parse_xmltv_time(value):
    """Return an aware datetime, or None for malformed XMLTV timestamps."""
    if not value:
        return None
    match = re.match(r"^(\d{14})(?:\s*([+-]\d{4}))?$", value.strip())
    if not match:
        return None
    try:
        dt = datetime.strptime(match.group(1), "%Y%m%d%H%M%S")
        offset = match.group(2)
        if offset:
            sign = 1 if offset[0] == "+" else -1
            minutes = sign * (int(offset[1:3]) * 60 + int(offset[3:5]))
            from datetime import timedelta
            dt = dt.replace(tzinfo=timezone(timedelta(minutes=minutes)))
        else:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        return None


def download_xmltv(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        payload = response.read()
    if payload[:2] == b"\x1f\x8b" or url.lower().split("?", 1)[0].endswith(".gz"):
        payload = gzip.decompress(payload)
    root = ET.fromstring(payload)
    if root.tag != "tv":
        raise ValueError("root XML bukan <tv>")
    return root



def is_usable_programme(programme, now):
    start = parse_xmltv_time(programme.get("start"))
    stop = parse_xmltv_time(programme.get("stop"))
    has_title = any((node.text or "").strip()
                    for node in programme.findall("title"))
    return bool(start and stop and stop > start and stop > now + timedelta(minutes=5) and has_title)

def map_source_channels(source_channels, m3u_channels):
    """Exact tvg-id first; exact normalized name next; conservative unique fuzzy last."""
    def candidate_key(candidate):
        return candidate["id"].casefold() if candidate["id"] else candidate["normalized"]

    m3u_by_id = defaultdict(dict)
    m3u_by_name = defaultdict(dict)
    for item in m3u_channels:
        key = candidate_key(item)
        if item["id"]:
            m3u_by_id[item["id"].casefold()][key] = item
        if item["normalized"]:
            m3u_by_name[item["normalized"]][key] = item

    mapping = {}
    used_m3u_ids = set()
    for source in source_channels:
        source_id = (source.get("id") or "").strip()
        if not source_id:
            continue
        source_names = [
            normalize_name(node.text)
            for node in source.findall("display-name")
            if node.text and normalize_name(node.text)
        ]
        target = None

        # Multiple stream variants often intentionally share one tvg-id.
        exact_id = m3u_by_id.get(source_id.casefold(), {})
        if len(exact_id) == 1:
            target = next(iter(exact_id.values()))

        if target is None:
            exact_names = {}
            for name in source_names:
                exact_names.update(m3u_by_name.get(name, {}))
            if len(exact_names) == 1:
                target = next(iter(exact_names.values()))

        if target is None and source_names:
            candidates = {}
            for candidate in m3u_channels:
                key = candidate_key(candidate)
                if not key or not candidate["normalized"]:
                    continue
                score = max(SequenceMatcher(None, name, candidate["normalized"]).ratio()
                            for name in source_names)
                if score >= 0.96:
                    previous = candidates.get(key)
                    if previous is None or score > previous[0]:
                        candidates[key] = (score, candidate)
            ranked = sorted(candidates.values(), key=lambda item: item[0], reverse=True)
            if ranked and (len(ranked) == 1 or ranked[0][0] - ranked[1][0] >= 0.04):
                target = ranked[0][1]

        if target:
            target_key = candidate_key(target)
            target_tvg_id = target["id"].strip()
            if target_key and target_tvg_id and target_key not in used_m3u_ids:
                mapping[source_id] = (source, target_tvg_id)
                used_m3u_ids.add(target_key)
    return mapping


def generate_filtered_epg():
    sources = load_sources(SOURCE_FILE)
    if not sources:
        raise RuntimeError("Daftar sumber EPG kosong; output lama dipertahankan.")

    channels = parse_m3u_channels(M3U_FILE)
    if not channels:
        raise RuntimeError("Playlist tidak memiliki channel; output lama dipertahankan.")

    now = datetime.now(timezone.utc)
    merged_channels = {}
    merged_programmes = defaultdict(dict)
    source_stats = []

    for url in sources:
        try:
            root = download_xmltv(url)
            source_map = map_source_channels(root.findall("channel"), channels)
            source_programmes = 0
            source_nonempty = set()

            for programme in root.findall("programme"):
                source_channel_id = (programme.get("channel") or "").strip()
                if source_channel_id not in source_map:
                    continue
                if not is_usable_programme(programme, now):
                    continue

                source_channel, target_tvg_id = source_map[source_channel_id]
                # EPG IDs must match the playlist tvg-id even when the source
                # was matched by channel name rather than by an exact ID.
                output_programme = ET.fromstring(ET.tostring(programme, encoding="utf-8"))
                output_programme.set("channel", target_tvg_id)
                key = (target_tvg_id, programme.get("start", ""),
                       programme.get("stop", ""),
                       "|".join((n.text or "").strip()
                                for n in programme.findall("title")))
                merged_programmes[target_tvg_id][key] = output_programme
                source_nonempty.add(target_tvg_id)
                source_programmes += 1

            for target_tvg_id in source_nonempty:
                source_channel = next(
                    source for source, mapped_id in source_map.values()
                    if mapped_id == target_tvg_id
                )
                output_channel = ET.fromstring(ET.tostring(source_channel, encoding="utf-8"))
                output_channel.set("id", target_tvg_id)
                merged_channels[target_tvg_id] = output_channel
            source_stats.append((url, len(source_map), source_programmes))
            print(f"[OK] {url}: {len(source_map)} channel cocok, "
                  f"{source_programmes} jadwal valid dan belum kedaluwarsa.")
        except Exception as exc:
            print(f"[WARN] Sumber dilewati: {url} ({exc})")

    active_ids = {channel_id for channel_id, programmes in merged_programmes.items()
                  if programmes}
    if not active_ids:
        raise RuntimeError("Tidak ditemukan jadwal EPG aktif yang valid; output lama tidak ditimpa.")

    output = ET.Element("tv")
    # Include only channel nodes that actually have at least one retained programme.
    for channel_id in sorted(active_ids):
        channel = merged_channels[channel_id]
        output.append(channel)

    total_programmes = 0
    for channel_id in sorted(active_ids):
        for programme in sorted(
            merged_programmes[channel_id].values(),
            key=lambda item: (item.get("start", ""), item.get("stop", "")),
        ):
            output.append(programme)
            total_programmes += 1

    xml_bytes = ET.tostring(output, encoding="utf-8", xml_declaration=True)
    output_path = os.path.abspath(OUTPUT_EPG)
    fd, temp_path = tempfile.mkstemp(prefix="epg-", suffix=".xml.gz",
                                     dir=os.path.dirname(output_path))
    try:
        with os.fdopen(fd, "wb") as raw:
            with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as compressed:
                compressed.write(xml_bytes)
        # Re-open and validate the compressed artifact before replacing the last good EPG.
        with gzip.open(temp_path, "rb") as check:
            validated = ET.fromstring(check.read())
        if validated.tag != "tv" or not validated.findall("channel") or not validated.findall("programme"):
            raise RuntimeError("Validasi output EPG gagal: channel/programme kosong.")
        os.replace(temp_path, output_path)
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)

    print("\n=== RINGKASAN EPG ===")
    print(f"Sumber diperiksa       : {len(sources)}")
    print(f"Channel dengan jadwal  : {len(active_ids)}")
    print(f"Channel tanpa jadwal   : dikeluarkan")
    print(f"Total programme valid  : {total_programmes}")
    print(f"Output                 : {OUTPUT_EPG}")


if __name__ == "__main__":
    generate_filtered_epg()
