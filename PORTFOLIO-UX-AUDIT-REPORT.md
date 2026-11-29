# Sankarapandian portfolio — UX audit & change report

**Basis:** The uploaded portfolio ZIP and the most recent banner-fixed working version, including nine HTML pages, their associated CSS/JS, image assets, and the supplied WorkZen screenshot. Review date: 27 November 2026. The scores below are design-review assessments, not recruiter feedback or promises of hiring outcomes.

## Implemented now — mandatory changes

| Page / section | Existing issue | Implemented change | Reason | Priority |
|---|---|---|---|---|
| WorkZen / header | WorkZen replaced the site-wide Work / About / Experience / Contact navigation with Overview / Feedback / WFH / Screens / Outcomes | Reused the identical portfolio header component from `work.html`, retaining the logo, responsive toggle, Download Resume, and Work section active state (`aria-current="location"`) | Restores consistency and makes other portfolio pages reachable | P0 |
| Homepage / Selected work | All five published projects already appear, followed by a redundant “View All Projects” button | Removed only the button and its enclosing action wrapper | Removes duplicate exploration CTA and leftover whitespace | P1 |
| About / hero introduction | “approximately eight years of experience” reads unnecessarily hesitant | Replaced it with “eight years of experience” | Clearer professional statement without changing the factual claim | P1 |

**Preservation check:** All project case-study content, screenshots, sliders, hotspot annotations, navigation within the body, JS, CSS, certificates, resume, and project previews remain unchanged. Only `workzen.html`, `index.html`, and `about.html` were edited. The WorkZen Before/After section and its interaction script are untouched.

## Additional findings for review — NOT implemented

These are recommendations requiring your approval before any additional content or structural edits.

| Page / section | Existing content or issue | Recommended change | Why it matters | Priority |
|---|---|---|---|---|
| Homepage / hero | “Senior UI/UX and Product Designer with approximately eight years...” | Remove “approximately”, align role terminology with About, and keep the same experience figure | The homepage and About should not sound differently confident about the same experience | P1 |
| Homepage / About preview | “approximately 8 years” appears again | Use “eight years” consistently; remove duplication if this paragraph echoes the hero | Avoids repetitive professional introduction | P1 |
| Work page / heading | Text renders “Selected Work .” with a detached period | Settle on “Selected Work” with consistent punctuation | Prevents an editorial-looking typo in a prominent heading | P1 |
| Design System / heading | “Building a scalable design system .” has a detached period | Remove the separated punctuation | Improves heading polish | P1 |
| WorkZen / hero | Screenshot shows very large headline beneath the sticky header | Check top offset, title line breaks and first-screen balance at 1440, 768 and 390px after deployment | Recruiters need the title and introduction to read clearly without excessive scrolling | P1 (visual check required) |
| Aurelle, SubTrack and Fintech / header links | Some source headers use `index.html#about` rather than `about.html` | Consider moving these to the same shared page-level destinations as WorkZen | Existing anchors resolve, but destinations are inconsistent between projects | P1 |
| Fintech / case-study depth | Only overview-focused sections appear in its supplied HTML, compared with more developed project pages | Decide whether Fintech is a published, complete case study; show only supported project context and screens | An incomplete case study can weaken recruiter confidence | P1 |
| Case studies / outcomes | WorkZen, Aurelle, SubTrack and Magicwall include explanatory outcomes, with limited independently verified metrics in provided files | Clearly distinguish shipped outcomes, design rationale and expected benefits; add metrics only with project evidence | Prevents outcomes from being interpreted as tested impact | P1 |
| Case studies / role clarity | Role and contribution details vary in depth between pages | Standardize a brief role/scope block where real details exist, without inventing collaborators or responsibilities | Hiring managers need to distinguish personal contribution from team work | P1 |
| Contact / conversion | Current design includes an Email Me button and footer contact methods | Confirm Gmail compose behavior on non-Gmail devices and keep the email address available as fallback | External email configuration can vary by user | P1 (cross-browser check) |
| Interactive annotations | Some case studies contain dense annotation explanations | Check readability and visual hotspot accuracy against individual screenshots at mobile widths before further changes | Annotation accuracy matters more than the quantity of hotspots | P1 (screen-by-screen review required) |
| Mobile navigation | Shared menu has Escape and outside-click behavior | Test actual devices and screen-reader focus order; consider focus management only if testing identifies a problem | Existing functionality may be sufficient; avoid speculative rewrites | P2 |
| Media and motion | Several project galleries use images, transitions, and animated markers | Run an actual production Lighthouse audit and reduced-motion test before further optimizations | Avoid unnecessary optimization that risks image sharpness or changes working animations | P2 |
| SEO | Existing files contain titles, descriptions, canonical and social metadata | Validate deployed Open Graph image URLs with platform inspectors | Preview caches and deployed URL behavior cannot be verified from static files alone | P2 |

