# Project Case Study: Cocola Motor Works

## Overview

A static coming-soon landing page for Cocola Motor Works, built with HTML and custom CSS. The repository includes the page source, a locally hosted video banner, and practical deployment and operations documentation.

## Project scope

- Present a branded landing page and introductory content.
- Use a full-width video banner as the main visual element.
- Apply a consistent color palette and typography.
- Keep the implementation lightweight and static.
- Prepare deployment guidance for Apache / cPanel hosting.

## Implementation

| Area | Implementation |
|---|---|
| Markup | HTML5 |
| Styling | Custom CSS |
| Layout | Responsive CSS and fluid sizing |
| Media | Local MP4 video asset |
| Typography | Web fonts with system fallbacks |
| Hosting target | Apache-compatible static hosting |
| Runtime dependencies | No frontend framework or backend service |

## Delivery approach

1. Review the page scope and approved brand materials.
2. Build the HTML structure and visual styling.
3. Add the banner media using a relative asset path.
4. Prepare hosting and Apache notes.
5. Document browser checks, release validation, rollback, and handover.

## Repository evidence

- `index.html` contains the page implementation.
- `assets/videos/motors-banner.mp4` contains the local banner asset.
- `deployment/` contains an optional Apache example.
- `documentation/` contains deployment, testing, launch, and maintenance guidance.

## Validation points

The release should be checked at mobile, tablet, and desktop widths. Verify media loading, relative paths, HTTPS behavior, page metadata, keyboard focus, and browser console/network errors. See the [responsive testing checklist](../../documentation/responsive-testing-checklist.md).

## Limitations

This repository demonstrates a static landing page and its delivery documentation. It does not demonstrate a CMS, backend, database, online store, user authentication, analytics, or an automated CI/CD pipeline. No performance or business-impact metrics are claimed here.

## Publication and reuse

The project name, brand elements, and video asset are included subject to the applicable permission and rights. Public visibility does not grant third parties permission to reuse brand assets or media. No open-source license is granted by this case study.
