# Project Case Study: Cocola Motor Works

**Project website:** [https://cocolamotors.com](https://cocolamotors.com)  
**Isolated test path:** [https://cocolamotors.com/cmw/](https://cocolamotors.com/cmw/)

## Overview

A static website project exploring brand presentation, responsive frontend implementation, media handling, and Apache/cPanel deployment. The project deliberately keeps the original Coming Soon page separate from a newer, richer production-oriented homepage draft.

## Two separately maintained versions

### A. Existing Coming Soon page

The existing implementation remains in the project root:

- [Coming Soon source](index.html)
- [Existing video banner](assets/videos/motors-banner.mp4)
- [Apache example](deployment/apache-rewrite-rules.example)

This version is retained as the legacy/Coming Soon implementation. Do not overwrite it when working on the newer draft.

### B. Production-oriented homepage draft

The newer homepage source is maintained separately:

- [Production draft README](production-draft/README.md)
- [Production draft HTML](production-draft/index.html)

It includes sticky navigation, a responsive mobile menu, brand video banner, hero presentation, Keren scooter lineup (Lemon, SRT5, Stardust, SRT7), commercial/compact EV cards (Lujia GTS, Jinpeng Lingbox, Sunlong U8), and showroom contact CTA.

The source expects a `media/` directory containing brand, corporate and model assets. See [asset manifest](documentation/asset-manifest.md). The text source was captured, but the binary production media folder was not available in the repository snapshot used to prepare this update. Do not assume those media files are committed.

## Project documentation

- [Project history and version separation](documentation/project-history.md)
- [Design and development notes](documentation/design-and-development.md)
- [Hosting setup and troubleshooting record](documentation/hosting-incident-and-resolution.md)
- [Asset manifest](documentation/asset-manifest.md)
- [Deployment guide](documentation/deployment-guide.md)
- [Implementation and operations demo](documentation/implementation-and-operations-demo.md)
- [Responsive testing checklist](documentation/responsive-testing-checklist.md)
- [Website launch checklist](documentation/website-launch-checklist.md)
- [Website maintenance guide](documentation/website-maintenance.md)

## Technology

HTML5, CSS3, responsive CSS, vanilla JavaScript for the mobile navigation toggle, locally hosted MP4 media, Apache-compatible static hosting and cPanel File Manager.

## Hosting and change-control notes

The newer page was tested in an isolated `public_html/cmw/` directory at `/cmw/`. The existing website root and its root `.htaccess` were intentionally kept separate. Review [hosting incident and resolution](documentation/hosting-incident-and-resolution.md) before changing rewrite rules or permissions.

## Validation and release status

The production-oriented source is a static single-page draft, not evidence of a completed multi-page CMS or backend. Verify the media assets, product specifications, showroom details, rights, responsive behavior, accessibility, performance, HTTPS, and all links before a production release. The earlier nine-page exploration is recorded as project history only and is not represented as a validated deliverable.

## Local preview

For the existing root page:

```bash
python -m http.server 8000
```

For the newer draft, run the same command from `production-draft/`. Its media references resolve only when the required `media/` directory is present beside the HTML file.

## Security and publication

Never commit hosting credentials, passwords, access tokens, private keys, control-panel exports, customer data, internal network details, or unpublished business information. Public visibility does not grant reuse rights to brand names, logos, product imagery, or video. No open-source license is granted by this case study.
