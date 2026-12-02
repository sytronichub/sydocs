---
format: md
title: Verification codes and common login errors
sidebar_position: 4
slug: /help/account-security-and-data/verification-codes-and-errors
---

# Verification codes and common login errors

## Types of codes

| Scenario | Format | Validity | Notes |
|---|---|---|---|
| Email login | 6 digits | 10 minutes | one resend per 60 seconds |
| Forgot password | 6 digits | 10 minutes | resending invalidates the old code |
| Unusual login | 6 digits | 10 minutes | requires login verification to be on |
| Registration | 6 digits | 10 minutes | rate limited per mailbox |

## Not receiving the code

1. Check spam / promotions folders;
2. Corporate mail gateways often block it — try a personal mailbox;
3. Re-check the address (a common typo is `gmail.con`);
4. Requests are rate limited; wait 10 minutes;
5. Still nothing: use a third-party provider (Google / GitHub) instead.

## Error reference

- `USER-2006` code invalid or expired → request a new one; issuing a new code voids the old one.
- `USER-2007` account has no bound email, verify with password → sign in with password, then bind an email.
- `USER-2008` wrong password → check case and input method.
- `AUTH-1004` session expired → refresh and sign in again.
- `AUTH-1008` too many attempts → wait 10 minutes.
- `NOTIFY-7003` email sending failed → retry later, or use another mailbox.

## Security reminder

No page on this site asks for your password or verification code. If you receive
such a request in a message, report it.
