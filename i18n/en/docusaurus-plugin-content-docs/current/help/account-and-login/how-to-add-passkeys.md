---
format: md
title: How to add passkeys
sidebar_position: 4
slug: /help/account-and-login/how-to-add-passkeys
---

# How to add passkeys

Passkeys can be stored on iOS / Android devices or on a physical security key.
Signing in with a passkey on a new device skips the extra verification step.

## Add a passkey

1. Open the account site **https://account.sytronichub.com**;
2. Click **Passkeys**, or open **/settings/passkeys** directly;
3. Click **Add passkey**;
4. Give it a name (for example "My iPhone");
5. Choose where to store it (this device / iCloud Keychain / Google Password Manager / security key);
6. Verify with fingerprint or face, done.

**Note:** some browsers or embedded components do not support passkeys — for
example in-app WebViews. If you see an "unsupported" message, open the page in
Safari or Chrome.

## Signing in

On the login page choose **Use a passkey**, pick the device and verify with your
biometrics — no password needed.

## Manage and remove

The same page (`/settings/passkeys`) lists all passkeys and lets you rename or
delete them. If a device is lost: sign in another way → delete that entry →
add a new passkey for the current device.

## FAQ

- **How many can I add?** Several; one per phone and one per laptop is recommended.
- **Do I need to re-add after switching devices?** Yes, passkeys are bound to a
  device or keychain.
- **`USER-2016`** means your email is not bound yet — bind it first.
