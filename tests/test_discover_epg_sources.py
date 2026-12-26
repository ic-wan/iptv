import gzip
import unittest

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

    def test_rejects_foreign_xmltv(self):
        xml = b'''<tv>
          <channel id="BBC.uk"><display-name>BBC One</display-name></channel>
          <programme channel="BBC.uk" start="20261226120000 +0000"
                     stop="20261226130000 +0000"><title>News</title></programme>
        </tv>'''
        self.assertFalse(discover_epg_sources.is_indonesian_epg(xml))


if __name__ == "__main__":
    unittest.main()
