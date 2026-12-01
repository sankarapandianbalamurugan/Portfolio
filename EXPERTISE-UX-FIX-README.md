# Expertise hover usability fix

Updated **only** `expertise-visual-cards.css` and `expertise-visual-cards.js`.

### What changed
- The earlier preview sat on top of both text columns. Desktop now uses a reserved, center image column so the visual never covers the heading or description.
- Image remains hidden at rest, reveals only for the hovered/focused row, scales gently to 1.08x, and disappears when hover leaves.
- Row padding no longer shifts when hovered.
- Tablet and touch devices open the corresponding original PNG in a single accessible modal. Escape, a close button, backdrop tap, and focus return work.
- Original images, text, headings, project case studies, and other sections unchanged.

### GitHub Pages
Upload the two updated files to your repository root, replacing the old copies. No images or HTML must be uploaded again. If image previews don't update immediately, hard-refresh or wait for Pages deployment.
