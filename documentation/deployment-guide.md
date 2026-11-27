# Deployment Guide

## Project contents
- `index.html`: Cocola Motor Works coming-soon page.
- `assets/videos/motors-banner.mp4`: video banner.
- `deployment/apache-rewrite-rules.example`: optional Apache example configuration.

## Deploy on Apache / cPanel
1. Upload the contents of this project folder to the website document root (for example, `public_html/`).
2. Confirm that `index.html` is directly inside the document root.
3. Confirm that the video exists at `assets/videos/motors-banner.mp4`.
4. Open the domain over HTTPS and check that the banner video plays.
5. If Apache does not automatically load `index.html`, review the example in `deployment/apache-rewrite-rules.example`. Do not overwrite an existing `.htaccess` without backing it up and reviewing its current rules.

## Notes
- The JPEG banner image has intentionally been excluded.
- The HTML references the video using a relative path, so the project can be deployed in a domain root or subdirectory.
- Video autoplay generally requires the video to be muted. The page already sets `muted` and `playsinline`.
- If the video does not load, check file permissions, the exact filename, MIME type (`video/mp4`), and browser developer tools.

---

**A note on this documentation:** The technical work and experience behind these notes are mine. Some wording and the way I have organized the material have had AI assistance, mainly to make the writing clearer and save time. The examples, decisions and work described are not AI-generated. I check what I publish and stand behind it.
