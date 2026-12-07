# Cocola Food Products

**Project website:** [https://cocolafood.com](https://cocolafood.com)  
**Isolated test path:** [https://cocolafood.com/testnew/](https://cocolafood.com/testnew/)  
**Deployment target:** `public_html/testnew/`

## Project overview

A separate static website staging copy prepared from the supplied `cfpl.rar` website archive. The staging path is isolated under `/testnew/`; the production domain root is intended to remain unchanged.

The prepared deployment snapshot contains 908 files, including 406 HTML pages and 500+ image/font/script assets. The package includes an isolated `.htaccess`, a staging sitemap, and deployment notes.

## Technical scope

- Static HTML pages for the home, company, product catalogue, product detail, career, and contact sections
- Local image, font, and JavaScript assets
- Relative internal navigation and asset references
- Apache clean-URL handling scoped to `/testnew/`
- Standard shared-hosting permissions: directories `0755`, files/assets `0644`
- Staging pages marked `noindex, nofollow` to avoid duplicate indexing while testing

## Deployment boundary

Only the contents of this project should be uploaded into `public_html/testnew/`. Do not extract it into `public_html/` and do not replace the domain-root `.htaccess` or production homepage.

## Validation status

The local deployment package was checked for ZIP integrity and local asset-reference consistency. This does **not** confirm that the live cPanel deployment is working. The live staging URL and its `index.html` endpoint still require server-side verification, including document-root mapping, Apache rewrite behavior, and permissions.

## Important limitation

This repository entry documents the project and its deployment configuration. The complete 908-file, approximately 90 MB extracted website source tree is not included in this Git commit; the prepared deployment ZIP is maintained separately. Do not treat this documentation commit as a complete source-code backup.

## Deployment notes

See [DEPLOYMENT.md](DEPLOYMENT.md) for the cPanel upload layout, permissions, and troubleshooting checklist.
