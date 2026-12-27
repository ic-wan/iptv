#!/usr/bin/env python3
"""Conservative IPTV health checker: transient failures never cause immediate removal."""

import json
import hashlib
import http.client
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

INPUT_M3U = "ich-iptv.m3u"
TRASH_M3U = "hapus.m3u"
STATE_FILE = "stream_health_state.json"
HARD_FAILURES_BEFORE_ARCHIVE = 2
REQUEST_TIMEOUT = 12
MAX_PLAYLIST_BYTES = 2 * 1024 * 1024
BASE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
    "Accept": "*/*",
}


def parse_entries(path):
    """Return header lines and complete EXTINF blocks, preserving all metadata."""
    if not os.path.exists(path):
        return [], []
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
    return header, entries


def entry_url(entry):
    for line in entry[1:]:
        value = line.strip()
        if value and not value.startswith("#"):
            return value
    return None


def entry_headers(entry, url):
    headers = dict(BASE_HEADERS)
    parsed = urllib.parse.urlparse(url)
    headers["Referer"] = f"{parsed.scheme}://{parsed.netloc}/"
    extinf = entry[0]
    for attr, header in (("http-user-agent", "User-Agent"),
                         ("http-referrer", "Referer"),
                         ("http-referer", "Referer")):
        match = re.search(r'\b' + re.escape(attr) + r'="([^"]*)"', extinf, re.I)
        if match:
            headers[header] = match.group(1)
    # Honor common VLC options stored between EXTINF and the stream URL.
    for line in entry[1:]:
        match = re.match(r"#EXTVLCOPT:(http-user-agent|http-referrer|http-referer)=(.*)", line, re.I)
        if match:
            header = "User-Agent" if match.group(1).lower() == "http-user-agent" else "Referer"
            headers[header] = match.group(2).strip()
    return headers


def request_bytes(url, headers, limit=MAX_PLAYLIST_BYTES):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
        status = getattr(response, "status", 200)
        content_type = response.headers.get("Content-Type", "").lower()
        payload = response.read(limit)
        return status, content_type, payload


def is_error_payload(payload, content_type=""):
    """Detect common non-media success bodies without treating them as dead streams."""
    sample = payload[:2048].lstrip(b"\xef\xbb\xbf\x00\t\r\n ").lower()
    mime = (content_type or "").split(";", 1)[0].strip().lower()
    if mime in ("text/html", "application/json", "text/json", "application/problem+json"):
        return True
    if sample.startswith((b"<!doctype html", b"<html", b"{", b"[")):
        return True
    if sample.startswith((b"<?xml", b"<error", b"<html")):
        return True
    return False


def looks_like_media(payload, content_type=""):
    """Return true only for recognizable media bytes or an explicit audio/video MIME."""
    if not payload or is_error_payload(payload, content_type):
        return False
    mime = (content_type or "").split(";", 1)[0].strip().lower()
    if mime.startswith(("video/", "audio/")):
        return True

    data = payload[:4096]
    if data.startswith((b"ID3", b"fLaC", b"OggS", b"RIFF", b"\x1a\x45\xdf\xa3")):
        return True
    if len(data) >= 8 and data[4:8] == b"ftyp":
        return True
    if len(data) >= 2 and data[0] == 0xFF and (
        data[1] & 0xE0 == 0xE0 or data[1] in (0xF1, 0xF9)
    ):
        return True
    # MPEG-TS commonly starts with 0x47 at 188-byte packet intervals.
    if len(data) >= 376 and data[0] == 0x47 and data[188] == 0x47:
        return True
    return False


def classify_http_error(code):
    if code in (404, 410, 451):
        return "hard_failure"
    # Auth, throttling, geo-block, server errors and other HTTP failures are
    # inconclusive from a GitHub-hosted runner outside Indonesia.
    return "transient"


def fetch_segment(segment_url, headers):
    try:
        status, content_type, payload = request_bytes(segment_url, headers, 4096)
        if 200 <= status < 300 and looks_like_media(payload, content_type):
            return "active"
        if status >= 400:
            return classify_http_error(status)
        return "transient"
    except urllib.error.HTTPError as exc:
        return classify_http_error(exc.code)
    except (urllib.error.URLError, TimeoutError, OSError):
        return "transient"


def validate_hls(url, headers, payload):
    text = payload.decode("utf-8-sig", errors="replace")
    if not text.lstrip().startswith("#EXTM3U") or "<html" in text[:1024].lower():
        return "transient"

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    variants = []
    for index, line in enumerate(lines[:-1]):
        if line.startswith("#EXT-X-STREAM-INF"):
            next_uri = lines[index + 1]
            if not next_uri.startswith("#"):
                variants.append(next_uri)

    if variants:
        results = []
        for variant in variants[:3]:
            variant_url = urllib.parse.urljoin(url, variant)
            try:
                status, content_type, variant_payload = request_bytes(variant_url, headers)
                if not 200 <= status < 300:
                    results.append("transient")
                    continue
                result = validate_hls_media(variant_url, headers, variant_payload)
                if result == "active":
                    return "active"
                results.append(result)
            except urllib.error.HTTPError as exc:
                results.append(classify_http_error(exc.code))
            except (urllib.error.URLError, TimeoutError, OSError):
                results.append("transient")
        return "transient" if "transient" in results else "hard_failure"

    return validate_hls_media(url, headers, payload)


