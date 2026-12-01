# Remove AI chatbot — deployment instructions

This update removes the floating AI assistant from every portfolio page, including its launcher, UI, messages, JavaScript handlers and chat-specific CSS. The existing motion design for **From Complexity to Clarity**, profile-photo sparkles, Space Grotesk headings, timeline and all case studies is preserved.

## GitHub Pages (small patch)
Upload the nine HTML files, `portfolio-experience-ai.js` and `portfolio-experience-ai.css` from the patch ZIP to the root of your existing `Portfolio` repository, replacing the corresponding existing files.

Optional cleanup: delete the unused `portfolio-chat-config.js` file, the `backend/portfolio-assistant/` folder, and `AI-ASSISTANT-SETUP.md` from the GitHub repository if you previously uploaded them. These are **not needed** by the portfolio anymore. The AI worker is independent of GitHub Pages: if you previously deployed it to Cloudflare Workers, disable/delete that worker separately in your Cloudflare dashboard to stop its operation and potential API usage.

Existing project media, case-study text, navigation and the portfolio motion effects remain unchanged. Hard-refresh the site after GitHub Pages finishes deploying. The chatbot cannot be activated from the modified website because all references and code creating it have been removed.
