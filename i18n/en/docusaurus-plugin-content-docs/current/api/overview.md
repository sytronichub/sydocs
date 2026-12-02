---
format: md
title: Overview & quick start
sidebar_position: 1
slug: /api/overview
---

# Overview & quick start

Sytronic Hub exposes a REST/JSON API for videos, posts, moments, comments, danmaku,
user profiles and interactions. The website, iOS and Android apps all use the same API.

## Basics

| Item | Value |
|---|---|
| Base site | `https://www.sytronichub.com` |
| API prefix | `/api/app/` |
| Format | JSON (`Content-Type: application/json`) |
| Encoding | UTF-8 |
| Language | `Accept-Language` header (`zh-Hans`, `en`, `ja`, …) |
| Auth | Session cookie (web) or `Authorization: Bearer <token>` (apps) |
| Errors | `{"ok": false, "code": "AUTH-1003", "message": "..."}` |

## Quick start in 5 minutes

### 1. Handshake

```bash
curl -s https://www.sytronichub.com/api/app/boot/ \
  -H "Accept-Language: en"
```

`boot` returns site config, the account site URL, the chat URL and the endpoint path table.

### 2. Sign in

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. Check the session

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. Read the feed

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. Interact

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <csrftoken from cookie>" \
  -H "Content-Type: application/json" -d '{}'
```

## Writes and CSRF

Session-mode writes (POST/PUT/DELETE) must send `X-CSRFToken` taken from the `csrftoken`
cookie. Bearer-token calls do not need CSRF.

## Pagination

List endpoints take `page` (1-based) and return:

```json
{ "ok": true, "items": [], "page": 1, "has_more": false }
```

Increase `page` until `has_more` is `false`.

## Rate limits

| Identity | Limit |
|---|---|
| Anonymous | lower, per IP |
| Signed-in user | higher, per account |
| Third-party app | per application |

Exceeding the limit returns HTTP 429 with `SYS-9004`; back off according to `Retry-After`.

## Errors

Every error carries a stable `code`; the full list is in the
[error code reference](/api/error-codes). `message` is user-facing and may change —
never branch on it.

## Next

- [Authentication](/api/auth)
- [Endpoints](/api/endpoints)
- [Error handling](/api/errors)
- [Examples](/api/examples)
