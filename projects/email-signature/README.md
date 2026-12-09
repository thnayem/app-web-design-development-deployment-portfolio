# Professional Email Signature

A self-contained, table-based HTML email signature for Md. Tanvir Hossain.

## Live preview

https://thnayem.github.io/app-web-design-development-deployment-portfolio/projects/email-signature/

## Source

- [signature.html](signature.html) — final HTML with an embedded 72 × 72 JPEG portrait.
- [Outlook setup](docs/OUTLOOK-SETUP.md)
- [Implementation notes](docs/IMPLEMENTATION.md)
- [Troubleshooting guide](docs/TROUBLESHOOTING.md)
- [Deployment and verification](docs/DEPLOYMENT.md)

## Design specification

- Maximum card width: 580 px.
- 72 × 72 px square portrait with rounded corners.
- JPEG portrait embedded as a Base64 data URI; no external image host.
- Navy and blue corporate palette, blue vertical accent, light rounded card border.
- Phone, WhatsApp, portfolio, LinkedIn and GitHub links.
- Two blank lines before “Best regards,” and one blank line after it.
- Inline CSS and presentation tables for email-client compatibility.

## Use

Open `signature.html` in a browser, copy the rendered signature, then paste it into Outlook's signature editor. Follow the Outlook guide. Always send a test message and inspect the received message.

## Validate

```bash
python scripts/validate_signature.py
```

## Compatibility boundary

The browser preview validates HTML rendering, not Outlook rendering. Some Outlook versions strip or reject Base64 image data when pasting. If that happens, use Outlook's Insert Picture command with the supplied local portrait. Rounded corners and CSS styling may also vary between email clients.

## Privacy

The repository is public. The embedded portrait can be extracted by anyone who can view the source. Only publish contact details and images intended for public use.
