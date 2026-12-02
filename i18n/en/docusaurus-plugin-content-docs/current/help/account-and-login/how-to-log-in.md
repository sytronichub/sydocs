---
format: md
title: How to log in to Sytronic Hub
sidebar_position: 2
slug: /help/account-and-login/how-to-log-in
---

# How to log in to Sytronic Hub

Sytronic Hub supports password, email code, third-party accounts and QR login.
Whatever you use, the website, iOS and Android apps share one account: likes,
follows, favorites and history stay in sync.

## 1. Username and password

1. Open the login page.
2. Enter your **username** or **registered email**.
3. Enter your password and tick the agreement.
4. Press **Log in**.

Notes:

- The button stays disabled until you accept the agreement.
- Passwords are case sensitive; a full-width IME can break input — use the eye
  icon to reveal what you typed.
- `AUTH-1003` means wrong account or password. Repeated failures trigger
  `AUTH-1008` (too many attempts), which clears after about 10 minutes.

## 2. Email code

Switch to **Email code** on the login page and enter your registered email to
receive a 6-digit code (valid for 10 minutes).

If no mail arrives: check spam first; corporate mail gateways often block it.

## 3. Third-party accounts

Currently **Google, Discord and GitHub** (QQ / WeChat availability depends on what
the login page shows).

**Important:** you must bind the provider first, under
**Settings → Account & Security → Third-party accounts**. Without binding, that
provider cannot sign you in.

## 4. QR login

Choose **QR login** on the web, scan with an already signed-in app, then confirm
on the phone. QR codes expire after 2 minutes (`AUTH-1010`); declining on the phone
returns `AUTH-1016`.

## 5. Sessions

- Sessions last 30 days by default;
- Changing the password or deleting the account invalidates old sessions (`AUTH-1004`);
- **Settings → Login devices** lists devices and lets you sign out the others.
