import unittest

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
