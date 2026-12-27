import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

import generate_epg


class EPGFilteringTests(unittest.TestCase):
    def test_xmltv_time_with_and_without_offset(self):
        utc = generate_epg.parse_xmltv_time("20261226120000 +0000")
        local = generate_epg.parse_xmltv_time("20261226190000 +0700")
        self.assertEqual(utc, local)
        self.assertIsNone(generate_epg.parse_xmltv_time("invalid"))
        self.assertIsNone(generate_epg.parse_xmltv_time("20261226120000garbage"))

    def test_empty_title_is_not_a_usable_schedule(self):
        now = datetime(2026, 12, 26, 0, 0, tzinfo=timezone.utc)
        programme = ET.fromstring(
            '<programme start="20261227090000 +0000" '
            'stop="20261227100000 +0000"><title> </title></programme>'
        )
        self.assertFalse(generate_epg.is_usable_programme(programme, now))

    def test_expired_schedule_is_not_usable(self):
        now = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)
        programme = ET.fromstring(
            '<programme start="20261226090000 +0000" '
            'stop="20261226100000 +0000"><title>Berita</title></programme>'
        )
        self.assertFalse(generate_epg.is_usable_programme(programme, now))

    def test_schedule_ending_within_five_minutes_is_not_usable(self):
        now = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)
        programme = ET.fromstring(
            '<programme start="20261226110000 +0000" '
            'stop="20261226120300 +0000"><title>Berita</title></programme>'
        )
        self.assertFalse(generate_epg.is_usable_programme(programme, now))

    def test_future_schedule_is_usable(self):
        now = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)
        programme = ET.fromstring(
            '<programme start="20261226130000 +0000" '
            'stop="20261226140000 +0000"><title>Berita</title></programme>'
        )
        self.assertTrue(generate_epg.is_usable_programme(programme, now))

    def test_exact_tvg_id_is_mapped(self):
        source = ET.fromstring(
            '<channel id="rcti.id"><display-name>RCTI HD</display-name></channel>'
        )
        playlist = [{"id": "rcti.id", "name": "RCTI", "normalized": "rcti"}]
        mapped = generate_epg.map_source_channels([source], playlist)
        self.assertIn("rcti.id", mapped)

    def test_duplicate_playlist_variants_with_same_tvg_id_map_once(self):
        source = ET.fromstring(
            '<channel id="rcti.id"><display-name>RCTI HD</display-name></channel>'
        )
        playlist = [
            {"id": "rcti.id", "name": "RCTI HD", "normalized": "rcti hd"},
            {"id": "rcti.id", "name": "RCTI HD Alt", "normalized": "rcti hd alt"},
        ]
        mapped = generate_epg.map_source_channels([source], playlist)
        self.assertIn("rcti.id", mapped)

    def test_name_match_rewrites_to_playlist_tvg_id(self):
        source = ET.fromstring(
            '<channel id="provider.rcti"><display-name>RCTI HD</display-name></channel>'
        )
        playlist = [
            {"id": "rcti.id", "name": "RCTI HD", "normalized": "rcti hd"}
        ]
        mapped = generate_epg.map_source_channels([source], playlist)
        self.assertEqual(mapped["provider.rcti"][1], "rcti.id")

    def test_ambiguous_fuzzy_name_is_not_mapped(self):
        source = ET.fromstring(
            '<channel id="news.source"><display-name>News HD</display-name></channel>'
        )
        playlist = [
            {"id": "news1", "name": "News HD One", "normalized": "news hd one"},
            {"id": "news2", "name": "News HD Two", "normalized": "news hd two"},
        ]
        mapped = generate_epg.map_source_channels([source], playlist)
        self.assertNotIn("news.source", mapped)


if __name__ == "__main__":
    unittest.main()
