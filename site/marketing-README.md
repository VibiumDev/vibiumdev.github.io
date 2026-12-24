# site/marketing

The home, pricing, FAQ, about, support, contact, privacy and playground pages.
This is a finished static export, not source: to update it, replace the whole
folder with a new export.

`scripts/postprocess_site.py` copies it over `site/dist/` after Astro builds, so
these pages appear in `make build`, `make preview` and the deployed site, but
not in `make serve` (the dev server shows only `/docs/`).

Left out of the folder on purpose, because the repository already owns them:
`robots.txt`, `llms.txt`, `AGENTS.md`, the sitemaps, the favicons, and
`.well-known/agent-skills/index.json`. The build adds these pages to the
sitemaps and `llms.txt`, and the phone skill to the skills index.

The Contact and Pricing forms post to https://forms.vibium.com/contact, from the private repository
VibiumDev/vibium-forms. They send only from vibium.com and *.vibium.dev; a local
preview shows a note and sends nothing.
