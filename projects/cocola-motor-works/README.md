# Website Deployment Case Study: Cocola Motor Works

**Live website:** https://cocolamotors.com  
**Isolated deployment path:** https://cocolamotors.com/cmw/

## Project overview

Deployment and hosting-side configuration of existing Cocola Motor Works website files in an isolated /cmw/ directory on the live hosting account.

The original website design and website files were not created by me. My contribution focused on getting the supplied files deployed and resolving hosting, routing, and asset-delivery issues.

## Work performed

- Deployed the supplied website files to the isolated public_html/cmw/ directory.
- Handled Apache .htaccess configuration and rewrite-rule troubleshooting.
- Corrected media, image, video, and other static asset paths/links where required.
- Configured URL routing and redirect behavior for the deployed path.
- Troubleshot cPanel hosting, file access, and asset-loading issues.
- Kept the existing domain-root website separate from the /cmw/ deployment.

## Deployment boundary

The deployment was maintained under /cmw/. The domain-root website and its root-level configuration were kept separate to reduce the risk of affecting the existing live site.

## Scope clarification

This case study represents website deployment and live-hosting operations only. It does not claim original website design, UI/UX design, frontend development, backend development, or ownership of the supplied website content and media.

## Operational considerations

Before changing rewrite rules or permissions, review the relevant hosting configuration and confirm the target directory. Validate the page, media assets, internal links, redirects, and mobile rendering after each deployment change.

## Security and reuse

Never commit hosting credentials, passwords, access tokens, private keys, control-panel exports, customer data, internal network details, or unpublished business information. Public visibility does not grant reuse rights to brand names, logos, product imagery, or video. No open-source license is granted by this case study.
