# Case studies restored — targeted hero refinement

**Source of restored copy:** `Sankarapandian_Portfolio_UX_Copy_Complete.zip`, the immediately preceding portfolio archive from before the forced six-section restructuring. Original project-specific sections, UX copy, images, and interaction markup are restored exactly in all six case-study pages.

**Only intentional exceptions:** (1) All six case-study HTML files include one new CSS link for smaller responsive hero typography; (2) the original WorkZen hero image remains the same but is wrapped in a fixed-height, focusable scrolling frame, preserving the previously approved internal scrolling.

**Approved other improvements retained:** `index.html`, `work.html`, `about.html`, `portfolio-refinements.css` and all other global portfolio files come from the latest post-restructure build, so homepage section-label removals, Expertise number removals, Work `01 / PROJECTS` removal, main navigation, and CTA changes remain. Previous/Next project navigation remains linked through existing JS/CSS. All assets and screenshots are untouched.

**Removed:** the now-unused `case-study-editorial.css` from the complete build. When uploading the patch to GitHub, you may safely delete this obsolete file after updating the HTML; the patch provides the new `project-hero-refinement.css` in its place.

**GitHub Patch:** Replace `workzen.html`, `zlaata.html`, `subtrack.html`, `magicwall.html`, `design-system.html`, `fintech.html`, and upload `project-hero-refinement.css` into repository root. Do not upload the ZIP itself.

**Verification:** HTML restored case contents matched the prior archive after excluding the approved WorkZen image-scroll wrapper and new stylesheet link. All original image assets and interaction JS files were carried over unmodified. Static link, file and JS syntax checks are possible; browser rendering must be verified after deployment.
