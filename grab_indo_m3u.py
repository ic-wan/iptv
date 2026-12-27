#!/usr/bin/env python3
"""Collect Indonesian IPTV entries while preserving playlist metadata and YouTube entries."""

import os
import re
import urllib.request
from urllib.parse import urlsplit, urlunsplit

SOURCE_FILE = "m3u_source.txt"
KEYWORD_FILE = "keyword.txt"
BLACKLIST_FILE = "blacklist_program.txt"
OUTPUT_M3U = "ich-iptv.m3u"
GEO_LOCK_FILE = "geo_lock.txt"
OFFICIAL_DOMAINS_FILE = "official_stream_domains.txt"
M3U_HEADER = '#EXTM3U url-tvg="https://raw.githubusercontent.com/ic-wan/iptv/main/epg-ich.xml.gz"'

# Only major national broadcasters belong in [Lokal].
NATIONAL_CHANNELS = {
    "rcti", "sctv", "indosiar", "mnctv", "antv", "trans7", "trans 7",
    "transtv", "trans tv", "metrotv", "metro tv", "tvone", "tv one",
    "kompastv", "kompas tv", "nettv", "net", "rtv", "inews", "gtv",
    "moji", "tvri nasional", "tvri", "cnbc indonesia", "cnn indonesia",
    "beritasatu", "berita satu", "garuda tv", "mentari tv",
    "nusantara tv", "magna channel", "magna tv", "daai tv", "tv mu",
}

# Known local Indonesian station names that may not publish country metadata.
KNOWN_INDONESIAN_NAMES = {
    "bandung tv", "banyumas tv", "caruban tv", "duta tv", "efarina tv",
    "indonesiana tv", "jowo", "madu tv", "mqtv", "pontv", "r tv",
    "radar tasikmalaya tv", "salira tv", "stara tv", "stara tv bandung",
    "stara tv cianjur", "stara tv malang", "tatv", "tv tabalong",
    "tv9 nusantara", "tvri jawa barat", "tvri aceh", "tvri bali",
    "tvri bangka belitung", "tvri bengkulu", "tvri gorontalo",
    "tvri jakarta", "tvri jambi", "tvri jawa tengah", "tvri jawa timur",
    "tvri kalimantan barat", "tvri kalimantan selatan",
    "tvri kalimantan tengah", "tvri kalimantan timur", "tvri maluku",
    "tvri papua", "tvri riau", "tvri sulawesi barat",
    "tvri sulawesi selatan", "tvri sulawesi tengah",
    "tvri sulawesi tenggara", "tvri sumatera barat",
    "tvri sumatera selatan", "tvri yogyakarta", "jtv", "bali tv",
    "dhipa tv", "surakarta tv", "jogja tv", "makassar tv", "riau tv",
    "sumbar tv", "batam tv", "atjeh tv", "fajar tv", "sriwijaya tv",
    "tv desa", "jak tv", "jaktv", "rodja.tv", "rodja tv",
    "lingkar tv", "dhoho tv", "ficom channel", "sangaji tv",
    "surau tv", "pk tv", "pktv", "kilisuci tv", "eman tv",
    "bn channel", "nusantara tv", "jawa pos tv", "rajawali tv",
    "rctv indonesia", "tvri world", "the indonesia channel",
}

# Names that are known to be foreign even if a provider publishes a misleading .id ID.
KNOWN_FOREIGN_NAMES = {
    "nhk world japan", "nhk world",
    "24 horas", "24 канал", "9 crime", "a spor sd", "a spor",
    "abc australia", "abadan", "ajman tv", "al qamar tv",
    "anadolu net tv", "aathavan tv", "binh thuan tv",
    "clan internacional americas", "hmong star tv", "hyder tv",
    "kordia tv", "la 2", "omid e iran tv", "peer tv sudtirol",
    "slager tv", "animal planet", "bbc lifestyle", "cnbc", "cnn", "tlc hd",
    "fashion tv", "knowledge", "jordan sport", "teledeporte", "xtrem sports",
    "warner tv", "warner tv asia", "tv5 monde", "tve internacional america",
    "tve star", "tve star hd", "atv turkiye",
    # Additional foreign entries found in the current playlist audit.
    "iunior tv", "cao bang tv", "cao bằng tv", "love the planet", "inter tv", "a para",
    "maezer semay tv", "radio 51 tv",
    "Хузур ТВ".casefold(),
}