def validate_hls_media(url, headers, payload):
    text = payload.decode("utf-8-sig", errors="replace")
    if not text.lstrip().startswith("#EXTM3U"):
        return "transient"
    segments = [line.strip() for line in text.splitlines()
                if line.strip() and not line.lstrip().startswith("#")]
    if not segments:
        return "transient"

    results = []
    for segment in segments[:3]:
        result = fetch_segment(urllib.parse.urljoin(url, segment), headers)
        if result == "active":
            return "active"
        results.append(result)
    return "transient" if "transient" in results else "hard_failure"


def validate_dash(url, headers, payload):
    """Validate an MPD and, when described explicitly, probe one media resource."""
    try:
        root = ET.fromstring(payload)
    except ET.ParseError:
        return "transient"
    if root.tag.split("}")[-1] != "MPD":
        return "transient"

    def local_name(element):
        return element.tag.split("}")[-1]

    base_url = url
    base = next((node for node in root.iter() if local_name(node) == "BaseURL" and node.text), None)
    if base is not None:
        base_url = urllib.parse.urljoin(url, base.text.strip())

    candidates = []
    # SegmentList/SegmentURL is unambiguous and can be probed directly.
    for node in root.iter():
        if local_name(node) == "SegmentURL":
            media = node.attrib.get("media")
            if media:
                candidates.append(urllib.parse.urljoin(base_url, media))
                break

    # SegmentTemplate: resolve the first advertised segment where possible.
    if not candidates:
        for node in root.iter():
            if local_name(node) != "SegmentTemplate":
                continue
            media = node.attrib.get("media")
            if not media:
                continue
            number = node.attrib.get("startNumber", "1")
            representation = next(
                (item for item in root.iter() if local_name(item) == "Representation"),
                None,
            )
            representation_id = representation.attrib.get("id", "") if representation is not None else ""
            resolved = re.sub(r"\$Number(?:%0\d+d)?\$", number, media)
            resolved = resolved.replace("$RepresentationID$", representation_id)
            if "$" not in resolved:
                candidates.append(urllib.parse.urljoin(base_url, resolved))
                break

    # A template-free MPD may expose media through BaseURL alone.
    if not candidates and base_url != url:
        candidates.append(base_url)

    if not candidates:
        # An MPD that cannot expose a concrete media resource has not been
        # verified. Keep it out of both the active and dead classifications.
        # Dynamic templates may require timeline/time/bandwidth expansion that
        # this lightweight checker deliberately does not guess.
        return "transient"

    try:
        status, content_type, segment = request_bytes(candidates[0], headers, 4096)
        if 200 <= status < 300 and looks_like_media(segment, content_type):
            return "active"
        return "transient"
    except urllib.error.HTTPError as exc:
        return classify_http_error(exc.code)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return "transient"


def check_stream(entry):
    """Check stream. YouTube URLs are never treated as playable direct media."""
    url = entry_url(entry)
    if not url:
        return "hard_failure"
    parsed = urllib.parse.urlparse(url)
    if (parsed.hostname or "").lower().endswith(("youtube.com", "youtu.be")):
        return "transient"
    headers = entry_headers(entry, url)
    path = urllib.parse.urlparse(url).path.lower()
    try:
        status, content_type, payload = request_bytes(url, headers)
        if not 200 <= status < 300:
            return "transient"
        if not payload or is_error_payload(payload, content_type):
            return "transient"

        is_hls = path.endswith((".m3u8", ".m3u")) or "mpegurl" in content_type or payload.lstrip().startswith(b"#EXTM3U")
        if is_hls:
            return validate_hls(url, headers, payload)

        if path.endswith(".mpd") or "dash+xml" in content_type or b"<MPD" in payload[:2048]:
            return validate_dash(url, headers, payload)

        return "active" if looks_like_media(payload, content_type) else "transient"
    except urllib.error.HTTPError as exc:
        return classify_http_error(exc.code)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
        return "transient"
def load_state():
    try:
        with open(STATE_FILE, encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(state):
    temporary = STATE_FILE + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, sort_keys=True)
        handle.write("\n")
    os.replace(temporary, STATE_FILE)


def write_entries(path, header, entries):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(header or ["#EXTM3U"]) + "\n")
        for entry in entries:
            handle.write("\n".join(entry) + "\n")


