---
format: md
title: Push notifications not arriving
sidebar_position: 3
slug: /help/notifications-and-push/push-notifications-troubleshooting
---

# Push notifications not arriving

Work through these in order; most cases are solved by step 1–3.

## 1. System permission

- iOS: Settings → Notifications → Sytronic Hub → allow notifications, banners, sounds, badges.
- Android: Settings → Apps → Sytronic Hub → Notifications → allow; some vendors also
  require autostart and background-running permissions.

## 2. In-app settings

Check whether the type is disabled under **Settings → Notifications**, and whether the
Do Not Disturb window covers the current time.

## 3. Push token

- Sign out and sign in again to re-register the token;
- After changing devices or reinstalling, the old token is dead — sign in again;
- Battery saver and background restrictions can block push; whitelist the app.

## 4. Platform side

- Total push outages return `NOTIFY-7002`; wait for recovery;
- Some vendor channels require the store build; web builds or test packages may not receive.

## 5. Still nothing

Send support: device model, OS version, app version and roughly when it happened, so
they can check push logs.