# Classify foreign channels into an existing genre group when the name is clear.
FOREIGN_GROUP_RULES = (
    ("Kids", ("kids", "kid", "children", "cartoon", "animation", "baby shark",
              "nickelodeon", "disney", "junior", "moonbug", "pbs kids")),
    ("Sports", ("sport", "sports", "a spor", "football", "soccer", "cricket", "tennis",
                "basketball", "nba", "racing", "motorsport", "boxing", "wrestling")),
    ("News", ("news", "al jazeera", "bbc world", "france 24", "euronews",
              "bloomberg", "cnn", "cnbc", "dw ")),
    ("Documentary", ("documentary", "documentaries", "discovery", "history",
                     "national geographic", "nat geo", "animal planet", "knowledge")),
    ("Movies", ("movie", "movies", "cinema", "film", "hbo", "cinemax",
                "warner tv", "celestial")),
    ("Music", ("music", "mtv", "vh1", "vevo", "concert")),
    ("Travels", ("travel", "travels", "drone tv", "intravel")),
    ("Radio", ("radio", "fm ")),
    ("Entertainment", ("entertainment", "comedy", "laugh", "sitcom", "variety",
                       "fashion", "lifestyle", "cooking", "food")),
)

USER_AGENT = "Mozilla/5.0 (compatible; ic-wan-iptv-grabber/1.0)"


def normalize_name(value):
    value = (value or "").casefold()
    value = re.sub(r"\([^)]*\)|\[[^]]*\]", " ", value)
    value = re.sub(r"[^\w]+", " ", value)
    return " ".join(value.split())


def load_lines(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return [line.strip() for line in handle
                    if line.strip() and not line.lstrip().startswith("#")]
    except OSError:
        return []


def load_keywords(path):
    ignored = {"id", "net.", 'group-title="id"', 'group-title="indonesia"',
               'tvg-country="id"'}
    return [normalize_name(item) for item in load_lines(path)
            if item.casefold() not in ignored
            and not item.casefold().startswith(("group-title=", "tvg-country="))]


def load_blacklist(path):
    return {item.casefold() for item in load_lines(path)}


def load_sources(path):
    sources = []
    for source_path in (path, "m3u_discovered.txt"):
        for url in load_lines(source_path):
            if url not in sources:
                sources.append(url)
    return sources


def download_m3u(url):
    print(f"[SOURCE] {url}")
    try:
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=35) as response:
            data = response.read(30 * 1024 * 1024)
        text = data.decode("utf-8-sig", errors="replace")
        if "#EXTM3U" not in text[:4096]:
            print(f"[SKIP] Bukan playlist M3U: {url}")
            return None
        return text
    except Exception as exc:
        print(f"[WARN] Sumber gagal diunduh: {url}: {exc}")
        return None


def canonical_url(url):
    """Normalize host/scheme for dedupe but retain query tokens used for playback."""
    try:
        parsed = urlsplit(url.strip())
        return urlunsplit((parsed.scheme.casefold(), parsed.netloc.casefold(),
                           parsed.path, parsed.query, ""))
    except Exception:
        return url.strip()


def load_official_stream_domains(path=OFFICIAL_DOMAINS_FILE):
    """Load verified broadcaster/CDN hostnames; never infer official status."""
    domains = set()
    for value in load_lines(path):
        host = value.casefold().strip().strip(".")
        if host and "/" not in host and ":" not in host and " " not in host:
            domains.add(host)
    return domains


