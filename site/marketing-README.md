# site/marketing

The home, pricing, FAQ, about, support, contact, privacy and playground pages.
Edit these files here: this folder is the only copy. It began as an export from
another tool, so do not replace it with a new export; that would undo changes
made since.

- Most text on an HTML page appears twice, in `<noscript data-content>` and in
  the page itself. Change both, and the matching `.md` file.
- Each page's code is one long string in `assets/js/<page>.js`. The demo phone's
  code is in both `index.js` and `playground.js`, so change both.

`scripts/postprocess_site.py` copies this folder over `site/dist/` after Astro builds, so
these pages appear in `make build`, `make preview` and the deployed site, but
not in `make serve` (the dev server shows only `/docs/`).

Left out of the folder on purpose, because the repository already owns them:
`robots.txt`, `llms.txt`, `AGENTS.md`, the sitemaps, the favicons, and
`.well-known/agent-skills/index.json`. The build adds these pages to the
sitemaps and `llms.txt`, and the phone skill to the skills index.

The Contact and Pricing forms post to https://forms.vibium.com/contact, from the private repository
VibiumDev/vibium-forms. They send only from vibium.com and *.vibium.dev; a local
preview shows a note and sends nothing.
