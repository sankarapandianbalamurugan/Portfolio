# Visual-only cards — From Complexity to Clarity

The four original expertise cards now contain visual illustrations instead of headings, paragraphs, or metadata labels. The main section title and introductory line are unchanged.

**Generated PNG assets:** Individual transparent RGBA PNGs, each 1360×640, exported from an original AI-generated graphic of product flows, research, design systems, and collaboration. A second transparent PNG per card contains an independently animated detail element. These are conceptual visual metaphors, not screenshots of real projects.

**Scope of code changes:** `index.html` only, plus new files `expertise-visual-cards.css` and `expertise-visual-cards.js`, and the eight PNG assets in `assets/expertise/`. All previous assets, pages, scripts and interactions are preserved.

**Accessibility:** Each textless artboard has a descriptive screen reader label. Animation can be triggered with mouse, click, keyboard, or tap; reduced motion is respected. Cards do not navigate to unimplemented pages.

**GitHub:** Upload the contents of the GitHub patch ZIP to the repository root, retaining the `assets/expertise/` subfolder. Do not upload the ZIP file itself.