def stream_provider_priority(entry, official_domains):
    """Official allowlisted hosts rank first; every other host remains fallback."""
    url = get_url(entry)
    try:
        host = (urlsplit(url).hostname or "").casefold().strip(".")
    except (TypeError, ValueError):
        host = ""
    if host and any(
        host == domain or host.endswith("." + domain)
        for domain in official_domains
    ):
        return 0
    return 1


def prioritize_provider_entries(entries, official_domains):
    """Stable-sort variants of the same channel: verified official before fallback."""
    grouped = {}
    order = []
    for entry in entries:
        key = normalize_name(channel_name(entry[0]))
        if key not in grouped:
            grouped[key] = []
            order.append(key)
        grouped[key].append(entry)

    result = []
    for key in order:
        result.extend(sorted(
            grouped[key],
            key=lambda entry: stream_provider_priority(entry, official_domains),
        ))
    return result


def deduplicate_entries(entries):
    """Keep the first channel entry for each canonical stream URL."""
    result = []
    seen = set()
    removed = 0
    for entry in entries:
        url = get_url(entry)
        if not url:
            result.append(entry)
            continue
        key = canonical_url(url)
        if key in seen:
            removed += 1
            continue
        seen.add(key)
        result.append(entry)
    return result, removed


def parse_entries(text):
    entries = []
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF:"):
            if current:
                entries.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
    if current:
        entries.append(current)
    return entries


def get_url(entry):
    return next((line for line in entry[1:]
                 if line and not line.startswith("#")), None)


def attributes(extinf):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', extinf))


def channel_name(extinf):
    attrs = attributes(extinf)
    if attrs.get("tvg-name", "").strip():
        return attrs["tvg-name"].strip()
    return extinf.rsplit(",", 1)[-1].strip() if "," in extinf else ""


def keyword_match(name, keywords):
    normalized = normalize_name(name)
    if not normalized:
        return False
    padded = f" {normalized} "
    return any(f" {keyword} " in padded for keyword in keywords if keyword)


def has_indonesia_marker(extinf, name, keywords):
    normalized = normalize_name(name)
    if normalized in KNOWN_FOREIGN_NAMES:
        return False
    attrs = attributes(extinf)
    country = attrs.get("tvg-country", "").strip().casefold()
    tvg_id = attrs.get("tvg-id", "").strip().casefold()
    group = attrs.get("group-title", "").strip().casefold()
    # A recognized non-Indonesian country suffix is stronger evidence than a
    # misleading country=ID attribute from a third-party playlist.
    country_suffix = re.search(r"\.([a-z]{2})(?:@[^.]*)?$", tvg_id)
    if country_suffix and country_suffix.group(1) != "id":
        return False
    if country in {"id", "ind", "indonesia"}:
        return True
    # XMLTV IDs conventionally end in .id, optionally followed by @quality/region.
    if re.search(r"(?:^|[.@])id(?:@[^.]*)?$", tvg_id):
        return True
    if group in {"indonesia", "id"}:
        return True
    if normalized in KNOWN_INDONESIAN_NAMES:
        return True
    if keyword_match(name, keywords):
        return True
    return False


def classify_group(name):
    normalized = normalize_name(name)
    # Remove common quality labels only; do not collapse distinct channel names
    # such as TVRI World into the generic TVRI national channel.
    base = re.sub(r"\b(?:hd|sd|uhd|fhd|4k|2160p|1080p|720p|576p|480p|360p)\b.*$", "", normalized).strip()
    if normalized in NATIONAL_CHANNELS or base in NATIONAL_CHANNELS:
        return "Lokal"
    return "Lokal (auto)"


def set_group(extinf, group):
    if re.search(r'group-title="[^"]*"', extinf, re.I):
        return re.sub(r'group-title="[^"]*"', f'group-title="{group}"',
                      extinf, count=1, flags=re.I)
    # Add the attribute immediately after the EXTINF duration.
    return re.sub(r"^(#EXTINF:-?\d+(?:\.\d+)?)",
                  rf'\1 group-title="{group}"', extinf, count=1)


