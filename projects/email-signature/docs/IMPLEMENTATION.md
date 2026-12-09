# Implementation Notes

## Requirements

- Corporate navy/blue visual identity.
- Personal portrait rendered at 72 × 72 px without distortion.
- Rounded portrait corners, blue vertical separator and rounded outer card.
- Contact links for phone, WhatsApp, portfolio, LinkedIn and GitHub.
- Professional tagline below a horizontal divider.
- No external image dependency.
- Table-based structure and inline CSS.

## Layout

1. A 40 px table spacer represents two 20 px blank lines before “Best regards,”.
2. “Best regards,” uses Arial, 13 px font and 20 px line height.
3. A 20 px bottom margin represents one blank line after it.
4. Main card maximum width is 580 px, with a 1 px light border and 12 px radius.
5. Portrait is 72 × 72 px; its cell is 78 px wide with 3 px right padding.
6. Blue vertical separator is 3 px wide; details begin after 10 px padding.
7. Horizontal rules separate identity, contact links and tagline.

## Image embedding

The image is stored in the HTML as:

```html
<img src="data:image/jpeg;base64,..." width="72" height="72" alt="Md. Tanvir Hossain">
```

The embedded image removes the need for a remote image URL. The standalone `photo-72x72.jpg` file is supplied as an Outlook-native insertion fallback. If the portrait changes, update the Base64 payload in both the source and preview HTML and replace the fallback asset.

## Compatibility

- Tables and inline styles avoid reliance on flexbox/grid.
- Explicit dimensions reduce image scaling ambiguity.
- Rounded corners and `object-fit` are enhancements and may be ignored by some clients.
- Base64 image data URI support is inconsistent across Outlook versions and email clients.
- Browser preview does not prove message-rendering compatibility.

## Change procedure

1. Edit `signature.html`.
2. Copy it byte-for-byte to `docs/index.html`.
3. Run `python scripts/validate_signature.py`.
4. Review the browser preview.
5. Send test messages through Outlook and inspect the received copies.
6. Commit source and preview together.
