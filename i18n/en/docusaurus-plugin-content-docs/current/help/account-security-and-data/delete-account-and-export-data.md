---
format: md
title: Deleting your account and exporting data
sidebar_position: 3
slug: /help/account-security-and-data/delete-account-and-export-data
---

# Deleting your account and exporting data

## Three things to know before deleting

1. **Your username is not released** — it cannot be registered again, which prevents impersonation.
2. **There is a cooling-off period** (7 days by default). Signing in during it shows
   "cooling-off period, confirm whether to continue deleting" (`USER-2010`), and you can cancel.
3. **Data is not recoverable.** Content, comments and messages are removed when the
   cooling-off period ends. Public content others have already quoted may remain as a snapshot.

## Deleting

1. **Settings → Account & Security → Delete account**;
2. Read the impact notice and type your username to confirm;
3. The cooling-off period starts; you can cancel from the same page;
4. After it ends the account becomes deleted: sign-in fails (`AUTH-1012`) and the
   profile keeps only public works with a deleted marker.

## Exporting your data (actual flow)

The entry point is in the **footer**:

1. Any page on the main site → footer **Personal data collection** (`/personal-data`);
2. Click **Export my data**;
3. **Identity verification**: enter your current password **or** get a code on your
   bound email — either one;
4. Enter the **email that should receive the data**, send the code, and check that
   mailbox for a 6-digit code (valid 10 minutes);
5. Type the code on the page and confirm — the system then generates and delivers the data.

Notes:

- A wrong code can be retried; an expired one means starting the request again;
- If the session is lost (for example you close the page), restart from step 1;
- The export contains profile, work list and metadata, comments, favorites, watch
  history and interaction records — not other people's private messages or internal
  review records.

## When sign-in is restricted

| Message | Meaning | What to do |
|---|---|---|
| `AUTH-1013` | Account banned | Read the reason, appeal through the Help Center |
| `AUTH-1014` | Blocked by risk control | Contact support with your usual environment |
| `AUTH-1015` | Memorial account | Cannot sign in; profile is read-only |
| `AUTH-1008` | Too many attempts | Wait about 10 minutes |
