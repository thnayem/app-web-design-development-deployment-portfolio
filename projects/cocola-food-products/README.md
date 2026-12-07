# Cocola Food Products — Website Deployment & Hosting Configuration

**Production website:** https://cocolafood.com/  
**Separate test deployment:** https://cocolafood.com/testnew/

## Project overview

This case study documents deployment and hosting-side configuration for an existing/supplied website package under the isolated `/testnew/` path.

The production website root at `https://cocolafood.com/` was kept separate. My contribution to this case study does not include the original website design or development. I worked with the supplied website files and handled the hosting configuration and troubleshooting needed for the test deployment.

## Work performed

- Deployed the supplied website files to the `/testnew/` directory.
- Kept the test deployment separate from the production website root.
- Reviewed and adjusted Apache `.htaccess` rules for the subdirectory deployment.
- Corrected media and static asset paths where required.
- Checked file and directory permissions.
- Troubleshot access issues, including HTTP 403 responses.
- Verified that page content, images, and other assets loaded from the test path.

## Deployment details

| Area | Scope |
|---|---|
| Website implementation | Existing/supplied files |
| Original design and development | Not claimed |
| Deployment target | `/testnew/` |
| Hosting management | cPanel |
| Web server configuration | Apache `.htaccess` |
| Asset handling | Media and static asset path corrections |
| Access control | File and directory permission checks |

## Important production boundary

The `/testnew/` path is a separate test deployment. Changes to its files and configuration should not unintentionally overwrite or redirect the production website root. Confirm the target directory and backup relevant files before changing rewrite rules or permissions.

## Security

Do not publish cPanel credentials, registrar access, DNS account details, private keys, customer data, backups, or other confidential production information.
