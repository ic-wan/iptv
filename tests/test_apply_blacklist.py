import os
import tempfile
import unittest

import apply_blacklist


class BlacklistMetadataTests(unittest.TestCase):
    def test_keeps_metadata_lines_for_non_blacklisted_channel(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "playlist.m3u")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(
                    '#EXTM3U\n'
                    '#EXTINF:-1 group-title="Lokal",Keep Me\n'
                    '#EXTVLCOPT:http-user-agent=SpecialAgent\n'
                    '#KODIPROP:inputstream.adaptive.manifest_type=hls\n'
                    'https://example.test/keep.m3u8\n'
                    '#EXTINF:-1 group-title="Lokal",Remove Me\n'
                    '#EXTVLCOPT:http-referrer=https://example.test\n'
                    'https://example.test/remove.m3u8\n'
                )
            removed = apply_blacklist.clean_file_from_blacklist(path, {"remove me"})
            with open(path, encoding="utf-8") as handle:
                result = handle.read()
            self.assertEqual(removed, 1)
            self.assertIn("#EXTVLCOPT:http-user-agent=SpecialAgent", result)
            self.assertIn("#KODIPROP:inputstream.adaptive.manifest_type=hls", result)
            self.assertNotIn("remove.m3u8", result)


if __name__ == "__main__":
    unittest.main()
