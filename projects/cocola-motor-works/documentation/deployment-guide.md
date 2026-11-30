# Website Deployment Guide

This guide covers a static HTML website deployed to Apache-compatible hosting, including cPanel shared hosting. Adapt paths and controls to the actual hosting provider. Do not copy example settings blindly into a live site.

## 1. Before deployment

- Confirm the approved domain, hosting account, document root, and release window.
- Confirm that the final HTML and all referenced assets are approved for publication.
- Check that local links and relative media paths resolve correctly.
- Run the responsive and browser checks in [the testing checklist](responsive-testing-checklist.md).
- Save a copy of the current website files before replacing anything.
- Keep credentials in an approved password manager. Never put them in this repository.

## 2. Project files

- `index.html`: website page markup and styling.
- `assets/videos/motors-banner.mp4`: locally hosted banner video.
- `deployment/apache-rewrite-rules.example`: optional Apache example; not required for a basic static page.

## 3. Deploy through cPanel File Manager

1. Sign in to the authorized hosting control panel.
2. Open the document root assigned to the website (often `public_html/`, but verify the actual domain mapping).
3. Back up the current website files before making changes.
4. Upload the approved project files while preserving the directory structure.
5. Confirm that `index.html` is in the correct document root.
6. Confirm that the video exists at `assets/videos/motors-banner.mp4`.
7. Check file and directory permissions against the hosting provider's recommendations.
8. Visit the website over HTTPS and complete the post-deployment checklist.

## 4. Apache notes

Apache normally serves `index.html` as a default index file. The example in `deployment/apache-rewrite-rules.example` disables directory listing and declares the index file. It is optional.

Before editing `.htaccess`:
- Download a backup of the existing file.
- Read and understand existing rewrite, redirect, and security rules.
- Avoid replacing unrelated application rules.
- Apply one change at a time and test immediately.
- Restore the backup if the change causes an error.

## 5. Domain, DNS, and HTTPS

DNS records and certificate issuance depend on the domain registrar, DNS provider, and hosting platform. Confirm the correct target values with the authorized provider; do not copy guessed IP addresses or sample records into production.

Validate:
- The intended hostname resolves to the correct hosting service.
- Both apex and `www` hostnames behave as intended, if both are in use.
- HTTP redirects to HTTPS where required.
- The certificate is valid and covers the hostname.
- No mixed-content requests appear in browser developer tools.

## 6. Basic HTTP validation

Replace `<domain>` with the approved hostname:

```bash
curl -I https://<domain>
curl -L -I https://<domain>
```

A successful response code alone does not prove that the page is correct. Also inspect the rendered page, media requests, links, and mobile layout.

## 7. Video troubleshooting

If the page loads but the video does not:

1. Inspect the browser Network panel for the requested media URL and response.
2. Confirm the exact file name and capitalization.
3. Confirm that the relative path matches the deployed folder structure.
4. Check file size, upload completeness, and hosting storage limits.
5. Confirm the server serves MP4 with an appropriate media type.
6. Check browser autoplay behavior; muted playback is commonly required.
7. Test on a second browser and a mobile device.

## 8. Rollback

If a release causes a critical issue:

1. Stop further changes.
2. Identify the last known-good backup.
3. Restore the previous files and any changed hosting configuration.
4. Re-test the website and HTTPS behavior.
5. Record the cause, rollback time, and follow-up action.

## 9. Handover record

Record the domain, hosting provider, document root, release date, change summary, validation result, backup location, rollback method, and responsible owner in an approved internal system. Do not publish access details or credentials in GitHub.
