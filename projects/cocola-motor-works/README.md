# Project Case Study: Cocola Motor Works

**Project website:** https://cocolamotors.com  
**Isolated test path:** https://cocolamotors.com/cmw/

## Overview

A static website project exploring brand presentation, responsive frontend implementation, media handling, and Apache/cPanel deployment. The project keeps the original Coming Soon implementation intact while maintaining a newer, richer production-oriented homepage draft separately.

## Version A — Existing Coming Soon page

The existing implementation remains in this project folder root:
- [Coming Soon source](index.html)
- [Existing video banner](assets/videos/motors-banner.mp4)
- [Apache example](deployment/apache-rewrite-rules.example)

Do not overwrite this version when working on the newer draft.

## Version B — Production-oriented homepage draft

- [Production draft README](production-draft/README.md)
- [Production draft HTML](production-draft/index.html)

The newer source includes sticky navigation, responsive mobile menu, brand video, hero presentation, four Keren scooter models (Lemon, SRT5, Stardust, SRT7), three commercial/compact EV cards (Lujia GTS, Jinpeng Lingbox, Sunlong U8), and showroom contact CTA.

The source expects a `media/` directory. See [asset manifest](documentation/asset-manifest.md). The HTML source was captured, but the binary production media folder was not available in the repository snapshot used for this update. Do not assume those assets are committed.

## Documentation

- [Project history and version separation](documentation/project-history.md)
- [Design and development](documentation/design-and-development.md)
- [Hosting setup and troubleshooting](documentation/hosting-incident-and-resolution.md)
- [Asset manifest](documentation/asset-manifest.md)
- [Deployment guide](documentation/deployment-guide.md)
- [Implementation and operations demo](documentation/implementation-and-operations-demo.md)
- [Responsive testing checklist](documentation/responsive-testing-checklist.md)
- [Website launch checklist](documentation/website-launch-checklist.md)
- [Website maintenance](documentation/website-maintenance.md)

## Technology

HTML5, CSS3, responsive CSS, vanilla JavaScript for mobile navigation, locally hosted MP4 media, Apache-compatible static hosting and cPanel File Manager.

## Hosting and change control

The newer page was tested in an isolated `public_html/cmw/` directory at `/cmw/`. The existing website root and root `.htaccess` were intentionally kept separate. Review the [hosting troubleshooting record](documentation/hosting-incident-and-resolution.md) before changing rewrite rules or permissions.

## Scope and release status

The current production-oriented source is a static single-page draft, not a completed multi-page CMS or backend. The earlier nine-page exploration is recorded as project history only and is not represented as a validated deliverable. Verify media, product specifications, showroom details, rights, accessibility, performance, HTTPS, responsive behavior and links before production release.

## Local preview

Run `python -m http.server 8000` from this folder for the legacy page, or from `production-draft/` for the newer draft. The newer page's media references resolve only when the required `media/` directory is present beside its HTML file.

## Security and reuse

Never commit hosting credentials, passwords, access tokens, private keys, control-panel exports, customer data, internal network details or unpublished business information. Public visibility does not grant reuse rights to brand names, logos, product imagery or video. No open-source license is granted by this case study.
