import os
import tempfile
import unittest
from unittest.mock import patch

import discover_m3u_sources


class M3USourceDiscoveryTests(unittest.TestCase):
    def test_accepts_playlist_with_indonesian_country_markers(self):
        playlist = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-country="ID",Channel One\nhttps://example.test/one.m3u8\n'
            '#EXTINF:-1 tvg-id="channel.two.id@HD",Channel Two\nhttps://example.test/two.m3u8\n'
        )
        self.assertTrue(discover_m3u_sources.is_indonesian_playlist(playlist))

    def test_rejects_non_m3u_document(self):
        self.assertFalse(discover_m3u_sources.is_indonesian_playlist("<html>not m3u</html>"))

    def test_rejects_playlist_without_indonesian_evidence(self):
        playlist = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-id="news.us",World News\nhttps://example.test/news.m3u8\n'
            '#EXTINF:-1 tvg-id="sports.uk",Sports\nhttps://example.test/sports.m3u8\n'
        )
        self.assertFalse(discover_m3u_sources.is_indonesian_playlist(playlist))

    def test_discover_writes_validated_repository_playlist(self):
        playlist = (
            '#EXTM3U\n'
            '#EXTINF:-1 tvg-country="ID",RCTI\nhttps://stream.test/rcti.m3u8\n'
            '#EXTINF:-1 tvg-id="TVRI.id@HD",TVRI\nhttps://stream.test/tvri.m3u8\n'
        )
        with tempfile.TemporaryDirectory() as directory:
            output = os.path.join(directory, "discovered.txt")

            def fake_json(url, token=None):
                if "/search/repositories?" in url:
                    return {"items": [{
                        "full_name": "sample/indonesia-iptv",
                        "default_branch": "main",
                        "archived": False,
                    }]}
                return {"truncated": False, "tree": [{
                    "type": "blob", "path": "indonesia.m3u", "size": 200,
                }]}

            with patch.object(discover_m3u_sources, "OUTPUT_FILE", output), \
                 patch.object(discover_m3u_sources, "request_json", side_effect=fake_json), \
                 patch.object(discover_m3u_sources, "request_text", return_value=playlist):
                discover_m3u_sources.discover("test-token")

            with open(output, encoding="utf-8") as handle:
                result = handle.read()
            self.assertIn(
                "https://raw.githubusercontent.com/sample/indonesia-iptv/main/indonesia.m3u",
                result,
            )

    def test_merge_prioritizes_new_validated_sources_before_existing(self):
        merged = discover_m3u_sources.merge_sources(
            ["old-b", "old-a", "old-b"], {"new-a", "new-b"}, 3
        )
        self.assertEqual(merged, ["new-a", "new-b", "old-b"])

    def test_raw_url_encodes_path_spaces(self):
        url = discover_m3u_sources.raw_file_url(
            "example", "iptv", "main", "playlists/indonesia channels.m3u"
        )
        self.assertEqual(
            url,
            "https://raw.githubusercontent.com/example/iptv/main/playlists/indonesia%20channels.m3u",
        )


if __name__ == "__main__":
    unittest.main()
