# Changelog

## 1.4.0 – 2026-12-09
- New tool in Web apps: Cloudblogger Editor (vRO 9.1 script console on the real Rhino 1.9.1 engine), linked to cloudblogger-editor.vercel.app and its GitHub repo.
- Hero tile grid only widens the first tile when the tool count needs it, so 12 tools fill four even rows.

## 1.3.3 – 2026-12-09
- VCFA Ledger card: now covers All Apps orgs as well as VM Apps (description and tool-window art updated).

## 1.3.2 – 2026-12-02
- vcf-orchestrator-mcp and vcf-automation-mcp cards now show the real install and one-time setup commands from their READMEs (global install, then `setup --url --org --user --name --insecure`). The copy button copies both lines.
- vcf-ops-mpb-mcp card shows `npx -y vcf-ops-mpb-mcp` (its README has no setup command; it reads VCFOPS_* environment variables).

## 1.3.1 – 2026-12-02
- Reverted the header and footer links to the hub's own (header: Blog, GitHub, light/dark switch; footer: © Mayank Goyal · cloudblogger.co.in with Blog, GitHub, npm, Googlish theme). Removed the copied blog menu, search button, hamburger menu, social icons and blog copyright line.
- Kept the blog's styling from 1.3.0: header height, wordmark, menu font, buttons, footer type sizes, body text and headings.

## 1.3.0 – 2026-12-02
- Header and footer rebuilt to match cloudblogger.co.in one-to-one (measured from the live Googlish theme):
  - Header 72px, wordmark 24px/500 with muted "| Tools" ending, centred nav (Latest, Articles, Quick posts, Orchestrator facts, Tools) at 17px/500 with Tools highlighted, search and light/dark buttons on the right, hamburger menu under 960px.
  - Footer: "Cloud Blogger" title, Orchestrator facts / Code from the blog / RSS feed links, the blog's seven social icons and its copyright line.
- Body text 18px/1.75 and section headings 28–40px, as on the blog. Content width 1280px with 24px side padding.

## 1.2.0 – 2026-12-02
- New "Archived" section at the end with vRODoc and WDT4vRO (compact, muted cards; WDT4vRO points to vRO Peekage). Archived tools are left out of the hero tiles and the tool count.

## 1.1.1 – 2026-12-02
- Blog post links added to vRO Peekage and curl2vRO; vRO Code Editor Resizer now links to its release post instead of the blog home page.

## 1.1.0 – 2026-12-02
- vRO Resizer placeholder replaced with the real tool: vRO Code Editor Resizer (Chrome extension), linked to its Chrome Web Store page.
- Sections regrouped: VCFA LLD Studio moved to Web apps; new "Editor add-ons and learning" section (vRO PackLens, vRO Code Editor Resizer, VCF Orchestrator Guide).
- Hero tile grid rebalanced for 11 tools.
- Hero says "free" rather than "open source", since the Chrome extension has no public source repo.

## 1.0.1 – 2026-12-02
- Header now reads "CloudBlogger | Tools" as plain text, with no logo mark (also on phones).
- Browser tab title changed to "CloudBlogger | Tools".

## 1.0.0 – 2026-12-01
- First version: hero with tool mosaic, featured "vRO dev loop" story, rich tool cards (tool-window art, kind, status, install command with copy, Live / GitHub / npm links) in three sections.
- 11 tools: vcf-orchestrator-mcp, vcf-automation-mcp, vcf-ops-mpb-mcp, vRO Peekage, VCFA Ledger, curl2vRO, modernvroapi.in, vRO Resizer (placeholder), vRO PackLens, VCFA LLD Studio, VCF Orchestrator Guide.
- Googlish tokens, light/dark toggle (remembers choice), self-contained single file.
