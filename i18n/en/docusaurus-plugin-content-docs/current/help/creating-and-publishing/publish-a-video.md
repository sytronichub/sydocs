---
format: md
title: "Publishing a video: from picking to approval"
sidebar_position: 2
slug: /help/creating-and-publishing/publish-a-video
---

# Publishing a video: from picking to approval

## 1. Prepare the file

- Container: MP4 / MOV is the safest choice (others may need transcoding or fail);
- Resolution and bitrate: limited by your account tier — the upload page shows the current cap;
- Duration and file size limits are shown on the publish screen; exceeding them is
  rejected or requires compression;
- Play the file locally first to make sure there is no corruption or audio drift.

## 2. Publish in the app

1. Tap **＋** on the bottom bar;
2. Pick a video from the gallery (system picker, no gallery permission needed);
3. The first frame is used as the cover automatically, and you can pick another frame;
4. Fill in the title (up to 120 characters) and description (up to 2000 characters,
   `#topics` and `@users` supported);
5. Choose visibility: **Public** or **Only me**;
6. Tap **Publish**.

## 3. Upload and record creation

Upload goes **directly from the client to storage**, never through the application server:

- 0–85%: video upload;
- 85–95%: cover upload;
- 95–100%: the server creates the record.

If the connection drops the upload shows a failure; **Retry** resumes from the
breakpoint and does not create a duplicate record.

## 4. Review and transcoding

- After creation the record is `review_status=pending`, `processing_status=processing`;
- Transcoding produces multiple renditions; playback becomes sharp once it finishes;
- Approved content enters the recommendation feed and the author gets a notification.

## 5. Publish settings

- **Scheduled publishing**: creator center → schedule, pick a time to go public;
- **Private publishing**: see “Drafts and private works”;
- **Repost declaration**: reposted content requires a copyright type and source.

## 6. Common failures

| Symptom | Cause | What to do |
|---|---|---|
| Stuck at 85% | cover generation failed | wait or retry; the cover can be added later |
| Stuck in review | review queue is busy | usually under 30 minutes |
| Blurry playback | transcoding unfinished | wait and refresh, or watch a lower quality |
| `CONTENT-3009` | review service unavailable | already queued for manual review; do not resubmit |
