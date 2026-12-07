# Cocola Food Products — Test Deployment Guide

**Production website:** https://cocolafood.com/  
**Separate test deployment:** https://cocolafood.com/testnew/

## Scope and ownership

This guide covers deployment and hosting-side configuration of an existing/supplied website package under the isolated `/testnew/` path. My work here is deployment, Apache configuration, media/asset path correction, permission checks, and hosting troubleshooting.

The original website design and development are not claimed. The production website root is separate and must remain untouched by test-path deployment work.

## 1. Intended directory layout

The supplied website files should be deployed under the domain's actual document root, inside the `testnew/` directory.

Example layout:

```text
<domain-document-root>/
├── existing production website files
└── testnew/
    ├── index.html
    ├── .htaccess
    ├── supplied page files and folders
    └── supplied assets and media
```

Confirm the actual document root in cPanel before uploading. Do not create an unintended nested path such as `testnew/testnew/`.

## 2. Safe deployment steps

1. Open cPanel File Manager and confirm the document root assigned to `cocolafood.com`.
2. Back up the existing `testnew/` directory and its current `.htaccess`, if present.
3. Upload and extract the supplied website package into the `testnew/` directory.
4. Confirm that the entry page is directly inside `testnew/` and not inside an extra extracted subfolder.
5. Preserve the supplied folder structure for pages, images, stylesheets, scripts, fonts, and other assets.
6. Check that links and asset references resolve from the `/testnew/` URL path.
7. Review the test directory's `.htaccess` rules before testing the site.
8. Validate the test URL and inspect browser Network/Console errors for missing files or blocked requests.

## 3. File and directory permissions

Use permissions appropriate to the hosting provider and the file's purpose. On many standard Apache/cPanel shared-hosting setups, public directories commonly use `0755` and public static files commonly use `0644`; confirm provider guidance and existing ownership before changing anything.

- Do not apply one permission recursively without checking file types and hosting requirements.
- Avoid `0600` for public assets if it prevents the web server from reading them.
- Do not make files or directories world-writable.
- Keep sensitive configuration files and backups outside public access where possible.

## 4. Apache `.htaccess` and subdirectory behavior

The test path may need rewrite or URL-base adjustments because it is served from a subdirectory rather than the domain root.

- Keep test-specific rewrite rules inside `/testnew/.htaccess` wherever possible.
- Review inherited rules in parent directories before changing anything.
- Do not replace the production root `.htaccess` as part of this test deployment.
- Back up the current file before editing.
- Change one rule at a time and test the result.
- Check for redirects that accidentally send test requests to the production root or another path.

## 5. Media and asset troubleshooting

If page text loads but images, fonts, stylesheets, scripts, or other media do not:

1. Open browser Developer Tools and inspect the Network panel.
2. Identify the exact failed request and response status.
3. Check whether the referenced path incorrectly assumes the website is installed at the domain root.
4. Verify filename capitalization and the deployed directory structure.
5. Confirm the target file exists and is readable by the web server.
6. Correct only the affected asset references or configuration, then retest the page.

## 6. 403 and 404 troubleshooting

For a 403 response:
- Confirm directory traversal permissions on the parent path.
- Confirm that the requested directory contains an allowed index file.
- Review access-deny directives in the test directory and inherited `.htaccess` files.
- Check the hosting provider's Apache error log for the actual cause.

For a 404 response:
- Confirm the domain's document root and exact `testnew` directory name.
- Confirm the requested file exists at the expected path.
- Check capitalization and relative links.
- Review rewrite rules and asset URLs.

If isolating an `.htaccess` issue, back up and temporarily rename only the test directory's file, then restore it after the test. Do not rename or modify the production root's `.htaccess` for this purpose.

## 7. Test isolation and indexing

- Keep the test deployment separate from the production homepage and production files.
- Prevent test pages from being indexed while they are not intended for public search, using an appropriate `noindex` directive or access restriction.
- Verify that test-only redirects and rewrite rules do not affect the production root.
- Remove test content or restrict access when the test is complete, according to the site owner's approval.

## 8. Validation checklist

- [ ] `https://cocolafood.com/testnew/` loads the intended test page.
- [ ] The production homepage at `https://cocolafood.com/` remains unaffected.
- [ ] Internal links resolve within the intended test path.
- [ ] Images, CSS, JavaScript, fonts, and other assets load correctly.
- [ ] No unintended redirect sends visitors away from the test path.
- [ ] File and directory permissions allow access without granting unnecessary write access.
- [ ] Test content is not indexed unintentionally.
- [ ] Backup and rollback path are available.

## 9. Security

Never publish cPanel credentials, registrar or DNS account details, private keys, customer data, backups, or confidential production configuration in this repository. Confirm the target path and take a backup before changing rewrite rules, permissions, or deployed files.
