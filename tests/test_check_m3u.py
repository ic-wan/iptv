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

    def test_json_error_body_with_http_200_is_not_active(self):
        self.assertTrue(check_m3u.is_error_payload(
            b'{"error":"upstream unavailable"}', "application/octet-stream"
        ))
        self.assertFalse(check_m3u.looks_like_media(
            b'{"error":"upstream unavailable"}', "application/octet-stream"
        ))

    def test_html_captive_portal_with_misleading_mime_is_not_active(self):
        payload = b"<!doctype html><html><body>Login required</body></html>"
        self.assertTrue(check_m3u.is_error_payload(payload, "application/octet-stream"))
        self.assertFalse(check_m3u.looks_like_media(payload, "application/octet-stream"))

    def test_transport_stream_signature_is_accepted(self):
        payload = bytearray(376)
        payload[0] = 0x47
        payload[188] = 0x47
        self.assertTrue(check_m3u.looks_like_media(bytes(payload), "application/octet-stream"))

    def test_explicit_video_mime_is_accepted(self):
        self.assertTrue(check_m3u.looks_like_media(b"\\x00\\x01media", "video/mp2t"))

    def test_hls_segment_http_400_is_transient(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                400, "text/plain", b"Bad Request"
            )
            self.assertEqual(
                check_m3u.fetch_segment("https://example.test/segment.ts", {}),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_hls_segment_http_405_is_transient(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                405, "text/plain", b"Method Not Allowed"
            )
            self.assertEqual(
                check_m3u.fetch_segment("https://example.test/segment.ts", {}),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_hls_segment_http_404_is_hard_failure(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                404, "text/plain", b"Not Found"
            )
            self.assertEqual(
                check_m3u.fetch_segment("https://example.test/segment.ts", {}),
                "hard_failure",
            )
        finally:
            check_m3u.request_bytes = original

    def test_json_hls_segment_with_http_200_is_transient(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                200, "application/json", b'{"error":"not found"}'
            )
            self.assertEqual(
                check_m3u.fetch_segment("https://example.test/segment.ts", {}),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_generic_http_200_json_stream_is_transient(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                200, "application/json", b'{"status":"error"}'
            )
            self.assertEqual(
                check_m3u.check_stream([
                    '#EXTINF:-1,Channel', 'https://example.test/live.bin'
                ]),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_dash_segment_list_probes_media_segment(self):
        original = check_m3u.request_bytes
        requested = []
        try:
            def fake_request(url, headers, limit=check_m3u.MAX_PLAYLIST_BYTES):
                requested.append(url)
                if url.endswith(".mpd"):
                    return 200, "application/dash+xml", (
                        b'<MPD><Period><AdaptationSet><Representation>'
                        b'<SegmentList><SegmentURL media="chunk.m4s"/></SegmentList>'
                        b'</Representation></AdaptationSet></Period></MPD>'
                    )
                return 200, "video/mp4", b"\\x00\\x00\\x00\\x18ftypisom"
            check_m3u.request_bytes = fake_request
            entry = ['#EXTINF:-1,Channel', 'https://example.test/live.mpd']
            self.assertEqual(check_m3u.check_stream(entry), "active")
            self.assertEqual(requested[-1], "https://example.test/chunk.m4s")
        finally:
            check_m3u.request_bytes = original

    def test_dash_segment_template_resolves_first_number(self):
        original = check_m3u.request_bytes
        requested = []
        try:
            def fake_request(url, headers, limit=check_m3u.MAX_PLAYLIST_BYTES):
                requested.append(url)
                if url.endswith(".mpd"):
                    return 200, "application/dash+xml", (
                        b'<MPD><Period><AdaptationSet><SegmentTemplate media="chunk-$Number$.m4s" startNumber="7"/>'
                        b'<Representation id="video-main"/></AdaptationSet></Period></MPD>'
                    )
                return 200, "video/mp4", b"\x00\x00\x00\x18ftypisom"
            check_m3u.request_bytes = fake_request
            self.assertEqual(check_m3u.check_stream([
                '#EXTINF:-1,Channel', 'https://example.test/live.mpd'
            ]), "active")
            self.assertEqual(requested[-1], "https://example.test/chunk-7.m4s")
        finally:
            check_m3u.request_bytes = original

    def test_dash_unresolved_dynamic_template_is_transient(self):
        original = check_m3u.request_bytes
        try:
            def fake_request(url, headers, limit=check_m3u.MAX_PLAYLIST_BYTES):
                return 200, "application/dash+xml", (
                    b'<MPD type="dynamic"><Period><AdaptationSet>'
                    b'<SegmentTemplate media="chunk-$Time$.m4s" initialization="init.mp4"/>'
                    b'<Representation id="video-main" bandwidth="1200000"/>'
                    b'</AdaptationSet></Period></MPD>'
                )
            check_m3u.request_bytes = fake_request
            self.assertEqual(
                check_m3u.check_stream([
                    '#EXTINF:-1,Dynamic DASH',
                    'https://example.test/live.mpd',
                ]),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_dash_without_probeable_media_resource_is_transient(self):
        original = check_m3u.request_bytes
        try:
            check_m3u.request_bytes = lambda *args, **kwargs: (
                200, "application/dash+xml",
                b'<MPD type="dynamic"><Period><AdaptationSet>'
                b'<Representation id="video-main"/>'
                b'</AdaptationSet></Period></MPD>'
            )
            self.assertEqual(
                check_m3u.check_stream([
                    '#EXTINF:-1,Unprobeable DASH',
                    'https://example.test/live.mpd',
                ]),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

    def test_dash_json_segment_response_is_transient(self):
        original = check_m3u.request_bytes
        try:
            def fake_request(url, headers, limit=check_m3u.MAX_PLAYLIST_BYTES):
                if url.endswith(".mpd"):
                    return 200, "application/dash+xml", (
                        b'<MPD><Period><AdaptationSet><Representation>'
                        b'<SegmentList><SegmentURL media="chunk.m4s"/></SegmentList>'
                        b'</Representation></AdaptationSet></Period></MPD>'
                    )
                return 200, "application/json", b'{"error":"blocked"}'
            check_m3u.request_bytes = fake_request
            self.assertEqual(
                check_m3u.check_stream([
                    '#EXTINF:-1,Channel', 'https://example.test/live.mpd'
                ]),
                "transient",
            )
        finally:
            check_m3u.request_bytes = original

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

    def test_main_playlist_deduplicates_exact_stream_urls(self):
        with tempfile.TemporaryDirectory() as directory:
            main_path = os.path.join(directory, "main.m3u")
            trash_path = os.path.join(directory, "trash.m3u")
            state_path = os.path.join(directory, "state.json")
            with open(main_path, "w", encoding="utf-8") as handle:
                handle.write(
                    "#EXTM3U\n"
                    '#EXTINF:-1,Channel A\nhttps://example.test/live.m3u8?token=x\n'
                    '#EXTINF:-1,Duplicate A\nhttps://example.test/live.m3u8?token=x\n'
                )
            with open(trash_path, "w", encoding="utf-8") as handle:
                handle.write("#EXTM3U\n")
            old_values = (check_m3u.INPUT_M3U, check_m3u.TRASH_M3U, check_m3u.STATE_FILE,
                          check_m3u.check_stream)
            try:
                check_m3u.INPUT_M3U = main_path
                check_m3u.TRASH_M3U = trash_path
                check_m3u.STATE_FILE = state_path
                calls = []
                check_m3u.check_stream = lambda entry: calls.append(entry) or "active"
                check_m3u.check_and_clean_playlists()
                self.assertEqual(len(calls), 1)
                _, entries = check_m3u.parse_entries(main_path)
                self.assertEqual(len(entries), 1)
            finally:
                (check_m3u.INPUT_M3U, check_m3u.TRASH_M3U, check_m3u.STATE_FILE,
                 check_m3u.check_stream) = old_values

    def test_archived_url_already_in_main_is_not_revived_twice(self):
        with tempfile.TemporaryDirectory() as directory:
            main_path = os.path.join(directory, "main.m3u")
            trash_path = os.path.join(directory, "trash.m3u")
            state_path = os.path.join(directory, "state.json")
            url = "https://example.test/live.m3u8?token=x"
            with open(main_path, "w", encoding="utf-8") as handle:
                handle.write(f"#EXTM3U\n#EXTINF:-1,Main\n{url}\n")
            with open(trash_path, "w", encoding="utf-8") as handle:
                handle.write(f"#EXTM3U\n#EXTINF:-1,Archived\n{url}\n")
            old_values = (check_m3u.INPUT_M3U, check_m3u.TRASH_M3U, check_m3u.STATE_FILE,
                          check_m3u.check_stream)
            try:
                check_m3u.INPUT_M3U = main_path
                check_m3u.TRASH_M3U = trash_path
                check_m3u.STATE_FILE = state_path
                calls = []
                check_m3u.check_stream = lambda entry: calls.append(entry) or "active"
                check_m3u.check_and_clean_playlists()
                self.assertEqual(len(calls), 1)
                _, main_entries = check_m3u.parse_entries(main_path)
                _, trash_entries = check_m3u.parse_entries(trash_path)
                self.assertEqual(len(main_entries), 1)
                self.assertEqual(len(trash_entries), 0)
            finally:
                (check_m3u.INPUT_M3U, check_m3u.TRASH_M3U, check_m3u.STATE_FILE,
                 check_m3u.check_stream) = old_values


    def test_raw_youtube_watch_url_is_not_archived_as_dead_media(self):
        entry = [
            '#EXTINF:-1 group-title="Youtube",Test Live',
            'https://www.youtube.com/watch?v=abcdefghijk',
        ]
        self.assertEqual(check_m3u.check_stream(entry), "transient")

    def test_geo_lock_entries_are_retained_without_normal_health_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            main_path = os.path.join(directory, "main.m3u")
            trash_path = os.path.join(directory, "trash.m3u")
            state_path = os.path.join(directory, "state.json")
            with open(main_path, "w", encoding="utf-8") as handle:
                handle.write(
                    '#EXTM3U\n'
                    '#EXTINF:-1 group-title="Geo-Lock",Restricted Channel\n'
                    'https://example.test/restricted.m3u8\n'
                )
            old_values = (
                check_m3u.INPUT_M3U, check_m3u.TRASH_M3U,
                check_m3u.STATE_FILE, check_m3u.check_stream,
            )
            try:
                check_m3u.INPUT_M3U = main_path
                check_m3u.TRASH_M3U = trash_path
                check_m3u.STATE_FILE = state_path
                check_m3u.check_stream = lambda entry: (_ for _ in ()).throw(
                    AssertionError("Geo-Lock entry must not enter normal archive check")
                )
                check_m3u.check_and_clean_playlists()
                _, main_entries = check_m3u.parse_entries(main_path)
                _, trash_entries = check_m3u.parse_entries(trash_path)
                self.assertEqual(len(main_entries), 1)
                self.assertEqual(len(trash_entries), 0)
            finally:
                (check_m3u.INPUT_M3U, check_m3u.TRASH_M3U,
                 check_m3u.STATE_FILE, check_m3u.check_stream) = old_values

    def test_invalid_url_is_transient_not_pipeline_crash(self):
        entry = [
            '#EXTINF:-1,Malformed stream URL',
            'https://example.test/live.m3u8?agent=Player TV/5.0',
        ]
        self.assertEqual(check_m3u.check_stream(entry), "transient")


if __name__ == "__main__":
    unittest.main()
