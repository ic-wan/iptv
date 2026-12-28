# YouTube TV Launcher

A lightweight Android TV companion app that opens a YouTube video in the official YouTube app. It does not extract media URLs, store cookies, or bypass YouTube sign-in/bot checks.

## Compatibility
- Minimum Android: 9 (API 28)
- Designed for Android TV / Google TV
- Tested build target: Xiaomi Mi Box S (Android TV 9)
- Also intended for later Android versions; device testing is required.

## Input
- 11-character YouTube video ID
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- YouTube Shorts, Live and Embed URLs

Playlist URLs are not playable as a single video and are intentionally rejected.

## Build
Run the GitHub Actions workflow **Build YouTube TV Launcher**. The debug APK is uploaded as an artifact.

## Playback limitations
The app asks Android to open the official YouTube TV app (or standard YouTube app) using its supported URI handlers. Playback and fullscreen behavior are controlled by the installed YouTube app and device firmware; this launcher cannot force autoplay or fullscreen if YouTube declines it.

## External integration
An explicit Android intent can launch this app:
- Action: `com.icwan.youtubetvlauncher.PLAY`
- Extra `video_id`: 11-character YouTube video ID, or
- Extra `video_url`: YouTube URL

The app also accepts Android text-share intents.
