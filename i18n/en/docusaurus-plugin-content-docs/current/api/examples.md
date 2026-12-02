---
format: md
title: Examples
sidebar_position: 5
slug: /api/examples
---

# Examples

A full walkthrough: handshake → login → feed → interact → publish (optional).
Examples use `curl`; other languages just need the same headers and JSON bodies.

## 0. Setup

```bash
BASE="https://www.sytronichub.com"
JAR="cookies.txt"
```

## 1. Handshake

```bash
curl -s "$BASE/api/app/boot/" -H "Accept-Language: en" | jq .
```

The response contains the endpoint path table and the account site URL.

## 2. Sign in

```bash
curl -s -c "$JAR" -X POST "$BASE/api/app/auth/login/" \
  -H "Content-Type: application/json" \
  -H "Accept-Language: en" \
  -d '{"account":"your_username","password":"your_password"}' | jq .
```

After this, `cookies.txt` holds `sessionid` and `csrftoken`.

```bash
CSRF=$(awk '$6=="csrftoken"{print $7}' "$JAR")
```

## 3. Verify the session

```bash
curl -s -b "$JAR" "$BASE/api/app/auth/state/" | jq '.user.username'
```

## 4. Read the feed

```bash
curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=1" | jq .
```

Paging:

```bash
for p in 1 2 3; do
done
```

## 5. Like and favorite

```bash
VIDEO=123

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/favorite/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

The `count` / `state` fields in the response are ready to drive your UI.

## 6. Post a comment

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/comment/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{"content":"Nice one"}' | jq .
```

## 7. Follow a user

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/user/456/follow/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

## 8. Publish a video (direct upload)

### 8.1 Presign

```bash
SHA=$(sha256sum clip.mp4 | cut -d' ' -f1)

curl -s -b "$JAR" -X POST "$BASE/api/app/publish/presign/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d "{\"filename\":\"clip.mp4\",\"sha256\":\"$SHA\",\"kind\":\"video\"}" | jq .
```

You get `upload_url` and `r2_key`.

### 8.2 Upload

```bash
curl -s -X PUT "<upload_url>" -H "Content-Type: video/mp4" --upload-file clip.mp4
```

### 8.3 Create the record

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/publish/video/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{
    "r2_key": "<r2_key>",
    "title": "My first video",
    "description": "testing",
    "visibility": "public"
  }' | jq .
```

New content is `pending` until reviewed. Add `"is_draft": true` to keep it as a draft.

## 9. Handle errors

```bash
resp=$(curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}')

echo "$resp" | jq -r 'if .ok then "ok" else "\(.code): \(.message)" end'
```

| Rule | Why |
|---|---|
| Branch on `code` | `message` changes with language and copy |
| Back off on 429 | honour `Retry-After` |
| Never retry 4xx | fix parameters or permissions first |
| Keep writes idempotent | reuse the same `r2_key` when publishing |

Full list: [error code reference](/api/error-codes).
