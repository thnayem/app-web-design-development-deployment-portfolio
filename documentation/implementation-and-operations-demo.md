# Website Implementation & Operations Demo

This document describes a practical delivery and handover workflow for this static coming-soon website. It is a project implementation reference, not a claim about a larger production platform or measured business outcome.

## 1. Delivery scope

- Static HTML page and local assets
- Video banner and responsive layout
- Domain and hosting configuration
- HTTPS and redirect validation
- Basic availability and browser checks
- Deployment notes and handover

## 2. Deployment flow

```mermaid
flowchart TD
  A[Review source and assets] --> B[Run locally]
  B --> C[Check desktop and mobile layout]
  C --> D[Prepare hosting document root]
  D --> E[Upload approved release]
  E --> F[Configure domain and HTTPS]
  F --> G[Verify page, media, links and redirects]
  G --> H[Record release and handover]
```

## 3. Pre-deployment checklist

- Confirm the correct domain and document root.
- Verify that all referenced assets exist and use correct relative paths.
- Check file and directory permissions.
- Confirm the video format and browser fallback behavior.
- Review title, description, favicon, and social preview metadata.
- Test at common mobile and desktop viewport sizes.
- Remove test files, local credentials, and debug content.
- Keep a copy of the last known-good release for rollback.

## 4. Example verification

From a workstation:
```bash
curl -I https://<domain>
curl -L -I https://<domain>
```

Check in a browser:
- HTTP redirects to HTTPS as intended.
- The expected page title and content load.
- Banner media loads without mixed-content errors.
- No broken asset requests appear in developer tools.
- The layout remains readable on a narrow screen.

## 5. Incident example — banner media does not load

**Example symptom:** The page loads, but the banner image or video is missing.

1. Inspect the browser Network panel for the failed asset request.
2. Confirm the requested URL matches the deployed directory structure.
3. Check filename case; Linux hosting is case-sensitive.
4. Confirm file permissions and MIME type.
5. Check whether the asset is referenced with a valid relative path.
6. Verify HTTPS and mixed-content behavior.
7. Retest after deployment and record the resolved path.

Do not assume that a file opening directly in a browser proves the website references it correctly. The HTML path and deployed document root must match.

## 6. Change, rollback, and handover

| Stage | Action |
|---|---|
| Before release | Save current release and list intended changes |
| Implementation | Upload the approved files to the correct document root |
| Validation | Check page, media, HTTPS, redirects, and mobile layout |
| Rollback | Restore the last known-good release if critical checks fail |
| Handover | Record domain, hosting path, release date, owner, and known limitations |

## 7. Operational ownership

For a small website, ownership should still be clear:
- Who approves content changes?
- Who can access hosting and DNS?
- Who verifies a release?
- Who restores the previous version if needed?
- Where are support details and renewal dates recorded?

Keep credentials in an approved password manager, not in this repository. Never commit hosting passwords, API keys, private keys, or customer information.

---

**A note on this documentation:** The technical work and experience behind these notes are mine. Some wording and the way I have organized the material have had AI assistance, mainly to make the writing clearer and save time. The examples, decisions and work described are not AI-generated. I check what I publish and stand behind it.
