# Project Case Study: Cocola Motor Works

**Project website:** [https://cocolamotors.com](https://cocolamotors.com)

## Overview

A website project for Cocola Motor Works, represented in this repository by a static landing page built with HTML5 and custom CSS. This project folder contains the page source, locally hosted video banner, deployment example, and practical design, testing, release, and maintenance documentation.

## Project scope

- Present a branded landing page and introductory content.
- Use a full-width video banner as the main visual element.
- Apply a consistent color palette and typography.
- Keep the implementation lightweight and static.
- Prepare deployment guidance for Apache / cPanel-compatible hosting.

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

## Project files

- [Website source](index.html)
- [Video banner](assets/videos/motors-banner.mp4)
- [Apache configuration example](deployment/apache-rewrite-rules.example)
- [Deployment guide](documentation/deployment-guide.md)
- [Design and development notes](documentation/design-and-development.md)
- [Implementation and operations demo](documentation/implementation-and-operations-demo.md)
- [Responsive testing checklist](documentation/responsive-testing-checklist.md)
- [Website launch checklist](documentation/website-launch-checklist.md)
- [Website maintenance guide](documentation/website-maintenance.md)

## Delivery approach

1. Review the page scope and approved brand materials.
2. Build the HTML structure and visual styling.
3. Add the banner media using a relative asset path.
4. Prepare hosting and Apache notes.
5. Document browser checks, release validation, rollback, and handover.

## Local preview

No build step or package installation is required. From this project directory, run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in a browser. The page references the video through a project-relative path, so keep the `assets/` directory alongside `index.html`.

## Validation points

Check mobile, tablet, and desktop widths. Verify media loading, relative paths, HTTPS behavior, page metadata, keyboard focus, and browser console/network errors. Use the [responsive testing checklist](documentation/responsive-testing-checklist.md).

## Limitations

This repository demonstrates a static landing page and its delivery documentation. It does not demonstrate a CMS, backend, database, online store, user authentication, analytics, or an automated CI/CD pipeline. No performance or business-impact metrics are claimed here.

## Publication and reuse

The project name, brand elements, and video asset are included subject to the applicable permission and rights. Public visibility does not grant third parties permission to reuse brand assets or media. No open-source license is granted by this case study.
