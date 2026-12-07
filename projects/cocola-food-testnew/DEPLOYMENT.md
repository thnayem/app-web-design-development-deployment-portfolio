# cPanel deployment guide

## Intended layout

Upload and extract the deployment archive so these paths exist directly:

```text
public_html/
├── (existing production website files remain untouched)
└── testnew/
    ├── index.html
    ├── .htaccess
    ├── about.html
    ├── products.html
    ├── products/
    ├── career/
    └── assets/
```

Do not create an extra nested `testnew/testnew/` directory.

## Permissions

Use standard shared-hosting permissions:

- Directories: `0755`
- HTML, CSS, JavaScript, images, fonts and other files: `0644`
- `.htaccess`: `0644`

Avoid `0600` for website assets because the web server may not be able to read them.

## 404 troubleshooting checklist

1. In cPanel File Manager, open the domain's actual document root, usually `public_html/`.
2. Confirm the folder is exactly `public_html/testnew/`.
3. Confirm `index.html` is directly inside that folder, not inside another extracted folder.
4. Test both:
   - `https://cocolafood.com/testnew/`
   - `https://cocolafood.com/testnew/index.html`
5. If the direct `index.html` URL works but the folder URL fails, check the `DirectoryIndex index.html` directive and the folder's `.htaccess`.
6. If both fail, verify the domain's document root, folder/file names (case-sensitive), parent-directory permissions, and any parent `.htaccess` rewrite/deny rules.
7. Temporarily rename only `public_html/testnew/.htaccess` to `.htaccess.disabled` to isolate rewrite/configuration errors. Do not rename or edit the production root `.htaccess`. Restore the file after testing.
8. Check cPanel Metrics → Errors or the hosting provider's Apache error log for the exact cause.

## Isolation and indexing

The staging copy's `.htaccess` is intended to apply only inside `/testnew/`. Keep staging pages set to `noindex, nofollow` while they are being tested. Do not modify the domain-root homepage or root `.htaccess` as part of this deployment.

## Scope note

This is a static HTML staging copy. Any server-side form submission, database integration, or other backend-dependent behavior must be validated separately.
