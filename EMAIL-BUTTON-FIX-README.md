# Email Me button fix

The previous `mailto:` links depended on a local default mail application. The updated **Email Me** buttons open a pre-addressed Gmail compose window in a new browser tab, with the subject “Senior Product Designer Opportunity”. Visitors must be signed into Gmail to compose there. Footer email links and Design System request emails retain their original mailto links.

## GitHub deployment

For the smallest update, extract `Portfolio_EmailMe_GitHub_Patch.zip` and upload its nine HTML files to the root of your existing `Portfolio` repository, replacing the files with matching names. All images and other site files remain unchanged.

Once GitHub Pages deployment completes, hard-refresh your website and click Email Me. If you want to support non-Gmail visitors, retain the visible email address in your footer (already present).

No mail will be automatically sent: the button only opens a compose window.
