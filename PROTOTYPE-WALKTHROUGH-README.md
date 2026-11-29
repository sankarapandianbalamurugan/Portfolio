# Project case study video-style walkthroughs

New visual component added to the existing case studies for:
- WorkZen HRMS: 5 WFH screenshots
- Aurelle: 4 operational dashboard screenshots
- SubTrack: 4 subscription app screenshots
- Magicwall: 5 customer/technician screenshots
- Design System: 4 original Figma reference sheets

The video-like experience uses **actual unmodified screenshots** with automatic transitions, a playback progress bar, Play/Pause, Previous/Next, and direct screen selection. It pauses when offscreen and respects `prefers-reduced-motion`. The presentation is a **screen walkthrough**, not a recorded Figma prototype or demonstration of live UI interactions. The real prototype would require an uploaded recording or working Figma prototype link.

No walkthrough was added to Fintech because the available case study does not contain a verified screen sequence.

Existing screenshot galleries, annotated comparison components, navigation, case study copy, responsive styling, and all original assets remain intact.

## Installation on GitHub Pages

Extract the small GitHub Patch ZIP and upload its contents (not the ZIP) to the **root** of the existing Portfolio repository, replacing the five matching HTML files and adding:
- `prototype-walkthrough.css`
- `prototype-walkthrough.js`

No assets need reuploading. The new player references existing original image files.

Verify the GitHub Actions deployment status and hard-refresh the site. Test auto-play, pause, slide selection and mobile layout. Full browser testing was blocked in this execution environment.