def load_geo_lock_entries(path=GEO_LOCK_FILE):
    """Load exact channel names or tvg-id values verified from an Indonesian probe."""
    return {item.casefold() for item in load_lines(path)}


def is_geo_locked(extinf, name, verified_entries=None):
    # Preserve existing explicit grouping and legacy annotations.
    attrs = attributes(extinf)
    if (attrs.get("group-title") or "").strip().casefold() == "geo-lock":
        return True
    if re.search(r"\[geo[- ]?blocked\]", extinf, re.I):
        return True
    values = {normalize_name(name), (attrs.get("tvg-id") or "").strip().casefold()}
    configured = verified_entries or set()
    return bool(values & configured)


def classify_foreign_group(name):
    normalized = normalize_name(name)
    for group, markers in FOREIGN_GROUP_RULES:
        if any(marker in normalized for marker in markers):
            return group
    return "International"


def set_existing_local_group(entry, keywords, geo_lock_entries=None):
    if not entry:
        return entry
    name = channel_name(entry[0])
    if is_geo_locked(entry[0], name, geo_lock_entries):
        entry[0] = set_group(entry[0], "Geo-Lock")
        return entry
    attrs = attributes(entry[0])
    group = attrs.get("group-title", "")
    if group.casefold() not in {"lokal", "lokal (auto)"}:
        return entry
    if has_indonesia_marker(entry[0], name, keywords):
        entry[0] = set_group(entry[0], classify_group(name))
    else:
        # Foreign channels go to a matching genre group, otherwise International.
        entry[0] = set_group(entry[0], classify_foreign_group(name))
    return entry


def load_youtube_entries(path="youtube.m3u8"):
    """Load generated YouTube playlist entries as a dedicated group."""
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig") as handle:
        entries = parse_entries(handle.read())
    result = []
    for entry in entries:
        if get_url(entry):
            entry[0] = set_group(entry[0], "Youtube")
            result.append(entry)
    return result


def merge_youtube_entries(existing, generated, status):
    """Apply YouTube refresh only when the grabber reports explicit completeness.

    Complete runs replace stale entries. Partial runs preserve known-good entries
    and append fresh URLs; missing/invalid status is non-destructive.
    """
    youtube_group_entries = [
        entry for entry in existing
        if attributes(entry[0]).get("group-title", "").casefold()
        in {"youtube", "youtube music"}
    ]
    retired_legacy = {"tvone2 live", "metrotv live"}

    def is_retired_legacy(entry):
        if attributes(entry[0]).get("group-title", "").casefold() not in {
            "youtube", "youtube music"
        }:
            return False
        return channel_name(entry[0]).casefold().strip() in retired_legacy

    # Always purge these two confirmed-unplayable legacy fallback entries,
    # even when the current YouTube extraction is partial or completely fails.
    existing = [entry for entry in existing if not is_retired_legacy(entry)]
    old_youtube = [
        entry for entry in existing
        if attributes(entry[0]).get("group-title", "").casefold()
        in {"youtube", "youtube music"}
    ]
    non_youtube = [entry for entry in existing if entry not in old_youtube]
    if not isinstance(status, dict):
        return existing, "status_missing"
    required = ("ok", "failed", "expanded", "truncated")
    if any(
        key not in status
        or isinstance(status[key], bool)
        or not isinstance(status[key], int)
        or status[key] < 0
        for key in required
    ):
        return existing, "status_invalid"
    ok, failed, expanded, truncated = (status[key] for key in required)
    if ok <= 0:
        return existing, "no_success"
    # `failed` also counts source-level playlist expansion failures, which do not
    # increment `expanded`; only successful entries may not exceed expanded items.
    if ok > expanded:
        return existing, "status_inconsistent"
    # Only an actual playlist that reaches yt-dlp's expansion cap is
    # incomplete. A large list of independent video URLs is still complete.
    if failed == 0 and truncated == 0:
        result = non_youtube
        mode = "complete_replace"
    else:
        result = list(existing)
        mode = "partial_preserve"
    seen = {canonical_url(url) for entry in result if (url := get_url(entry))}
    added = 0
    for entry in generated:
        url = get_url(entry)
        if not url:
            continue
        key = canonical_url(url)
        if key in seen:
            continue
        seen.add(key)
        result.append(entry)
        added += 1
    return result, f"{mode}:{added}"


