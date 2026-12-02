---
format: md
title: Player settings and quality
sidebar_position: 3
slug: /help/danmaku-and-playback/player-settings-and-quality
---

# Player settings and quality

## What you can adjust

| Setting | Options | Notes |
|---|---|---|
| Speed | 0.5x / 0.75x / 1x / 1.25x / 1.5x / 2x | long-press the picture for temporary 2x |
| Quality | Auto / 1080p / 720p / 480p / 360p | auto adapts to bandwidth |
| Subtitles | on / off | available when a subtitle track exists |
| Danmaku | on / off, opacity, font size | see “Sending and managing danmaku” |
| Autoplay | on / off | affects the feed only |

## Low quality?

1. Transcoder still running — check whether the player shows “processing”;
2. Unstable network — switch to **Auto**, or drop to 720p manually;
3. Mobile data — defaults to 480p to save data; change it to “always highest” in settings.

## About quality

- The upload bitrate sets the ceiling (it depends on your account tier);
- Multiple renditions are generated server-side; the source file is never exposed as a direct link;
- “Original” is only used on Wi-Fi with enough bandwidth.

## Playback problems

| Symptom | Likely cause | What to do |
|---|---|---|
| Black screen with audio | decoder incompatibility | re-upload as H.264 |
| Stuttering | insufficient bandwidth | lower the quality |
| Endless spinner | transcoding unfinished | wait a few minutes and refresh |
| Wrong aspect ratio | black bars in the source | crop before uploading |
