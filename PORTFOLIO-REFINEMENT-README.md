# Targeted Portfolio Refinements — November 30, 2026

## What changed
- Removed homepage portrait sparkles, decoration nodes, cursor and keyboard sparkle handler. The original image, crop, and hero layout are unchanged.
- Restored compact two-column expertise rows, while preserving all four original titles and descriptions. Each original whole PNG now reveals on hover with a restrained zoom, sitting behind white-backed text for legibility. Smaller touch devices retain the existing tap-to-view dialog. No image assets were changed.
- Replaced the static experience treatment with a scroll-drawn vertical progress line, active milestones, and small entry reveals on Home and About. All existing company names, roles, dates, logos, and copy are unchanged.
- Created an original SP box-style favicon in SVG, 16/32 PNG, 180 PNG, and ICO. All nine HTML pages include the new ICO fallback reference and existing favicon names resolve to updated assets.
- Redesigned only the homepage About preview introduction and About page hero: original photograph on the left, existing introduction to the right, and KPI highlights using source-backed facts: eight years of experience, five featured project stories, and three documented domains (HRMS, E-commerce, FinTech). The existing tools and CTAs remain intact.
- Added responsiveness and `prefers-reduced-motion` handling.

## GitHub Pages deployment
Upload the contents of the companion GitHub patch to the **root** of your existing repository, preserving `assets/` and filenames. Do not nest an extra ZIP folder. After GitHub Pages deploys, hard-refresh the site to clear cached CSS/favicon.

## Scope and limitations
The portfolio's project case studies, other images, case-study copy, and navigation were not modified. The Framer Marketplace Animated Timeline was used as an interaction reference, not copied; Vezign could not be retrieved from this environment. Local static file path, syntax, and archive tests completed. Browser-based visual testing could not run because navigation was blocked by the browser environment; desktop and mobile visual inspection is still recommended after deployment.
