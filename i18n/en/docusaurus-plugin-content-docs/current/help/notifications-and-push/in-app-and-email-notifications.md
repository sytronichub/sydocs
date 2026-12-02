---
format: md
title: In-app and email notifications
sidebar_position: 2
slug: /help/notifications-and-push/in-app-and-email-notifications
---

# In-app and email notifications

## In-app notifications

“Notifications” groups them by type:

- **Interaction**: likes, comments, follows, mentions, message summaries;
- **Review**: approval or rejection, appeal results;
- **System**: announcements, events, security alerts.

The unread count appears in the navbar and on the app's message tab. Individual items
can be marked as read.

## Email notifications

After binding an email you can choose to receive:

| Type | Default |
|---|---|
| Review results | configurable under Settings → Notifications |
| Security alerts (new device, password change) | same |
| Interaction digests | same |
| Events and marketing | same |

What the settings page shows is authoritative.

Bounces (address missing, blocked) are recorded; three consecutive bounces suspend
sending until the address is re-verified.

## Turning notifications off

**Settings → Notifications** lets you disable interaction, review and marketing
notifications separately. Disabled types still appear in-app, just without push.

## Errors

- `NOTIFY-7001` saving settings failed → refresh and retry;
- `NOTIFY-7002` push service unavailable → retry later;
- `NOTIFY-7003` email sending failed → check that the mailbox can receive mail.
