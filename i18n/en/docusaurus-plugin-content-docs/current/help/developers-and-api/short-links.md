---
format: md
title: Short links and domain registration
sidebar_position: 3
slug: /help/developers-and-api/short-links
---

# Short links and domain registration

## Why register a domain

Short links redirect, so the destination domain must be registered and approved to
prevent the service from being used as a phishing hop.

## Registration

1. Developer console → **Short links** → **Register domain**;
2. Enter the domain (for example `example.com`) and describe the purpose;
3. Once approved, links under that domain can be shortened.

## Creating a short link

```bash
curl -X POST https://www.sytronichub.com/api/shortlink/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com/post/1"}'
```

Returns `{"ok": true, "short_url": "https://sy.hub/abc123"}`.

## Errors

| Code | Meaning | Fix |
|---|---|---|
| `SYS-9007` | domain not registered, not approved, or disabled | register it in the console |
| `SYS-9008` | short link missing or expired | check the code or create a new one |
| `SYS-9009` | invalid destination, or pointing at the shortener itself | use a valid destination |
| `SYS-9004` | too many requests | slow down creation |

## Statistics

The console shows clicks, referrers and regions per short link, aggregated by day.
Retention is documented in the console.
