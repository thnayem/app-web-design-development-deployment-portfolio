# GitHub Pages Deployment and Verification

The parent repository's intended Pages source is branch `main`, folder `/docs`. The signature preview is nested below the existing site root so it does not replace the portfolio landing page.

Preview: https://thnayem.github.io/app-web-design-development-deployment-portfolio/projects/email-signature/

## Configuration
1. Open repository **Settings → Pages**.
2. Choose **Deploy from a branch**, branch `main`, folder `/docs`.
3. Save and wait for the Pages deployment to complete.
4. Keep the existing `docs/index.html` portfolio landing page unchanged.

## Verification
- [ ] `projects/email-signature/signature.html` exists.
- [ ] `docs/projects/email-signature/index.html` exists.
- [ ] Source and preview copies are identical.
- [ ] Base64 JPEG decodes and no external image URL is required.
- [ ] Browser preview returns HTTP 200 and renders.
- [ ] All public contact links are correct.
- [ ] GitHub Actions validation succeeds.
- [ ] Existing repository Secret Scan remains enabled.
- [ ] A real Outlook send/receive test is completed separately.

GitHub Pages verifies static browser delivery only; it cannot prove Outlook's compose/send rendering.

## Rollback
Revert the commit that changed the email-signature project. Do not remove or overwrite the existing `docs/index.html` portfolio homepage.
