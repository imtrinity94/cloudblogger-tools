# tools.cloudblogger.co.in

Tools hub for Mayank Goyal's free VCF Orchestrator / VCF Automation tools, styled with the
[Googlish](https://github.com/imtrinity94/googlish-wordpress-theme) design tokens (fonts, colours, cards, light/dark).

- `src/build.py` – tool list (edit `TOOLS` / `SECTIONS` here) and the build
- `src/template.html` – page layout and CSS
- `site/index.html` – built page: one self-contained file, fonts inlined, no external requests

## Build

    python3 src/build.py

## Deploy (Vercel or Cloudflare Pages)

1. Push this repo to GitHub and import it. Output directory: `site`. No build command needed (commit the built `site/index.html`).
2. In the project's Domains settings add `tools.cloudblogger.co.in`.
3. In WordPress.com → Domains → cloudblogger.co.in → DNS records, add a CNAME:
   - Vercel: `tools` → `cname.vercel-dns.com`
   - Cloudflare Pages: `tools` → `<project>.pages.dev`
4. Wait for the host to issue the SSL certificate.

Fonts: Google Sans Flex / Google Sans Code under the SIL Open Font License (`src/OFL.txt`).

## Releases

Every release bumps the version in `CHANGELOG.md` and ships as `cloudblogger-tools-<version>.zip`.
The GitHub social preview image is in `.github/social-preview.png` (1280×640).
