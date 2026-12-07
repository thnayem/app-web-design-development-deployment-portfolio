# Production-oriented website draft

This folder preserves the newer CMW homepage draft separately from the earlier Coming Soon implementation.

## Source

- [Homepage source](index.html)
- Public test location used during development: https://cocolamotors.com/cmw/

The page is a static HTML document with inline CSS and a small vanilla JavaScript navigation toggle. It uses relative media paths under `media/`; the matching media directory must be present beside this file when previewing or deploying this source.

## Included page sections

- Sticky brand header with desktop navigation, telephone CTA and collapsible mobile navigation
- Full-width brand video
- Hero section and featured Keren SRT7 panel
- Keren Lemon, SRT5, Stardust and SRT7 model cards
- Lujia GTS three-wheeler, Jinpeng Lingbox compact EV and Sunlong U8 commercial EV cards
- Coming-soon / showroom CTA and contact footer

## Design system

- Deep navy foundation with orange and electric-blue accents
- Instrument Sans for body copy and Barlow Condensed for display headings
- Responsive grids for model and commercial vehicle cards
- Reduced-motion handling for smooth scrolling
- Semantic section landmarks, descriptive image alternatives and lazy-loaded model images

## Media paths expected by the page

See [asset manifest](../documentation/asset-manifest.md). Do not assume assets are present merely because the HTML references them.

## Preview

From this directory:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. The media will only render when the required `media/` folder is supplied alongside the page.

## Status and limitations

This is a production-oriented static draft, not evidence of a completed multi-page CMS or backend application. Confirm product specifications, showroom contact details, media rights, image availability, accessibility, performance, metadata, and hosting behavior before treating it as a final production release. The source currently describes itself as an upcoming digital showroom.

The larger nine-page exploration discussed during early drafting is not represented as nine completed, validated pages in this folder. A separate early draft was reported at approximately 113.44 MB, including 12 MP4 files totaling about 107.76 MB; those large media files should be audited and optimized before any release.

No hosting credentials, private server details, or internal business records belong in this repository.
