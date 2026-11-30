# Website Implementation & Operations

This document demonstrates a practical delivery workflow for a small static website. It describes the project scope and reusable operational practices; it is not a claim of a large-scale platform, a formal service-level agreement, or measured business outcomes.

## 1. Delivery scope

- Static HTML page and local media asset
- Custom CSS and responsive layout
- Page metadata and basic semantic structure
- Apache / cPanel deployment guidance
- HTTPS, redirect, and browser validation steps
- Release backup, rollback, and handover notes

## 2. Delivery flow

```mermaid
flowchart TD
  A[Confirm scope and approvals] --> B[Review content and assets]
  B --> C[Implement HTML and CSS]
  C --> D[Test layout and browser behavior]
  D --> E[Prepare release and backup]
  E --> F[Deploy approved files]
  F --> G[Validate HTTPS, page and media]
  G --> H{Checks passed?}
  H -- Yes --> I[Record release and handover]
  H -- No --> J[Fix issue or roll back]
  J --> G
```

## 3. Pre-deployment checks

- Confirm the correct domain and document root.
- Verify that all referenced assets exist and use correct relative paths.
- Check page title, description, favicon, and social preview metadata.
- Test common desktop and mobile viewport sizes.
- Check keyboard focus, text contrast, and meaningful image/media alternatives.
- Confirm media loading and browser fallback behavior.
- Remove local test files, debug output, and secrets.
- Keep a copy of the last known-good release.

## 4. Example HTTP checks

```bash
curl -I https://<domain>
curl -L -I https://<domain>
```

In a browser, verify:
- The expected page title and content load.
- HTTP-to-HTTPS behavior matches the intended configuration.
- The banner media loads without mixed-content errors.
- No broken asset requests appear in developer tools.
- The layout remains usable on a narrow screen.
- Navigation and external links behave as expected.

## 5. Example incident: banner media is missing

**Symptom:** The page renders, but the banner video is blank or unavailable.

1. Inspect the browser Network panel for the failed media request.
2. Compare the requested path with the repository and deployed directory structure.
3. Check filename capitalization; Linux hosting is case-sensitive.
4. Confirm the upload completed and the file is readable.
5. Check the server's media type and hosting limits.
6. Review autoplay restrictions and test with user-initiated playback if appropriate.
7. Re-test after correction and record the resolution.

A media file opening directly does not prove the HTML references it correctly. The document root and relative path must match.

## 6. Change and rollback control

| Stage | Expected action |
|---|---|
| Request | Record the requested change and approval |
| Preparation | Review impact and back up the current release |
| Implementation | Update only the approved files |
| Validation | Test page, media, links, HTTPS, and responsive behavior |
| Release | Record the release date and change summary |
| Rollback | Restore the known-good version if critical checks fail |
| Handover | Record ownership, limitations, and follow-up actions |

## 7. Operational ownership

Even a small website needs clear ownership:
- Who approves content and brand changes?
- Who controls hosting and DNS access?
- Who performs and verifies releases?
- Who maintains backups and renewal reminders?
- Who restores the previous version if a release fails?

Store access details in an approved password manager or internal system, never in this public repository.
