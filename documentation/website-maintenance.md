# Website Maintenance and Operations

## Routine review

A static website still needs maintenance. Set a review interval that matches the business requirements and hosting arrangement.

- Confirm that the website and key pages remain reachable.
- Review domain and certificate renewal dates.
- Check links, media, and page rendering.
- Review hosting storage and bandwidth usage.
- Update content only after the appropriate approval.
- Remove obsolete files after confirming they are no longer referenced.
- Review third-party font or embedded service dependencies.

## Backup and recovery

- Keep a dated copy of the website files before each significant release.
- Store backups in an access-controlled location separate from the hosting account.
- Protect backups because they may contain unpublished content or configuration.
- Periodically verify that a backup can be restored.
- Document the rollback steps and responsible owner.

## Security basics

- Keep hosting control-panel access limited to authorized users.
- Use unique passwords and multi-factor authentication where supported.
- Store credentials in an approved password manager.
- Keep software and hosting components updated where applicable.
- Avoid exposing directory listings, backup archives, source maps, or temporary files.
- Never store secrets in Git, website source, or public issue threads.

## Change management

For each meaningful update, record:
1. Request and approval
2. Files or sections affected
3. Risk and expected impact
4. Backup reference
5. Test results
6. Release date and responsible person
7. Rollback outcome, if required

## Incident response

For an outage or broken page:
- Confirm the symptom and affected hostname.
- Check DNS, HTTPS, hosting availability, and recent changes.
- Review browser and server-side error information available to the authorized operator.
- Restore the last known-good version if a critical change caused the issue.
- Record the cause and preventive action.

Do not publish internal incident records, account details, private addresses, or customer information in this portfolio.
