# Outlook Installation Guide

## Classic Outlook for Windows

1. Open `signature.html` in Edge or Chrome.
2. Select the rendered signature and copy it.
3. In Outlook, open **File → Options → Mail → Signatures**.
4. Create a new signature and paste the copied content.
5. Set it as the default for new messages and/or replies.
6. Save and send a test email.

## New Outlook for Windows

1. Open the HTML file in a browser and copy the rendered signature.
2. Open **Settings → Accounts → Signatures**.
3. Create a signature, paste the content, and save.
4. Choose the default signature for new messages and replies.
5. Send a test email.

## Outlook on the web

1. Open **Settings → Mail → Compose and reply**.
2. Create a signature and paste the rendered signature.
3. Save and set defaults if desired.
4. Send a test message and inspect the received copy.

## Embedded image fallback

The portrait is embedded as a Base64 JPEG data URI. Some Outlook builds sanitize or remove Base64 images during paste or sending. If the photo is missing:

1. Keep the rest of the signature layout.
2. Place the cursor in the portrait position in Outlook's editor.
3. Use **Insert Picture** and choose the local `photo-72x72.jpg` asset if downloaded from the repository.
4. Resize to 72 × 72 px.
5. Send a real test message and verify the received version.

The HTML is self-contained for browser preview, but Outlook support must be tested in the exact client and account configuration.
