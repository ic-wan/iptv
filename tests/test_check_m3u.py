import os
import tempfile
import unittest

import check_m3u


class StreamCheckerTests(unittest.TestCase):
    def test_parse_entries_preserves_intervening_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "test.m3u")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(
                    '#EXTM3U\n'
                    '#EXTINF:-1 group-title="Lokal",Channel A\n'
                    '#EXTVLCOPT:http-user-agent=TestAgent\n'
                    '#KODIPROP:inputstream.adaptive.manifest_type=hls\n'
                    'https://example.test/live.m3u8?token=abc\n'
                )
            header, entries = check_m3u.parse_entries(path)
            self.assertEqual(header, ["#EXTM3U"])
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0][1], "#EXTVLCOPT:http-user-agent=TestAgent")
            self.assertEqual(check_m3u.entry_url(entries[0]),
                             "https://example.test/live.m3u8?token=abc")

    def test_custom_user_agent_from_extinf_is_used(self):
        entry = [
            '#EXTINF:-1 http-user-agent="SpecialAgent" group-title="Lokal",Channel',
            'https://example.test/live.m3u8',
        ]
        headers = check_m3u.entry_headers(entry, check_m3u.entry_url(entry))
        self.assertEqual(headers["User-Agent"], "SpecialAgent")

    def test_http_404_is_hard_failure(self):
        self.assertEqual(check_m3u.classify_http_error(404), "hard_failure")

    def test_http_403_is_transient_geo_block_candidate(self):
        self.assertEqual(check_m3u.classify_http_error(403), "transient")

    def test_http_429_is_transient(self):
        self.assertEqual(check_m3u.classify_http_error(429), "transient")

    def test_hls_media_fetches_first_segment(self):
        original = check_m3u.fetch_segment
        try:
            check_m3u.fetch_segment = lambda url, headers: (
                "active" if url == "https://example.test/hls/seg-1.ts" else "hard_failure"
            )
            payload = b"#EXTM3U\n#EXT-X-TARGETDURATION:6\nseg-1.ts\n"
            self.assertEqual(
                check_m3u.validate_hls_media(
                    "https://example.test/hls/index.m3u8", {}, payload
                ),
                "active",
            )
        finally:
            check_m3u.fetch_segment = original

    def test_second_segment_can_confirm_stream_when_first_is_unavailable(self):
        original = check_m3u.fetch_segment
        try:
            check_m3u.fetch_segment = lambda url, headers: (
                "hard_failure" if url.endswith("seg-1.ts") else "active"
            )
            payload = b"#EXTM3U\n#EXT-X-TARGETDURATION:6\nseg-1.ts\nseg-2.ts\n"
            self.assertEqual(
                check_m3u.validate_hls_media(
                    "https://example.test/hls/index.m3u8", {}, payload
                ),
                "active",
            )
        finally:
            check_m3u.fetch_segment = original

    def test_empty_hls_playlist_is_not_declared_dead(self):
        payload = b"#EXTM3U\n#EXT-X-TARGETDURATION:6\n"
        self.assertEqual(
            check_m3u.validate_hls_media(
                "https://example.test/hls/index.m3u8", {}, payload
            ),
            "transient",
        )


if __name__ == "__main__":
    unittest.main()