def load_youtube_status(path="youtube-grabber-status.json"):
    import json
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


def grab_and_merge_indo_channels():
    keywords = load_keywords(KEYWORD_FILE)
    blacklist = load_blacklist(BLACKLIST_FILE)
    geo_lock_entries = load_geo_lock_entries()
    official_domains = load_official_stream_domains()
    sources = load_sources(SOURCE_FILE)
    if not sources:
        raise RuntimeError("Tidak ada sumber M3U yang terkonfigurasi.")

    header, existing = [], []
    if os.path.exists(OUTPUT_M3U):
        with open(OUTPUT_M3U, encoding="utf-8-sig") as handle:
            old_lines = [line.rstrip("\r\n") for line in handle]
        first_entry = next((i for i, line in enumerate(old_lines)
                            if line.startswith("#EXTINF:")), len(old_lines))
        header = [line for line in old_lines[:first_entry] if line]
        existing = parse_entries("\n".join(old_lines))
    if not header:
        header = [M3U_HEADER]
    else:
        header[0] = M3U_HEADER

    # Reclassify local/foreign legacy entries but leave dedicated YouTube groups
    # untouched until they are refreshed from the grabber output.
    existing = [set_existing_local_group(entry, keywords, geo_lock_entries) for entry in existing]
    # A playlist with at least one channel is not proof that all configured
    # sources were resolved. Require the grabber's explicit summary before
    # replacing anything; partial success is additive and non-destructive.
    generated_youtube = load_youtube_entries()
    existing, youtube_merge_mode = merge_youtube_entries(
        existing, generated_youtube, load_youtube_status()
    )
    print(f"[YOUTUBE] Merge mode: {youtube_merge_mode}")

    seen = {canonical_url(url) for entry in existing if (url := get_url(entry))}
    added = rejected = blacklisted = duplicates = 0

    for source in sources:
        raw = download_m3u(source)
        if not raw:
            continue
        for entry in parse_entries(raw):
            url = get_url(entry)
            if not url:
                continue
            name = channel_name(entry[0])
            if not has_indonesia_marker(entry[0], name, keywords):
                rejected += 1
                continue
            if any(rule in name.casefold() for rule in blacklist):
                blacklisted += 1
                continue
            entry[0] = set_group(entry[0], "Geo-Lock" if is_geo_locked(entry[0], name, geo_lock_entries) else classify_group(name))
            key = canonical_url(url)
            if key in seen:
                duplicates += 1
                continue
            seen.add(key)
            existing.append(entry)
            added += 1

    existing, removed_duplicates = deduplicate_entries(existing)
    existing = prioritize_provider_entries(existing, official_domains)
    official_count = sum(
        stream_provider_priority(entry, official_domains) == 0 for entry in existing
    )
    fallback_count = len(existing) - official_count

    with open(OUTPUT_M3U, "w", encoding="utf-8") as handle:
        handle.write("\n".join(header) + "\n")
        for entry in existing:
            handle.write("\n".join(entry) + "\n")

    print("\n=== RINGKASAN GRABBER ===")
    print(f"Sumber diperiksa        : {len(sources)}")
    print(f"Channel baru ditambah   : {added}")
    print(f"Kandidat bukan Indonesia : {rejected}")
    print(f"Blacklist               : {blacklisted}")
    print(f"Duplikat sumber baru    : {duplicates}")
    print(f"Duplikat URL dibuang    : {removed_duplicates}")
    print(f"Stream domain resmi     : {official_count}")
    print(f"Stream fallback publik  : {fallback_count}")
    print(f"Total channel            : {len(existing)}")


if __name__ == "__main__":
    grab_and_merge_indo_channels()
