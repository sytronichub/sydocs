---
format: md
title: Endpoints
sidebar_position: 3
slug: /api/endpoints
---

# Endpoints

Paths are relative to `https://www.sytronichub.com`. Unless marked *anonymous*,
authentication is required.

## Session

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/boot/` | Handshake: site info, account URL, path table (*anonymous*) |
| GET | `/api/app/auth/state/` | Current session and user |
| POST | `/api/app/auth/login/` | Password or email-code login (*anonymous*) |
| POST | `/api/app/auth/logout/` | Sign out |
| POST | `/api/app/auth/oauth/exchange/` | Exchange a one-time code from in-app login |

## Users

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/me/` | My profile |
| GET | `/api/app/user/<uid-or-username>/` | Public profile (*anonymous*) |
| POST | `/api/app/user/<uid>/follow/` | Follow / unfollow |
| POST | `/api/app/block/<uid>/` | Block / unblock |
| POST | `/api/app/report/user/` | Report a user |

## Feed & video

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/home-feed/?page=` | Home feed |
| GET | `/api/app/video/<id>/` | Video detail (counts a view) |
| GET | `/api/app/video/<id>/player/` | Playback URL without side effects |
| POST | `/api/app/video/<id>/like/` | Like / unlike |
| POST | `/api/app/video/<id>/favorite/` | Favorite / unfavorite |
| POST | `/api/app/video/<id>/recommend/` | Recommend / unrecommend |
| GET | `/api/app/video/<id>/comments/` | Comments (paged) |
| POST | `/api/app/video/<id>/comment/` | Post a comment |
| POST | `/api/app/comment/<id>/like/` | Like a comment |

## Publishing

| Method | Path | Description |
|---|---|---|
| POST | `/api/app/publish/presign/` | Sign an R2 upload URL (`kind=video\|cover`) |
| POST | `/api/app/publish/video/` | Create the record from an uploaded key (`is_draft=true` for drafts) |

Upload flow: `presign` → client PUT → `publish/video/` with the returned `r2_key`.
The file never passes through the application server.

## Creator center

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/creator/works/?tab=video\|article&status=&page=` | My works (`approved/pending/rejected/private/draft`) |
| POST | `/api/app/creator/works/visibility/` | Change visibility |
| POST | `/api/app/creator/works/delete/` | Delete a work |

## Messages

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/messages/` | In-app messages (incl. `sys_messages`) |
| GET | `/api/app/announcements/` | Site announcements (*anonymous*) |

## Social & library

| Method | Path | Description |
|---|---|---|
| GET | `/api/app/collections/` | Favorite folders |
| GET | `/api/app/history/` | Watch history (grouped by date) |
| GET | `/api/app/security/` | Security settings and linked accounts |
| POST | `/api/app/social/unlink/` | Unlink a third-party account |

## Developer

| Method | Path | Description |
|---|---|---|
| POST | `/api/shortlink/` | Create a short link (Bearer token) |
| GET | `/api/app/creator/transcode/` | Re-trigger transcoding |

## Conventions

- List endpoints use `page` (1-based) and return `has_more`;
- Session-mode writes need `X-CSRFToken`;
- Every response carries `ok`;
- Error codes: [error code reference](/api/error-codes).
