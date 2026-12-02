---
format: md
title: Error handling
sidebar_position: 4
slug: /api/errors
---

# Error handling

## Response shape

```json
{
  "ok": false,
  "code": "AUTH-1003",
  "message": "Incorrect account or password"
}
```

- `code` — stable identifier. **Branch your logic on this.**
- `message` — user-facing text; it changes with language and copywriting.
- The HTTP status conveys the broad class (400/401/403/404/429/500/503).

## Status codes and code prefixes

| HTTP | Meaning | Typical prefixes |
|---|---|---|
| 400 | Validation / business rule failed | `VALIDATION` `USER` `CONTENT` `SYS-9003` |
| 401 | Not authenticated | `AUTH-1001` `AUTH-1004` |
| 403 | Forbidden | `PERM` `AUTH-1013` `SYS-9007` `SYS-9010` |
| 404 | Not found | `CONTENT` `USER-2002` `SOCIAL` `SYS-9005/9008` |
| 429 | Rate limited | `AUTH-1008` `SYS-9004` |
| 500 | Server error | `SYS-9001` |
| 503 | Service unavailable | `SYS-9002` `MEDIA-4005` `NOTIFY-7002` `CONTENT-3009` |

## Prefix reference

| Prefix | Domain | Typical case |
|---|---|---|
| `AUTH` | Session & login | not signed in, expired token, bad credentials |
| `USER` | Account & profile | user not found, username taken, bad code |
| `CONTENT` | Content & comments | missing content, under review, rejected |
| `MEDIA` | Images & media | unsupported format, too large, corrupted |
| `SOCIAL` | Social & library | folders, DMs, follow limits |
| `SEARCH` | Search | empty keyword |
| `NOTIFY` | Notifications | send failure, push unavailable |
| `PAY` | Particles | insufficient balance, support disabled |
| `SYS` | System & access | rate limit, missing resource, region block, short links |

## Quick reference

| Code | Meaning |
|---|---|
| `AUTH-1001` | Login required |
| `AUTH-1003` | Incorrect account or password |
| `AUTH-1004` | Session expired |
| `AUTH-1008` | Too many attempts |
| `PERM-1001` | Account lacks write permission (real-name / binding) |
| `USER-2002` | User not found |
| `USER-2006` | Verification code invalid or expired |
| `CONTENT-3001` | Content not found |
| `CONTENT-3005` | Content under review |
| `SOCIAL-5003` | The other user has blocked you |
| `PAY-8001` | Insufficient particle balance |
| `SYS-9003` | Invalid request parameters |
| `SYS-9004` | Too many requests |
| `SYS-9010` | Not available in your region |

All 80 codes: [error code reference](/api/error-codes).

## Debugging

1. **HTTP status first** — 4xx means parameters/permissions, 5xx means server side.
2. **Then `code`** — it pinpoints the business reason.
3. Check headers: `Authorization`, `X-CSRFToken`, `Content-Type`, `Accept-Language`.
4. Check the body is valid JSON — missing quotes and trailing commas cause most 400s.
5. On 429, honour `Retry-After` instead of retrying immediately.

## Retry policy

| Situation | Recommendation |
|---|---|
| 5xx / network error | exponential backoff (1s, 2s, 4s), max 3 attempts |
| 429 | wait for `Retry-After` |
| 4xx (other than 429) | do not retry; fix the request first |
| Writes (publish, support) | make it idempotent (reuse the same `r2_key`) |
