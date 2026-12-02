---
format: md
title: Creating apps and OAuth integration
sidebar_position: 2
slug: /help/developers-and-api/developer-apps-and-oauth
---

# Creating apps and OAuth integration

## 1. Create an app

1. Sign in and open **https://developer.sytronichub.com**;
2. Create an app: name, description, homepage, **redirect URI**, purpose;
3. Submit for review (1–3 business days);
4. Once approved you receive `client_id` and `client_secret`.

`client_secret` is shown once at creation — store it on your server, never in front-end code.

## 2. Authorization code flow

1. Redirect the user to:
   `https://account.sytronichub.com/oauth/authorize?client_id=…&redirect_uri=…&scope=read&state=…`
2. After consent they return to your `redirect_uri` with `code` and `state`;
3. Exchange the code server-side:

```bash
curl -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"client_id":"...","client_secret":"...","code":"...","grant_type":"authorization_code"}'
```

4. Send `Authorization: Bearer <access_token>` on every call.

## 3. Things that break integrations

- `redirect_uri` must match the registered one **exactly** (scheme, port, trailing slash);
- Always validate `state` to prevent CSRF;
- `code` is single-use; reusing it fails with `AUTH-1005`;
- Expired tokens return `AUTH-1004` — refresh or re-authorize;
- Request the minimum `scope` you need.

## 4. Debugging

Every error carries a `code`; see the [error code reference](/api/error-codes).
