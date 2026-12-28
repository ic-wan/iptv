package com.icwan.youtubetvlauncher

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class YouTubeUrlParserTest {
    @Test fun parsesRawVideoId() {
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("wdGZBRAwW74"))
    }

    @Test fun parsesWatchUrl() {
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("https://www.youtube.com/watch?v=wdGZBRAwW74"))
    }

    @Test fun parsesShortUrl() {
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("https://youtu.be/wdGZBRAwW74?si=abc"))
    }

    @Test fun parsesShortsLiveAndEmbed() {
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("https://youtube.com/shorts/wdGZBRAwW74"))
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("https://youtube.com/live/wdGZBRAwW74"))
        assertEquals("wdGZBRAwW74", YouTubeUrlParser.videoId("https://youtube.com/embed/wdGZBRAwW74"))
    }

    @Test fun rejectsPlaylistAndInvalidInput() {
        assertNull(YouTubeUrlParser.videoId("https://youtube.com/playlist?list=PL123"))
        assertNull(YouTubeUrlParser.videoId("not-a-valid-video"))
    }
}
