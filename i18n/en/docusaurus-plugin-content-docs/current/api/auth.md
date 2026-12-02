---
format: md
title: Authentication
sidebar_position: 2
slug: /api/auth
---

# Authentication

Two kinds of credentials:

| Credential | Used by | How |
|---|---|---|
| Session cookie (`sessionid`) | Web, in-app WebView | Sent automatically by the browser |
| Bearer token | Third-party apps, servers | `Authorization: Bearer <access_token>` |

## 1. Password login (session)

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"your_username","password":"your_password"}'
```

Common failures:

- `AUTH-1003` wrong account or password;
- `AUTH-1008` too many attempts (rate limited);
- `AUTH-1013` account banned;
- `AUTH-1012` account deleted.

### Email code login

```bash
# request a code
curl -s -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","send_code":true}'

# sign in with the code
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","code":"123456"}'
```

Codes are 6 digits and valid for 10 minutes; wrong or expired returns `USER-2006`.

## 2. OAuth (third-party apps)

### Authorization code

```
https://account.sytronichub.com/oauth/authorize?client_id=<id>&redirect_uri=<url>&scope=read&state=<nonce>
```

After consent you receive `<redirect_uri>?code=...&state=...`. Always verify `state`;
the `code` is single-use.

### Exchange for a token

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"client_id":"<id>","client_secret":"<secret>","code":"<code>","grant_type":"authorization_code"}'
```

```json
{ "ok": true, "access_token": "...", "expires_in": 3600, "refresh_token": "..." }
```

### Call the API

```bash
curl -s https://www.sytronichub.com/api/app/auth/state/ \
  -H "Authorization: Bearer <access_token>"
```

### Refresh

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"grant_type":"refresh_token","refresh_token":"<token>","client_id":"<id>"}'
```

Expired access tokens return 401 / `AUTH-1004`.

## 3. In-app third-party login

Apps open the authorization page in an in-app WebView, intercept the
`syhub://oauth/<provider>?code=...` callback, then exchange the one-time code:

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/oauth/exchange/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: <csrftoken>" \
  -d '{"provider":"github","code":"<one-time-code>"}'
```

Re-using a code fails with `AUTH-1005`.

## 4. CSRF

Session-mode writes need:

```
X-CSRFToken: <value of the csrftoken cookie>
```

GET/HEAD requests and Bearer-token calls do not.

## 5. Permissions

| Concept | Meaning |
|---|---|
| Anonymous | can read public content and profiles |
| Signed-in | can interact and publish |
| Real-name / binding | some writes require real-name verification (`PERM-1001`) |
| App scope | limits what a third-party app may access |
| Block | blocked users cannot see each other (`SOCIAL-5003`) |

## 6. Sign out

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/logout/ \
  -H "X-CSRFToken: <csrftoken>"
```

For Bearer tokens, hand the refresh token to the revoke endpoint described in the
developer console.
