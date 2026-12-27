import unittest

import grab_indo_m3u


class IndonesianGrabberTests(unittest.TestCase):
    def test_official_domain_allowlist_matches_exact_host_and_subdomains(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "official.txt"
            path.write_text(
                "# verified domains only\\n"
                "tvri.go.id\\n"
                "cdn.broadcaster.example\\n",
                encoding="utf-8",
            )
            domains = grab_indo_m3u.load_official_stream_domains(str(path))
        self.assertEqual(domains, {"tvri.go.id", "cdn.broadcaster.example"})
        self.assertEqual(
            grab_indo_m3u.stream_provider_priority(
                ["#EXTINF:-1,TVRI", "https://live.tvri.go.id/channel/index.m3u8"],
                domains,
            ),
            0,
        )
        self.assertEqual(
            grab_indo_m3u.stream_provider_priority(
                ["#EXTINF:-1,TVRI", "https://tvri.go.id.evil.example/live.m3u8"],
                domains,
            ),
            1,
        )

    def test_verified_official_variant_is_ordered_before_public_fallback(self):
        entries = [
            ["#EXTINF:-1,Channel A", "https://community.example/channel-a.m3u8"],
            ["#EXTINF:-1,Channel B", "https://community.example/channel-b.m3u8"],
            ["#EXTINF:-1,Channel A", "https://live.broadcaster.example/channel-a.m3u8"],
        ]
        result = grab_indo_m3u.prioritize_provider_entries(
            entries, {"broadcaster.example"}
        )
        self.assertEqual(
            [grab_indo_m3u.get_url(entry) for entry in result],
            [
                "https://live.broadcaster.example/channel-a.m3u8",
                "https://community.example/channel-a.m3u8",
                "https://community.example/channel-b.m3u8",
            ],
        )

    def test_unlisted_domains_remain_public_fallback(self):
        entry = ["#EXTINF:-1,Unlisted", "https://unknown.example/live.m3u8"]
        self.assertEqual(
            grab_indo_m3u.stream_provider_priority(entry, set()),
            1,
        )

    def test_duplicate_stream_urls_keep_only_first_entry(self):
        entries = [
            ['#EXTINF:-1 group-title="Lokal",Channel One', 'https://EXAMPLE.test/live.m3u8#first'],
            ['#EXTINF:-1 group-title="Lokal",Channel One HD', 'https://example.test/live.m3u8#second'],
            ['#EXTINF:-1 group-title="News",Other Channel', 'https://example.test/other.m3u8'],
        ]
        result, removed = grab_indo_m3u.deduplicate_entries(entries)
        self.assertEqual(removed, 1)
        self.assertEqual(len(result), 2)
        self.assertEqual(grab_indo_m3u.channel_name(result[0][0]), "Channel One")
        self.assertEqual(
            [grab_indo_m3u.get_url(entry) for entry in result],
            ['https://EXAMPLE.test/live.m3u8#first', 'https://example.test/other.m3u8'],
        )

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
        self.assertIn('group-title="International"', updated[0])

    def test_nhk_world_moves_to_international_not_lokal(self):
        entry = [
            '#EXTINF:-1 tvg-id="nhkworld.id" group-title="Lokal",NHK World Japan',
            "https://example.test/nhk.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="International"', updated[0])

    def test_foreign_names_override_misleading_indonesian_ids(self):
        cases = [
            ("ABC Australia", "International"),
            ("24 Horas", "International"),
            ("24 Канал (1080p)", "International"),
            ("A Spor SD (1080p)", "Sports"),
            ("Animal Planet", "Documentary"),
        ]
        for name, expected_group in cases:
            with self.subTest(name=name):
                entry = [
                    f'#EXTINF:-1 tvg-id="misleading.id" group-title="Lokal (auto)",{name}',
                    "https://example.test/foreign.m3u8",
                ]
                updated = grab_indo_m3u.set_existing_local_group(entry, [])
                self.assertIn(f'group-title="{expected_group}"', updated[0])

    def test_additional_foreign_names_override_misleading_indonesian_ids(self):
        cases = [
            ("Iunior TV (1080p)", "International"),
            ("Cao Bằng TV (720p)", "International"),
            ("Love the Planet (1080p)", "International"),
            ("Inter TV (1080p)", "International"),
            ("A Para (1080p)", "International"),
            ("MaEzer Semay TV (1080p)", "International"),
            ("Radio 51 TV", "Radio"),
        ]
        for name, expected_group in cases:
            with self.subTest(name=name):
                entry = [
                    f'#EXTINF:-1 tvg-country="ID" group-title="Lokal (auto)",{name}',
                    "https://example.test/foreign.m3u8",
                ]
                updated = grab_indo_m3u.set_existing_local_group(entry, [])
                self.assertIn(f'group-title="{expected_group}"', updated[0])

    def test_foreign_country_suffix_overrides_misleading_indonesia_metadata(self):
        cases = [
            ("Azan TV", "AzanTV.ca@SD", "International"),
            ("ATV (Turkiye)", "ATV.tr@SD", "International"),
            ("MTV Ridiculousness LatAm", "MTVRidiculousness.us@LatAm", "Music"),
        ]
        for name, tvg_id, expected_group in cases:
            with self.subTest(name=name):
                entry = [
                    f'#EXTINF:-1 tvg-id="{tvg_id}" tvg-country="ID" group-title="Lokal (auto)",{name}',
                    "https://example.test/foreign.m3u8",
                ]
                updated = grab_indo_m3u.set_existing_local_group(entry, [])
                self.assertIn(f'group-title="{expected_group}"', updated[0])

    def test_foreign_kids_channel_moves_to_kids_group(self):
        entry = [
            '#EXTINF:-1 tvg-id="MoonbugKids.uk@SD" group-title="Lokal (auto)",Moonbug Kids',
            "https://example.test/kids.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="Kids"', updated[0])

    def test_foreign_news_channel_moves_to_news_group(self):
        entry = [
            '#EXTINF:-1 tvg-id="France24.fr" group-title="Lokal (auto)",France 24',
            "https://example.test/news.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="News"', updated[0])

    def test_foreign_unknown_channel_uses_international_fallback(self):
        entry = [
            '#EXTINF:-1 tvg-id="PeerTV.it" group-title="Lokal (auto)",Peer TV Sudtirol',
            "https://example.test/peer.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="International"', updated[0])

    def test_existing_youtube_group_is_preserved(self):
        entry = [
            '#EXTINF:-1 group-title="Youtube Music" tvg-name="YouTube Stream",YouTube Stream',
            "https://www.youtube.com/watch?v=abc",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertEqual(updated, entry)


    def test_generated_youtube_entries_are_forced_into_youtube_group(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "youtube.m3u8"
            path.write_text(
                '#EXTM3U\n'
                '#EXTINF:-1 tvg-id="yt.test" group-title="Music",Test Live\n'
                'https://manifest.googlevideo.com/api/manifest/hls_playlist/test\n',
                encoding="utf-8",
            )
            entries = grab_indo_m3u.load_youtube_entries(str(path))
            self.assertEqual(len(entries), 1)
            self.assertIn('group-title="Youtube"', entries[0][0])


    def test_explicit_geo_block_annotation_moves_entry_to_geo_lock(self):
        entry = [
            '#EXTINF:-1 tvg-id="TestChannel.id" group-title="Lokal (auto)",Test Channel [Geo-blocked]',
            "https://example.test/live.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertIn('group-title="Geo-Lock"', updated[0])

    def test_registry_tvg_id_moves_entry_to_geo_lock(self):
        entry = [
            '#EXTINF:-1 tvg-id="TestChannel.id" group-title="Lokal (auto)",Test Channel',
            "https://example.test/live.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(
            entry, [], {"testchannel.id"}
        )
        self.assertIn('group-title="Geo-Lock"', updated[0])

    def test_http_403_is_not_automatically_geo_lock(self):
        entry = [
            '#EXTINF:-1 tvg-id="TestChannel.id" group-title="Lokal (auto)",Test Channel',
            "https://example.test/live.m3u8",
        ]
        updated = grab_indo_m3u.set_existing_local_group(entry, [])
        self.assertNotIn('group-title="Geo-Lock"', updated[0])

    def test_complete_youtube_refresh_replaces_old_entries(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Old',
            "https://example.test/old.m3u8",
        ], ["#EXTINF:-1 group-title=\"News\",News", "https://example.test/news.m3u8"]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Fresh',
            "https://example.test/fresh.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, fresh, {"ok": 2, "failed": 0, "expanded": 2, "truncated": 0}
        )
        urls = [grab_indo_m3u.get_url(entry) for entry in result]
        self.assertEqual(mode, "complete_replace:1")
        self.assertNotIn("https://example.test/old.m3u8", urls)
        self.assertIn("https://example.test/fresh.m3u8", urls)
        self.assertIn("https://example.test/news.m3u8", urls)

    def test_partial_youtube_refresh_preserves_old_and_adds_new(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Known Good',
            "https://example.test/known.m3u8",
        ]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Fresh',
            "https://example.test/fresh.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, fresh, {"ok": 1, "failed": 2, "expanded": 3, "truncated": 0}
        )
        urls = [grab_indo_m3u.get_url(entry) for entry in result]
        self.assertEqual(mode, "partial_preserve:1")
        self.assertIn("https://example.test/known.m3u8", urls)
        self.assertIn("https://example.test/fresh.m3u8", urls)

    def test_playlist_at_expansion_cap_is_treated_as_partial(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Beyond cap old channel',
            "https://example.test/old-channel.m3u8",
        ]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",First 30 result',
            "https://example.test/fresh-channel.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, fresh, {"ok": 30, "failed": 0, "expanded": 30, "truncated": 1}
        )
        urls = [grab_indo_m3u.get_url(entry) for entry in result]
        self.assertEqual(mode, "partial_preserve:1")
        self.assertIn("https://example.test/old-channel.m3u8", urls)
        self.assertIn("https://example.test/fresh-channel.m3u8", urls)


    def test_large_independent_video_list_can_replace_stale_entries(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Old stale',
            "https://example.test/old.m3u8",
        ]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Fresh 100',
            "https://example.test/fresh-100.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, fresh, {"ok": 100, "failed": 0, "expanded": 100, "truncated": 0}
        )
        urls = [grab_indo_m3u.get_url(entry) for entry in result]
        self.assertEqual(mode, "complete_replace:1")
        self.assertNotIn("https://example.test/old.m3u8", urls)
        self.assertIn("https://example.test/fresh-100.m3u8", urls)

    def test_partial_youtube_refresh_deduplicates_existing_url(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Existing',
            "https://example.test/same.m3u8",
        ]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Duplicate',
            "https://example.test/same.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, fresh, {"ok": 1, "failed": 1, "expanded": 2, "truncated": 0}
        )
        self.assertEqual(len(result), 1)
        self.assertEqual(mode, "partial_preserve:0")

    def test_source_level_youtube_failures_do_not_discard_valid_hls_fallback(self):
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Known HLS fallback',
            "https://example.test/fallback.m3u8",
        ]]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            [], fresh, {"ok": 1, "failed": 3, "expanded": 1, "truncated": 0}
        )
        self.assertEqual(mode, "partial_preserve:1")
        self.assertEqual(len(result), 1)
        self.assertEqual(
            grab_indo_m3u.get_url(result[0]),
            "https://example.test/fallback.m3u8",
        )

    def test_unplayable_legacy_youtube_fallbacks_are_removed_even_on_failed_refresh(self):
        old = [
            [
                '#EXTINF:-1 tvg-id="tvone" tvg-name="Tvone2 live" group-title="Youtube",Tvone2 live',
                "https://example.test/tvone.m3u8",
            ],
            [
                '#EXTINF:-1 tvg-id="metrotv" tvg-name="metroTv live" group-title="Youtube",metroTv live',
                "https://example.test/metrotv.m3u8",
            ],
            [
                '#EXTINF:-1 group-title="Youtube",Other known channel',
                "https://example.test/other.m3u8",
            ],
        ]
        result, mode = grab_indo_m3u.merge_youtube_entries(
            old, [], {"ok": 0, "failed": 3, "expanded": 3, "truncated": 0}
        )
        self.assertEqual(mode, "no_success")
        names = [grab_indo_m3u.channel_name(entry[0]).casefold() for entry in result]
        self.assertNotIn("tvone2 live", names)
        self.assertNotIn("metrotv live", names)
        self.assertIn("other known channel", names)

    def test_missing_or_failed_youtube_status_never_deletes_old_entries(self):
        old = [[
            '#EXTINF:-1 group-title="Youtube",Known Good',
            "https://example.test/known.m3u8",
        ]]
        fresh = [[
            '#EXTINF:-1 group-title="Youtube",Fresh',
            "https://example.test/fresh.m3u8",
        ]]
        for status in (
            None,
            {"ok": 0, "failed": 3, "expanded": 3},
            {"ok": 1, "expanded": 1},
            {"ok": 1, "failed": 0},
            {"ok": 1, "failed": -1, "expanded": 1},
            {"ok": True, "failed": 0, "expanded": 1},
            {"ok": "1", "failed": 0, "expanded": 1},
        ):
            with self.subTest(status=status):
                result, _ = grab_indo_m3u.merge_youtube_entries(old, fresh, status)
                self.assertEqual(result, old)

if __name__ == "__main__":
    unittest.main()
