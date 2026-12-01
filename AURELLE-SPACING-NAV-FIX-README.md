# Aurelle screenshot sizing and WorkZen navigation logo correction

## Upload to GitHub Pages
Upload these three files to your repository **root**, alongside index.html:

- `zlaata.html` (existing Aurelle page; replace it)
- `aurelle-screen-spacing-fix.css` (new file)
- `project-navigation.js` (existing shared script; replace it)

Do not upload these files to `assets/`, `previews/`, or `project-logos/`.

Commit changes on the publishing branch, then refresh the live `zlaata.html` URL using Ctrl+Shift+R / Cmd+Shift+R. The updated script URL includes a cache-busting query.

## What changed
- Screenshot frames in **Order Management, Dead Stock & Distributor, Affiliate, Influencer** now use natural screenshot height instead of fixed 320–520px panels. This prevents artificial blank space and preserves screenshot dimensions and annotations.
- Tightened screenshot-only stage padding and hero preview padding on Aurelle.
- Removed excess fixed height from Aurelle's animated walkthrough without changing its original frames or controls.
- WorkZen navigation logo is omitted both in the static Aurelle HTML and in the JavaScript-generated navigation. The project name, arrow, link and hover treatment remain.
- WorkZen hero logo, other projects, images, animations and content are unchanged.

## Limitations
Some white margins are embedded in the original screenshot image itself and cannot be removed without cropping or changing screenshot pixels. Those margins remain intact as requested. Visual browser testing on this machine was blocked by its browser/network policy; test the deployed page at desktop, tablet and phone widths, and click through all slider screens.
