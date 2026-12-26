import unittest

import grab_indo_m3u


class IndonesianGrabberTests(unittest.TestCase):
    def test_country_id_tvg_id_is_indonesian(self):
        self.assertTrue(grab_indo_m3u.has_indonesia_marker(
            '#EXTINF:-1 tvg-id="Example.id@HD",Example Channel',
            "Example Channel",
            [],
        ))

    def test_country_attribute_is_indonesian(self):
        self.assertTrue(grab_indo_m3u.has_indonesia_marker(
            '#EXTINF:-1 tvg-country="ID",Example Channel',
            "Example Channel",
            [],
        ))

    def test_short_id_keyword_does_not_match_foreign_channel(self):
        self.assertFalse(grab_indo_m3u.has_indonesia_marker(
            '#EXTINF:-1 tvg-id="foreign.us",Video ID TV',
            "Video ID TV",
            ["indonesia", "rcti"],
        ))

    def test_known_regional_station_is_indonesian(self):
        self.assertTrue(grab_indo_m3u.has_indonesia_marker(
            '#EXTINF:-1 tvg-id="",Bandung TV',
            "Bandung TV",
            [],
        ))

    def test_national_channel_uses_lokal_group(self):
        self.assertEqual(grab_indo_m3u.classify_group("RCTI HD"), "Lokal")

    def test_regional_channel_uses_auto_group(self):
        self.assertEqual(grab_indo_m3u.classify_group("Bandung TV"), "Lokal (auto)")

    def test_foreign_channel_not_kept_in_local_auto(self):
        entry = [
            '#EXTINF:-1 tvg-id="NHK.jp" group-title="Lokal",NHK World Japan',
            "https://example.test/nhk.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="Uncategorized"', updated[0])

    def test_existing_youtube_group_is_preserved(self):
        entry = [
            '#EXTINF:-1 group-title="Youtube Music" tvg-name="YouTube Stream",YouTube Stream',
            "https://www.youtube.com/watch?v=abc",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertEqual(updated, entry)


if __name__ == "__main__":
    unittest.main()
