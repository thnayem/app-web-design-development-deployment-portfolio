# Responsive and Browser Testing Checklist

Use this checklist before publishing a website update. Record actual results in the project's release notes rather than marking items complete without testing.

## Viewport coverage

- [ ] Small mobile: 320–360 px wide
- [ ] Typical mobile: 375–430 px wide
- [ ] Tablet portrait: 768 px wide
- [ ] Tablet landscape: 1024 px wide
- [ ] Laptop: 1366 px wide
- [ ] Desktop: 1440 px and above

## Layout checks

- [ ] No unintended horizontal scrolling.
- [ ] Text remains readable and does not overlap.
- [ ] Headings wrap naturally.
- [ ] Spacing remains consistent between sections.
- [ ] Video and other media remain within the viewport.
- [ ] Footer content is visible and correctly aligned.
- [ ] Interactive elements have usable touch targets.

## Browser checks

- [ ] Current Chrome or Chromium-based browser
- [ ] Current Firefox
- [ ] Current Safari where available
- [ ] Mobile browser on Android or iOS where available
- [ ] No unexpected console errors.
- [ ] No missing CSS, font, image, or video requests.

## Accessibility basics

- [ ] Page has a descriptive title.
- [ ] Document language is correct.
- [ ] Heading order is logical.
- [ ] Text contrast is sufficient.
- [ ] Keyboard focus is visible.
- [ ] Links have meaningful labels.
- [ ] Video has an appropriate fallback and does not prevent access to page content.
- [ ] Motion behavior is considered for users who prefer reduced motion.

## Evidence

For each release, capture:
- Date and version or commit reference
- Browser and device/viewport used
- Pass/fail result and issue details
- Screenshots for significant layout defects or fixes
- Tester or reviewer responsible for validation
