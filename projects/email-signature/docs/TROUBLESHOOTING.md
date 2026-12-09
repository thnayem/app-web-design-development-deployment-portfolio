# Troubleshooting Guide

## Portrait missing
Outlook may strip the Base64 data URI. Confirm it appears in a browser, inspect the received message, then use Outlook's Insert Picture control with `photo-72x72.jpg` if necessary.

## Portrait stretched
Keep the image square and preserve both HTML width/height attributes and CSS dimensions at 72 px.

## Rounded corners or card border missing
Some clients partially support or remove `border-radius`. The table content should remain readable. Check Outlook desktop, Outlook web and a second mailbox client.

## Best regards spacing wrong
The spacer before the text is 40 px (two 20 px lines); the bottom margin after it is 20 px (one line). Outlook may normalize margins, so verify the received copy.

## Links not clickable
Check the phone, WhatsApp, portfolio, LinkedIn and GitHub href values in `signature.html`; click each link in a received test message.

## Browser works but Outlook does not
Browser preview tests HTML display, not Outlook's editor or message pipeline. Use Outlook-native picture insertion as a fallback and test a real sent message.

## Validation fails
Run `python projects/email-signature/scripts/validate_signature.py`. The script checks HTML parsing, Base64 image integrity, required content, dimensions, spacing and source/preview parity.
