# About Page Responsive Hero Fix

Only `about.html` and the new `about-hero-responsive-fix.css` are modified/added.

## Improvements
- Desktop over 1100px remains unchanged.
- Medium tablets (901–1100px) use balanced two-column sizing and smaller heading text.
- Narrow tablets and phones (900px or less) show heading, introduction and CTAs before a correctly sized portrait, avoiding an image-only first screen.
- Portrait is cropped proportionally using `object-fit: cover` and a face-focused position; the source image is not modified.
- Reduced top spacing, responsive buttons, and no horizontal overflow from the hero.
- Existing KPI band, navigation, case studies, and other sections are untouched.

## GitHub Pages
Upload `about.html` and `about-hero-responsive-fix.css` together to the repository root. Do not put the stylesheet in `assets/`. Hard-refresh after deployment.

## QA
Check viewport widths 360, 390, 768, 820, 1024 and 1440 px. Confirm no overflow and that the photograph still shows the face.
