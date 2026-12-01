# From Complexity to Clarity — four-panel reveal

This update changes only the existing four visual cards in `index.html`, their dedicated CSS/JS files, and their PNG artwork. The section heading, section intro, card grid and dimensions, other pages, projects, screenshots and prior functionality remain untouched. The visible in-card headings, subtitles and labels were already removed in the previous build; the new visuals do not reintroduce them. Meaning is preserved for assistive technology through descriptive button labels.

### Interaction
One panel remains visible by default. On hover/focus, four independent transparent PNG panels emerge in a staggered fade, scale and position sequence. Mouse movement adds small parallax offsets. Moving away resets the state. On touch devices, viewport-entry reveals the layers and tapping toggles the state. `prefers-reduced-motion` disables animations.

### GitHub deployment
Upload `index.html`, `expertise-visual-cards.css`, `expertise-visual-cards.js`, and `assets/expertise/*-panel-*.png` from the patch ZIP into the same paths in the `Portfolio` repository. Existing unused older `assets/expertise/*-accent.png` and base PNGs may be retained; they are not referenced by the updated card markup.

### Assets
The 16 panel PNGs are extracted from the four supplied reference illustrations, with rounded transparent corners. No external images, metrics, or project claims were added.
