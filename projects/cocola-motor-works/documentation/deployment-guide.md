# Cocola Motor Works — Live Website Deployment Guide

**Production website:** https://cocolamotors.com/

## Scope

This guide documents production deployment and hosting operations for the Cocola Motor Works live website at the domain root. The website's planning, design, frontend development, and deployment were handled by me, including domain, DNS, hosting, and cPanel configuration.

The separate `/cmw/` preview path is not the production deployment described here. That path uses an existing/supplied implementation and my contribution there is limited to deployment and configuration.

## 1. Pre-deployment checks

- Confirm the authorized domain, hosting account, document root, and release window.
- Confirm the approved website files and referenced media/assets.
- Check local links and relative asset paths against the intended production directory structure.
- Review responsive layout and browser behavior using the [responsive testing checklist](responsive-testing-checklist.md).
- Back up the current production website files and relevant configuration before changing them.
- Keep hosting, registrar, and DNS credentials in an approved password manager. Never publish them in this repository.

## 2. Domain, DNS, and hosting

Domain and DNS settings depend on the registrar, DNS provider, and hosting platform in use. Use the actual values from the authorized provider; never copy guessed IP addresses or sample records into production.

Verify:
- The production domain resolves to the intended hosting service.
- The domain is mapped to the correct hosting document root in cPanel.
- Any required `www` hostname behavior is intentional and consistent.
- HTTPS is enabled and the certificate covers the hostname.
- HTTP redirects to HTTPS where configured and required.

## 3. Deploy through cPanel

1. Sign in to the authorized hosting control panel.
2. Confirm the document root assigned to `cocolamotors.com`; do not assume it is `public_html/` if cPanel shows a different mapping.
3. Back up the current live website files and existing `.htaccess`.
4. Upload the approved release files to the confirmed production document root, preserving the intended folder structure.
5. Confirm the main page and all referenced CSS, JavaScript, image, font, and media files are present.
6. Check file and directory permissions against the hosting provider's recommendations. Avoid restrictive permissions that prevent the web server from reading public website assets.
7. Open the live domain over HTTPS and complete the post-deployment checks.

## 4. Apache and `.htaccess`

Apache configuration may control default index handling, redirects, URL rewriting, and access restrictions.

Before editing `.htaccess`:
- Download a backup of the existing file.
- Review existing rewrite, redirect, and security rules.
- Make changes only for the intended production website behavior.
- Avoid replacing unrelated rules or copying rules from the separate `/cmw/` preview.
- Apply one change at a time and test immediately.
- Restore the backup if a change causes an error or unexpected redirect.

## 5. Post-deployment validation

Check:
- The homepage and important pages load on the production domain.
- Navigation and internal links resolve correctly.
- Images, fonts, CSS, JavaScript, and media load without missing-file errors.
- The layout works at common desktop and mobile widths.
- HTTPS is valid and no mixed-content warnings appear.
- Redirects and URL behavior are correct.
- No unintended directory listing or public access to backup/configuration files is exposed.

For basic HTTP response checks, replace the placeholder with the production hostname:

```bash
curl -I https://<domain>
curl -L -I https://<domain>
```

A successful HTTP status alone does not prove the website is functioning correctly. Inspect the rendered page and browser Network/Console panels as well.

## 6. Rollback

If a release causes a critical issue:

1. Stop further changes.
2. Identify the last known-good backup.
3. Restore the previous website files and any changed hosting configuration.
4. Re-test the homepage, key links, assets, and HTTPS.
5. Record the cause, rollback action, and follow-up work in the appropriate internal record.

## 7. Deployment record

Record the release date, change summary, document-root reference, validation result, backup location, rollback method, and responsible owner in an approved internal system. Do not put credentials, private DNS account details, server secrets, or confidential business information in GitHub.
