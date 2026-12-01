# Portfolio performance optimization report

## Scope
Optimized the latest available source based on the approved About-hero-responsive portfolio. The nine HTML pages and their content, case studies, animations, JS modules, navbar, resume, and link sharing assets are preserved. The AI chatbot was previously removed at your request and has **not** been reintroduced.

## Measured static file-size comparison

| Measurement | Before | After | Change |
|---|---:|---:|---:|
| Full extracted site directory | 61.09 MiB | 31.86 MiB | **47.8% smaller** |
| All PNG/JPG/WebP image files | 57.80 MiB | 27.80 MiB | **51.9% smaller** |
| Homepage local CSS file references | 13 | 1 | 12 fewer requests when visited |
| Homepage hero image full-resolution file | 2.68 MiB | 0.27 MiB | WebP q94 plus smaller responsive choices |
| Total WebP transformations | — | 140 | Includes lossless encoding for screenshots/UI assets |
| Removed converted PNG/JPG duplicates | — | 140 | No current HTML/CSS/JS references to removed files |

The local CSS files remain in the package as maintainable original sources; browsers fetch a per-page concatenated CSS bundle. Bundling may slightly increase extracted CSS storage, but cuts blocking stylesheet requests.

## Implemented

- Lossless WebP for most UI screenshots, certifications, and interface graphics; quality-94 WebP for the photograph and visual mockups. Some small PNGs, logos, favicon assets, and originals whose conversion was not worthwhile are retained.
- Responsive width-based WebP variants of the homepage portrait and five project preview images, using `srcset` and `sizes`.
- Eager, high-priority hero photograph; lazy below-the-fold images with asynchronous decoding.
- Early decode for Expertise hover illustrations once the Expertise section is close to entering the viewport. Image hover behavior itself is unchanged.
- Added intrinsic image dimensions where needed, including the profile portrait, to reduce image-related layout shifts.
- One page-specific CSS bundle per HTML page, preserving exactly the original CSS cascade order. The pre-existing local JavaScript files remain deferred, preserving interactions and execution order.
- Preserved Space Grotesk font loading with `display=swap`, and original body font behavior. No external service or paid dependency introduced.
- Original social-preview JPG retained for Open Graph/Twitter absolute URLs.

## Page-weight interpretation and limits

**Files-on-disk sizes are actual measurements.** Initial browser transfer size is not the same as disk size, because responsive selection, HTTP compression, browser cache, network latency, CSS font requests, and lazy image loading affect it. Before, homepage referenced 13 local stylesheets, 6 JavaScript files and 21 images; after, homepage references 1 local stylesheet, 6 JavaScript files and 21 images. The full-resolution hero image alone fell from ~2.68 MiB to ~0.27 MiB; mobile browsers can choose an even smaller variant.

## Lighthouse / Core Web Vitals

| Metric | Before | After | Status |
|---|---|---|---|
| Desktop Lighthouse score | Not measured | Not measured | Browser navigation blocked in this environment |
| Mobile Lighthouse score | Not measured | Not measured | Browser navigation blocked |
| LCP | Not measured | Not measured | Requires browser loading or RUM |
| INP | Not measured | Not measured | Requires real interaction measurement |
| CLS | Not measured | Not measured | Requires browser layout measurement |
| Actual network request count | Not measured | Not measured | Static link counts measured instead |
| Initial page transfer bytes | Not measured | Not measured | Depends on device, compression, responsive asset choice |

Targets remain desktop 95–100, mobile 90+, LCP ≤2.5 seconds, INP ≤200 milliseconds, CLS ≤0.1. No scores are guaranteed.

## Remaining bottlenecks and constraints

- Some original large ultra-tall design system visuals are retained to preserve pixel-perfect readability.
- GitHub Pages controls HTTP caching; a repository cannot configure arbitrary cache-control headers in the same way as a dedicated server. Browser cache and CDN behavior should be validated on the live GitHub Pages URL.
- Remote Google Fonts can add a network connection; the existing `preconnect` links and `display=swap` remain.
- JavaScript modules were kept separate rather than reordered or aggressively minified, to avoid breaking the case study animations and interactions.
- Browser navigation tests were blocked (`ERR_BLOCKED_BY_ADMINISTRATOR`), preventing real Core Web Vitals and screenshot validation. After deploying, run Lighthouse or PageSpeed Insights against the published URL for before/after real-world numbers.

## Deployment

For safest deployment: upload the **complete optimized archive contents** to the GitHub Pages repository root and remove the superseded PNG/JPG assets listed in `PERFORMANCE-MEASUREMENTS.json` if they remain in GitHub. GitHub drag-and-drop upload will not automatically delete existing files. Keeping superseded originals increases repository size but will not cause page download of these files.

Alternatively, upload the **patch ZIP** contents (changed HTML, CSS bundles and optimized images), then separately delete the superseded assets. Do not delete any other files.

## Validation

- 9 page-level local HTML/CSS/JS/image paths checked.
- Responsive image `srcset` paths checked.
- All original JavaScript source files syntax-checked with Node.js.
- All generated ZIP archives checked for CRC integrity.
- Errors: 0.
