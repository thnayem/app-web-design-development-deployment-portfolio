# Website Deployment Case Study: Cocola Food Products

**Live website:** https://cocolafood.com  
**Isolated test path:** https://cocolafood.com/testnew/  
**Deployment target:** public_html/testnew/

## Project overview

Deployment of an existing Cocola Food Products website package to an isolated /testnew/ directory on the live hosting account. The production domain root was kept separate from the test deployment.

The original website design and supplied website files were not created by me. My contribution focused on deployment, Apache configuration, asset delivery, permissions, and live-server troubleshooting.

## Work performed

- Deployed the supplied website files under public_html/testnew/.
- Configured and troubleshot the staging directory's Apache .htaccess.
- Corrected media, image, font, script, and other static asset paths/links where required.
- Checked internal navigation and clean-URL behavior within the test path.
- Set appropriate directory and file permissions for shared hosting.
- Kept the test deployment separate from the production website root.
- Troubleshot access and asset-loading issues on the live hosting environment.

## Deployment boundary

Only the contents intended for this project should be placed in public_html/testnew/. Do not extract the package into public_html/ or replace the domain-root website or root .htaccess as part of this deployment.

## Validation considerations

After deployment, verify the test URL, direct index.html access, internal navigation, images, fonts, scripts, clean URLs, and file permissions. Staging configuration should remain isolated from production configuration.

## Scope clarification

This case study documents website deployment and hosting operations. It does not claim original website design, UI/UX design, frontend development, backend development, or ownership of the supplied website content and media.

## Deployment notes

See [DEPLOYMENT.md](DEPLOYMENT.md) for the cPanel upload layout, permissions, and troubleshooting checklist.

## Security and reuse

Do not commit hosting credentials, passwords, access tokens, private keys, customer data, production backups, or unpublished business information. Brand names, logos, website content, and media remain subject to their respective rights and permissions.
