---
format: md
title: API error handling
sidebar_position: 4
slug: /help/developers-and-api/api-error-handling
---

# API error handling

## Response shape

```json
{ "ok": false, "code": "AUTH-1003", "message": "Incorrect account or password" }
```

- `code` is stable — branch on it;
- `message` is user-facing and may change — never branch on it;
- The HTTP status accompanies it (401/403/404/429/500/503).

## Prefixes

| Prefix | Domain |
|---|---|
| `AUTH` | session and login |
| `USER` | accounts and profiles |
| `CONTENT` | content and comments |
| `MEDIA` | images and media |
| `SOCIAL` | social and library |
| `SEARCH` | search |
| `NOTIFY` | notifications and email |
| `PAY` | particles and support |
| `SYS` | system and access |

Full list: [error code reference](/api/error-codes).

## Debugging

1. Start from the HTTP status (4xx parameters/permissions, 5xx server side);
2. Then read `code` for the exact cause;
3. Check headers: `Authorization`, `Content-Type`, `Accept-Language`;
4. Check timestamps and signatures if any are expired;
5. On 429, back off according to `Retry-After` instead of retrying immediately.

## Retry policy

- 5xx and network errors: exponential backoff, max 3 attempts;
- 4xx: do not retry, fix the request first;
- Writes (publish, support): make them idempotent before retrying.