def check_and_clean_playlists():
    if not os.path.exists(INPUT_M3U):
        raise FileNotFoundError(INPUT_M3U)

    main_header, main_entries = parse_entries(INPUT_M3U)
    trash_header, trash_entries = parse_entries(TRASH_M3U)
    state = load_state()
    kept, archived, revived, still_archived = [], [], [], []
    counts = {"active": 0, "transient": 0, "hard_failure": 0}

    def key_for(entry):
        url = entry_url(entry) or entry[0]
        return hashlib.sha256(url.encode("utf-8")).hexdigest()

    def safe_display_url(url):
        parsed = urllib.parse.urlsplit(url)
        host = parsed.hostname or parsed.netloc
        if parsed.port:
            host = f"{host}:{parsed.port}"
        suffix = " [query disembunyikan]" if parsed.query else ""
        return urllib.parse.urlunsplit((parsed.scheme, host, parsed.path, "", "")) + suffix

    # Exact URL identity is intentional: query strings can carry signed stream
    # tokens, so do not normalize away query parameters when deduplicating.
    seen_urls = set()
    main_urls = set()
    for entry in main_entries:
        url = entry_url(entry)
        identity = url or entry[0]
        if identity in main_urls:
            print(f"[DUPLIKAT PLAYLIST DIABAIKAN] {safe_display_url(url)}")
            continue
        main_urls.add(identity)
        seen_urls.add(identity)
        key = key_for(entry)
        group_match = re.search(r'group-title="([^"]*)"', entry[0], re.I)
        if group_match and group_match.group(1).casefold() == "geo-lock":
            state.pop(key, None)
            kept.append(entry)
            print(f"[GEO-LOCK DIPERTAHANKAN] {safe_display_url(url)}")
            continue
        result = check_stream(entry)
        counts[result] += 1
        if result == "active":
            state.pop(key, None)
            kept.append(entry)
            print(f"[AKTIF] {safe_display_url(url)}")
        elif result == "transient":
            # Preserve current channel and failure history on uncertain errors.
            kept.append(entry)
            print(f"[TIDAK PASTI - DIPERTAHANKAN] {safe_display_url(url)}")
        else:
            record = state.get(key, {})
            failures = int(record.get("hard_failures", 0)) + 1
            state[key] = {"hard_failures": failures, "last_status": "hard_failure",
                          "last_checked": int(time.time())}
            if failures >= HARD_FAILURES_BEFORE_ARCHIVE:
                archived.append(entry)
                print(f"[MATI TERKONFIRMASI {failures}x - ARSIP] {safe_display_url(url)}")
            else:
                kept.append(entry)
                print(f"[GAGAL KERAS {failures}/{HARD_FAILURES_BEFORE_ARCHIVE} - TUNGGU] {safe_display_url(url)}")

    # Revival only when a previously archived URL passes the full stream check.
    for entry in trash_entries:
        url = entry_url(entry)
        identity = url or entry[0]
        # A URL already present in the main playlist must not be checked and
        # revived a second time from the archive in the same cycle.
        if identity in seen_urls:
            print(f"[DUPLIKAT ARSIP DIABAIKAN] {safe_display_url(url)}")
            continue
        seen_urls.add(identity)
        key = key_for(entry)
        group_match = re.search(r'group-title="([^"]*)"', entry[0], re.I)
        if group_match and group_match.group(1).casefold() == "geo-lock":
            state.pop(key, None)
            kept.append(entry)
            revived.append(entry)
            print(f"[GEO-LOCK DIPULIHKAN DARI ARSIP] {safe_display_url(url)}")
            continue
        result = check_stream(entry)
        if result == "active":
            state.pop(key, None)
            kept.append(entry)
            revived.append(entry)
            print(f"[PULIH] {safe_display_url(url)}")
        else:
            still_archived.append(entry)
            if result == "hard_failure":
                record = state.get(key, {})
                state[key] = {"hard_failures": int(record.get("hard_failures", 1)) + 1,
                              "last_status": "hard_failure",
                              "last_checked": int(time.time())}
            print(f"[ARSIP DIPERTAHANKAN: {result}] {safe_display_url(url)}")

    write_entries(INPUT_M3U, main_header, kept)
    write_entries(TRASH_M3U, trash_header or ["#EXTM3U"], still_archived + archived)
    save_state(state)

    print("\n=== RINGKASAN PEMERIKSAAN STREAM ===")
    print(f"Aktif                  : {counts['active']}")
    print(f"Gagal sementara        : {counts['transient']} (dipertahankan)")
    print(f"Gagal keras percobaan  : {counts['hard_failure']}")
    print(f"Masuk arsip baru       : {len(archived)}")
    print(f"Dipulihkan             : {len(revived)}")
    print(f"Masih dalam arsip      : {len(still_archived)}")


if __name__ == "__main__":
    check_and_clean_playlists()