## UX copy recommendations — not yet applied

| Location | Current copy | Proposed copy | Reason |
|---|---|---|---|
| Homepage hero summary | “I’m a Senior UI/UX and Product Designer with approximately eight years of experience...” | “I’m a Senior UI/UX and Product Designer with eight years of experience...” | Aligns with approved About-page precision fix |
| Homepage About summary | “I’m a Senior UI/UX Designer with approximately 8 years of experience designing enterprise platforms, dashboards, and digital products.” | “I’m a Senior UI/UX Designer with eight years of experience designing enterprise platforms, dashboards, and digital products.” | Consistent number style and confident wording |
| Work page title | “Selected Work .” | “Selected Work” | Removes an unintended separated period |
| Design System hero | “Building a scalable design system .” | “Building a scalable design system.” | Corrects punctuation without changing the case-study story |
| WorkZen navigation | “Overview / Feedback / WFH / Screens / Outcomes” | “Work / About / Experience / Contact / Download Resume” | **Implemented** for global navigation; in-case-study body sections retained |
| Homepage CTA | “View All Projects” after all five featured projects | Remove | **Implemented**: unnecessary duplicate destination |

## Senior UX portfolio review — assessment, not measured user research

| Category | Score / 10 | Why |
|---|---:|---|
| Visual design | 8.4 | Minimal visual system, strong typography and authentic project imagery; a few headings and hero balance checks remain |
| UX writing | 7.4 | Design intentions are explained, but some duplicated introductions and inconsistent wording remain |
| Navigation and usability | 8.1 | Functional navigation, case-study links and responsive menu; WorkZen was inconsistent before this fix |
| Information hierarchy | 8.0 | Strong homepage project grouping; project-level storytelling hierarchy varies |
| Case study storytelling | 8.1 | WorkZen comparisons and Aurelle module explanations show design rationale; a few pages are much shorter |
| Product thinking | 8.2 | Evidence of employee workflows, operational complexity, subscriptions, and service journeys |
| Professional credibility | 7.8 | Actual product screenshots and certificates help; unverified outcome claims should be explicitly labeled |
| Design consistency | 8.0 | Shared visual language but differing historical content/navigation patterns across case studies |
| Responsive experience | 7.5 | Responsive rules exist; production device validation and accessible interactions need fuller checks |
| Senior UX Designer readiness | 8.0 | Broad project range and design decision explanations; strengthen contribution and verified impact |

Scores are qualitative judgments from the provided sources, not live recruiter feedback or guaranteed placement outcomes.

## Static QA and remaining tests

- Confirmed the Work page shows five published cards: WorkZen, Aurelle, SubTrack, Design System, Magicwall.
- Checked all internal file and fragment destinations in HTML against the packaged source: no unresolved local destinations found.
- Checked images for missing `alt` attributes and repeated HTML IDs: none detected in the audited pages.
- Confirmed only the three mandatory HTML pages are modified compared with the baseline.
- Existing case-study scripts and original screenshots are included byte-for-byte.
- **Not verified**: a real published GitHub Pages deployment, multi-device visual comparison, screen-reader interaction, third-party email-client behavior, and live social preview caches. Those require testing after publishing.

## Deployment

For a minimal update, upload `workzen.html`, `index.html`, and `about.html` to the repository root, keeping all existing CSS, JavaScript, screenshots, PDFs and assets as they are. Commit to the branch used by GitHub Pages, confirm the deployment, and hard-refresh the site. The complete ZIP retains your original folder structure.
