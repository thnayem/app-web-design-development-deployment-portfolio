# Hosting Setup, Access Errors and Troubleshooting Record

## Deployment target

The test deployment was isolated under:

```text
public_html/
├── existing website files and root .htaccess
└── cmw/
    ├── index.html or the selected entry page
    └── media/
```

The intended test URL was:

- https://cocolamotors.com/cmw/

A direct page URL was also used during testing:

- https://cocolamotors.com/cmw/motors-coming-soon.html

The exact entry filename must match the file uploaded to the directory. Apache commonly serves `index.html` automatically when directory indexing is configured, but do not assume the directory URL will work if only a differently named HTML file exists.

## Important isolation decision

Keep the existing root `.htaccess` and root website files unchanged while testing under `/cmw/`. The root already had an unrelated redirect for an old product URL. Do not replace the root rewrite configuration with a small test configuration.

If a project-specific `.htaccess` is genuinely required, place it inside `public_html/cmw/` and test it independently. First save a copy of any existing file. Add only the minimum required directives.

## 403 Forbidden troubleshooting

A 403 response can be caused by directory/file permissions, ownership, access rules, missing index files when directory listing is disabled, or hosting security policy.

Checks used during this work:
1. Confirm the folder and HTML entry file exist in the expected `cmw/` directory.
2. Confirm the URL maps to that directory.
3. Confirm an index document exists for the directory URL, or open the exact HTML filename.
4. Review the local and parent `.htaccess` rules.
5. Check directory and file permissions using the hosting provider's recommended values.
6. Check that media files and their parent directories are readable by the web server.

A mode such as `0600` on a public HTML or media file normally prevents the web server from reading it unless the hosting environment has unusual ownership/ACL behavior. Do not use restrictive owner-only permissions for public web assets. Apply the hosting provider's standard safe permissions and avoid broad write permissions.

## Media not loading

When the page loads but the logo or product images do not:
- Verify exact filename spelling and capitalization.
- Verify the relative path from the HTML file.
- Confirm the media folder was extracted in the expected location.
- Check parent-directory traversal permissions and file readability.
- Inspect browser developer tools for 403/404 responses.
- Confirm that the upload/extraction completed without skipped files.

The newer homepage uses paths such as `media/brands/cmw-logo.png`, `media/corporate/motors-banner.mp4`, and `media/models/<model>/01-lead.jpg`.

## Upload and extraction notes

Direct folder upload attempts in cPanel caused an HTTP 400 during the earlier process. The ZIP extraction workflow was selected as the more reliable way to preserve nested directories. After extraction, inspect the resulting directory tree before testing.

## Release validation

After each change:
- Open the exact test URL in a private browser window.
- Verify logo, banner video and every model image.
- Test desktop and mobile navigation.
- Check all CTA and telephone links.
- Inspect browser console and Network panel.
- Confirm the root website still behaves as before.
- Record the final permissions and release date in the operator's private handover record.

Do not publish hosting credentials, account names, private IP addresses, or control-panel screenshots containing sensitive information.
