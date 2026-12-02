---
format: md
title: Third-party login and binding
sidebar_position: 3
slug: /help/account-and-login/third-party-login-and-binding
---

# Third-party login and binding

Supported providers: **Google, Discord, GitHub** (QQ / WeChat follow what the login
page shows).

## Prerequisites

1. You have a working account on that provider;
2. You have already bound it under **Settings → Account & Security → Third-party accounts**.

Clicking a provider without binding it will not create or link an account.

## Binding and unbinding

- **Bind:** Settings → Account & Security → Third-party accounts → **Bind**, then
  approve on the provider's authorization page.
- **Unbind:** same place, **Unbind**. After that the provider can no longer sign you in.
- **You cannot unbind your last working login method** — that would lock you out.

## Google One Tap

Google One Tap is supported for faster sign-in. Whether the prompt appears depends
on your region and browser; follow the prompt when it shows up.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `AUTH-1005` third-party verification failed | callback code expired or reused | return to login and authorize again |
| `AUTH-1006` Google verification failed | token validation failed | fix system clock, then retry |
| `AUTH-1007` Google email unverified | Google account has no verified email | verify it in Google first |
| `AUTH-1011` missing Google login info | browser blocked the callback | allow third-party cookies |
| `USER-1001` incomplete account info | provider returned partial profile | sign in with password instead |

## Security

No Sytronic Hub page will ever ask for your provider password. Authorization pages
only need your consent — you never type your Sytronic Hub password there.
