# Expertise card image reveal update

Only the **From Complexity to Clarity** section on `index.html` is updated. Its existing heading, row headings, descriptions, category labels, grid and dimensions are preserved.

Four user-supplied PNG assets are copied unmodified into `assets/expertise/` and mapped to their corresponding rows.

Desktop: images are initially hidden; hovering a row reveals only that image with a subtle zoom; leaving hides it. The existing text remains in its original position and is drawn above the preview.

Mobile/touch: tap a row to reveal an image in a viewport overlay; tap again or outside, or press Escape to close. Opening another row automatically closes the first. No individual image elements are animated. Reduced motion is supported.

Upload the patch contents to the **root** of your GitHub Pages Portfolio repository, preserving folder paths. Do not place all files in a newly created folder. After deployment, hard-refresh the site.
