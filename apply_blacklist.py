#!/usr/bin/env python3
"""Remove blacklisted channel entries without stripping per-channel M3U metadata."""

import os

BLACKLIST_FILE = "blacklist_program.txt"
TARGET_FILES = ["ich-iptv.m3u", "hapus.m3u"]


def load_blacklist():
    if not os.path.exists(BLACKLIST_FILE):
        return set()
    with open(BLACKLIST_FILE, encoding="utf-8") as handle:
        return {line.strip().casefold() for line in handle
                if line.strip() and not line.lstrip().startswith("#")}


def extract_channel_name(extinf):
    return extinf.rsplit(",", 1)[-1].strip().casefold() if "," in extinf else ""


def clean_file_from_blacklist(path, blacklist):
    if not os.path.exists(path) or not blacklist:
        return 0

    with open(path, encoding="utf-8-sig") as handle:
        lines = [line.rstrip("\r\n") for line in handle]

    header, entries, current = [], [], None
    for line in lines:
        if line.startswith("#EXTINF:"):
            if current is not None:
                entries.append(current)
            current = [line]
        elif current is None:
            if line.strip():
                header.append(line)
        else:
            current.append(line)
    if current is not None:
        entries.append(current)

    kept = []
    removed = 0
    for entry in entries:
        name = extract_channel_name(entry[0])
        if any(rule in name for rule in blacklist):
            print(f"[BLACKLIST] Dihapus dari {path}: {name}")
            removed += 1
        else:
            kept.append(entry)

    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(header or ["#EXTM3U"]) + "\n")
        for entry in kept:
            handle.write("\n".join(entry) + "\n")
    return removed


def run_blacklist_filter():
    blacklist = load_blacklist()
    if not blacklist:
        print("Blacklist kosong atau tidak ditemukan; tidak ada perubahan.")
        return
    total = sum(clean_file_from_blacklist(path, blacklist) for path in TARGET_FILES)
    print(f"Total channel dihapus karena blacklist: {total}")


if __name__ == "__main__":
    run_blacklist_filter()
