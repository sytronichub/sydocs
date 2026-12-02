---
format: md
title: QR login and device management
sidebar_position: 5
slug: /help/account-and-login/qr-login-and-devices
---

# QR login and device management

## QR login

1. On the web login page choose **QR login** — a code appears;
2. Open an already signed-in app and use **Scan**;
3. Confirm "Log in on &lt;device name&gt;" on the phone; the web page signs in automatically.

Codes expire after **2 minutes** (`AUTH-1010`); declining on the phone returns `AUTH-1016`.

Do **not** scan when:

- you are on a shared or public computer;
- the QR code comes from an unknown page;
- the page asks for extra passwords after scanning.

## Devices

**Settings → Login devices** lists device name, browser/OS, IP region and last activity.

- Sign out one device: **Sign out** on the row;
- Sign out all others: one click — use it when you suspect a compromise;
- Changing your password invalidates every existing session.

## Spotting a suspicious session

- a city or device you never used;
- activity at times you do not use the site;
- several locations active at once.

Response: change the password → enable two-factor (requires a bound email) →
sign out other devices → check **Third-party accounts** for unknown bindings.
