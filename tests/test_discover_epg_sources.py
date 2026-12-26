import gzip
import os
import tempfile
import unittest
from unittest.mock import patch

import discover_epg_sources


class EPGSourceDiscoveryTests(unittest.TestCase):
    def test_accepts_indonesian_xmltv_with_schedule(self):
        xml = b'''<?xml version="1.0"?>
        <tv>
          <channel id="RCTI.id"><display-name>RCTI</display-name></channel>
          <programme channel="RCTI.id" start="20261226120000 +0000"
                     stop="20261226130000 +0000"><title>News</title></programme>
        </tv>'''
        self.assertTrue(discover_epg_sources.is_indonesian_epg(xml))

    def test_accepts_gzipped_indonesian_xmltv(self):
        xml = b'''<tv>
          <channel id="TVRI.id"><display-name>TVRI</display-name></channel>
          <programme channel="TVRI.id" start="20261226120000 +0000"
                     stop="20261226130000 +0000"><title>News</title></programme>
        </tv>'''
        self.assertTrue(discover_epg_sources.is_indonesian_epg(gzip.compress(xml)))

    def test_rejects_xmltv_without_programmes(self):
        xml = b'<tv><channel id="RCTI.id"><display-name>RCTI</display-name></channel></tv>'
        self.assertFalse(discover_epg_sources.is_indonesian_epg(xml))

    def test_discover_writes_only_xmltv_with_indonesia_schedules(self):
        xml = b'''<tv>
          <channel id="RCTI.id"><display-name>RCTI</display-name></channel>
          <programme channel="RCTI.id" start="20261226120000 +0000"
                     stop="20261226130000 +0000"><title>News</title></programme>
        </tv>'''
        with tempfile.TemporaryDirectory() as directory:
            output = os.path.join(directory, "discovered.txt")

            def fake_json(url, token=None):
                if "/search/repositories?" in url:
                    return {"items": [{
                        "full_name": "sample/indonesia-epg",
                        "default_branch": "main",
                        "archived": False,
                    }]}
                return {"truncated": False, "tree": [{
                    "type": "blob", "path": "indonesia.xml", "size": 300,
                }]}

            with patch.object(discover_epg_sources, "OUTPUT_FILE", output), \
                 patch.object(discover_epg_sources, "request_json", side_effect=fake_json), \
                 patch.object(discover_epg_sources, "request_bytes", return_value=xml):
                discover_epg_sources.discover("test-token")

            with open(output, encoding="utf-8") as handle:
                result = handle.read()
            self.assertIn(
                "https://raw.githubusercontent.com/sample/indonesia-epg/main/indonesia.xml",
                result,
            )

    def test_merge_prioritizes_new_validated_sources_before_existing(self):
        merged = discover_epg_sources.merge_sources(
            ["old-b", "old-a", "old-b"], {"new-a", "new-b"}, 3
        )
        self.assertEqual(merged, ["new-a", "new-b", "old-b"])

    def test_rejects_foreign_xmltv(self):
        xml = b'''<tv>
          <channel id="BBC.uk"><display-name>BBC One</display-name></channel>
          <programme channel="BBC.uk" start="20261226120000 +0000"
                     stop="20261226130000 +0000"><title>News</title></programme>
        </tv>'''
        self.assertFalse(discover_epg_sources.is_indonesian_epg(xml))


if __name__ == "__main__":
    unittest.main()
