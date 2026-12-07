# Project History and Version Separation

## Objective

Develop a public-facing web presence for Cocola Motor Works while keeping the existing Coming Soon implementation intact during development of a separate, richer website.

## Version A — Existing Coming Soon page

The existing Coming Soon page remains the legacy/default implementation in the project root:

- `index.html`
- Existing banner media under `assets/videos/`
- Existing Apache example and project documentation

This version is intentionally retained. It must not be overwritten by the newer draft or removed as part of future deployment work.

## Version B — Production-oriented draft

The newer draft is kept in `production-draft/` so it can be reviewed independently from the existing Coming Soon page.

The current captured homepage source includes:
- Sticky navigation and mobile menu
- Brand video banner
- Hero / flagship product presentation
- Four Keren electric scooter model cards
- Three commercial / compact EV cards
- Showroom contact CTA and footer
- Responsive CSS and a small vanilla JavaScript mobile-navigation interaction

The current source is a single-page static draft. It is not the earlier nine-page exploration and should not be described as a fully implemented nine-page site.

## Earlier multi-page exploration

During early design exploration, a larger draft was described as containing nine HTML pages, model specifications, comparison and gallery features, day/night presentation, and JavaScript. The reported package was approximately 113.44 MB, including 12 MP4 files totaling about 107.76 MB. Two homepage files, `index.html` and `index-2.html`, were reported as nearly identical.

That exploration is recorded here for project history only. It is not treated as the final validated production source in this repository. Before reuse, review page completeness, remove duplicate files, optimize video, verify all links and assets, and test all page states.

## Hosting isolation decision

The website work was moved into a separate `public_html/cmw/` directory for testing. The existing website root and its root `.htaccess` were to remain untouched. This separation is important because the root configuration already contained unrelated redirect rules.

## Change-control rule

- Keep the legacy page and its assets intact.
- Develop and validate the new version separately.
- Back up the target directory before a release.
- Change only the intended `/cmw/` directory during testing.
- Promote a reviewed build deliberately; do not replace the root homepage by accident.
