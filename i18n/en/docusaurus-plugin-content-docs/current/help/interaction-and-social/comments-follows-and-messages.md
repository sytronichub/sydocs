---
format: md
title: Comments, follows and messages
sidebar_position: 2
slug: /help/interaction-and-social/comments-follows-and-messages
---

# Comments, follows and messages

## Comments

- Comments cannot be empty (`CONTENT-3007`);
- You can like, reply (one level), report, and delete your own comments;
- Authors can turn comments off for a piece of content or restrict them to followers;
- Comments go through review; violations are removed.

## Following

- Follow and unfollow take effect immediately; the other side gets a notification;
- You cannot follow yourself (`SOCIAL-5005`);
- The profile shows a mutual-follow count;
- For private accounts the follow request needs approval; until then the button says "pending".

## Private messages

- In-app messages are shared with Sytronic Chat and sync between web and app;
- You cannot message yourself (`SOCIAL-5002`);
- If the other side blocked you, sending fails with `SOCIAL-5003`;
- You can only withdraw your own messages (`SOCIAL-5007`); the other side sees "message withdrawn";
- `SOCIAL-5001` (conversation not found) usually means the other side deleted it or the link expired.

## Notifications

Follows, comments, likes and @mentions generate notifications; each type can be turned
off under **Settings → Notifications**.
