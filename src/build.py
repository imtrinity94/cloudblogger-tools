#!/usr/bin/env python3
"""Builds tools.cloudblogger.co.in as one self-contained index.html.

Edit TOOLS / SECTIONS below, then run:  python3 src/build.py
Output: site/index.html (fonts inlined, no external requests).
"""
import base64, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")

GH = "https://github.com/imtrinity94/"

# Each tool: id, section, name, kind, color, icon, status, desc, window (title, lines), links, cmd (optional)
# links: list of (label, url, style) where style is "primary" | "gh" | "npm" | "post" | "plain"
TOOLS = [
    # ---------- MCP servers ----------
    dict(id="vcf-orchestrator-mcp", section="mcp", name="vcf-orchestrator-mcp", kind="MCP server", color="blue", icon="t-flow",
         status=("npm", "npm"),
         desc="Let Claude and other AI agents build, test, run and export workflows and actions in VCF Operations Orchestrator 9.x, embedded or standalone. Full REST API access plus purpose-built workflow, action and script tools.",
         win=("claude · vcf-orchestrator", ['<span class="m">›</span> vro_find_workflows <span class="s">"Add NIC"</span>', '<span class="m">›</span> vro_run_script <span class="a">ES5</span>', '<span class="m">›</span> vro_export_package <span class="k">com.lab</span>']),
         cmd=["npm install -g vcf-orchestrator-mcp", 'vcf-orchestrator-mcp setup --url "https://<vcfa-host>" --org "<org-name>" --user "<local-admin>" --name "vRO-MCP" --insecure'],
         links=[("Read the post", "https://cloudblogger.co.in/2026/10/14/vcf-orchestrator-mcp-claude-for-vcf-operations-orchestrator/", "primary"),
                ("GitHub", GH + "vcf-orchestrator-mcp", "gh"), ("npm", "https://www.npmjs.com/package/vcf-orchestrator-mcp", "npm")]),
    dict(id="vcf-automation-mcp", section="mcp", name="vcf-automation-mcp", kind="MCP server", color="violet", icon="t-cloud",
         status=("npm", "npm"),
         desc="One MCP tool per REST operation for VCF Automation 9, VM Apps and All Apps orgs: catalog, deployments, templates, projects, ABX, Event Broker, IaaS, custom forms and approvals. Optional read-only switch.",
         win=("claude · vcf-automation", ['<span class="m">›</span> catalog_get_catalog_items', '<span class="m">›</span> blueprint_validate_blueprint', '<span class="m">›</span> eventbroker_list_subscriptions']),
         cmd=["npm install -g vcf-automation-mcp", 'vcf-automation-mcp setup --url "https://<vcfa-host>" --org "<org-name>" --user "<admin>" --name "VCFA-MCP" --insecure'],
         links=[("GitHub", GH + "vcf-automation-mcp", "primary-gh"), ("npm", "https://www.npmjs.com/package/vcf-automation-mcp", "npm")]),
    dict(id="vcf-ops-mpb-mcp", section="mcp", name="vcf-ops-mpb-mcp", kind="MCP server", color="teal", icon="t-ops",
         status=("npm", "npm"),
         desc="Drive the VCF Operations Management Pack Builder from any AI agent: design, test, verify, install and export management packs without clicking through the UI.",
         win=("claude · mpb", ['<span class="m">›</span> mpb_create_design', '<span class="m">›</span> mpb_test_source <span class="s">✓ 200</span>', '<span class="m">›</span> mpb_install']),
         cmd="npx -y vcf-ops-mpb-mcp",
         links=[("GitHub", GH + "vcf-ops-mpb-mcp", "primary-gh"), ("npm", "https://www.npmjs.com/package/vcf-ops-mpb-mcp", "npm")]),

    # ---------- Web apps ----------
    dict(id="vro-peekage", section="apps", name="vRO Peekage", kind="Web app", color="orange", icon="t-peek",
         status=("Live", "live"),
         desc="Peek into your vRO packages, no Orchestrator needed. Drop a .package file and browse its workflows, actions, configuration and resource elements, with a workflow schema view. Works with 7.x, 8.x and 9.x.",
         win=("com.lab.network.package", ['<span class="k">▾</span> Workflows <span class="m">(12)</span>', '<span class="k">▾</span> Actions <span class="m">(38)</span>', '<span class="k">▸</span> Configuration elements']),
         links=[("Open Peekage", "https://vro-peekage.vercel.app/", "primary"), ("GitHub", GH + "vro-package-viewer", "gh"), ("Post", "https://cloudblogger.co.in/2026/10/10/vro-peekage-browse-vro-packages-in-your-browser/", "post")]),
    dict(id="vcfa-ledger", section="apps", name="VCFA Ledger", kind="Web app + collector", color="pink", icon="t-ledger",
         status=("Live", "live"),
         desc="Capture everything customised in a VCF Automation 9.x org, VM Apps or All Apps, and view it read-only in screens that mirror the VCFA UI. VM Apps: templates, catalog, policies, subscriptions, ABX and infrastructure config. All Apps: regions, zones, namespaces, VPCs, projects and access.",
         win=("VCFA Ledger · Packages", ['<span class="k">▾</span> VM Apps - vmapps-org', '<span class="k">▾</span> All Apps - allapps-org-01', '  <span class="a">Namespaces</span>  <span class="m">· VPCs · Regions</span>']),
         links=[("Open Ledger", "https://vcfa-ledger.vercel.app/", "primary"), ("GitHub", GH + "vcfa-ledger", "gh")]),
    dict(id="curl2vro", section="apps", name="curl2vRO", kind="Web app + npm library", color="green", icon="t-term",
         status=("Live", "live"),
         desc="Paste a curl command, get Orchestrator JavaScript back: a ready-to-run REST call for vRO. Also available as an npm package that other projects build on.",
         win=("curl → vRO", ['<span class="m">$</span> curl -X POST https://nsx/api…', '<span class="k">var</span> req = host.createRequest(…);', '<span class="k">var</span> res = req.execute();']),
         cmd="npm i curl2vro",
         links=[("Open curl2vRO", "https://curl2vro.vercel.app/", "primary"), ("GitHub", GH + "Curl2vRO", "gh"), ("npm", "https://www.npmjs.com/package/curl2vro", "npm"), ("Post", "https://cloudblogger.co.in/2025/05/05/curl2vro-effortlessly-convert-curl-commands-to-orchestrator-javascript-code/", "post")]),
    dict(id="modernvroapi", section="apps", name="modernvroapi.in", kind="API reference + MCP", color="blue", icon="t-api",
         status=("Live", "live"),
         desc="A fast, modern scripting API reference for vRO 7.x to VCF Orchestrator 9.x. Search classes, methods and plug-ins, or plug its MCP endpoint into your AI agent.",
         win=("modernvroapi.in", ['<span class="k">class</span> <span class="a">RESTHost</span>', '  createRequest(method, url, body)', '<span class="m">MCP · /api/mcp</span>']),
         links=[("Open modernvroapi.in", "https://modernvroapi.in/", "primary"), ("GitHub", GH + "modern-vroapi", "gh")]),
    # ---------- Developer tools ----------
    dict(id="vro-packlens", section="dev", name="vRO PackLens", kind="VS Code extension", color="teal", icon="t-lens",
         status=("Marketplace", "live"),
         desc="Click a .package file in VS Code and see it as a categorised folder tree: workflows, actions, elements. Edit scripts in editor tabs; saves go to a -modified.package copy so the original stays untouched.",
         win=("EXPLORER · PACKLENS", ['<span class="k">▾</span> Workflows', '  <span class="a">Provision VM</span>.js', '<span class="k">▸</span> Actions']),
         cmd="ext install imtrinity94.vro-packlens",
         links=[("Get the extension", "https://marketplace.visualstudio.com/items?itemName=imtrinity94.vro-packlens", "primary"), ("GitHub", GH + "vscode-vro-packlens", "gh")]),
    dict(id="vro-resizer", section="dev", name="vRO Code Editor Resizer", kind="Chrome extension", color="violet", icon="t-resize",
         status=("Chrome Web Store", "live"),
         desc="Adds a button to the vRO (VCF Orchestrator) code editor: Maximize to give your script the whole screen, Restore to put it back. Small fix, big difference when editing long actions.",
         win=("Orchestrator · Script", ['<span class="k">var</span> vms = <span class="a">VcPlugin</span>.getAllVirtualMachines();', '<span class="m">…</span>', '<span class="s">[ ⤢ Maximize ]</span>  <span class="m">[ Restore ]</span>']),
         links=[("Add to Chrome", "https://chromewebstore.google.com/detail/vro-code-editor-resizer/gbgologffcmhapnjimcpipiljeaadgpf", "primary"), ("Read the post", "https://cloudblogger.co.in/2026/01/22/new-release-vro-code-editor-resizer-2-0-0-chrome-plugin/", "post")]),
    dict(id="cloudblogger-editor", section="apps", name="Cloudblogger Editor", kind="Web app", color="violet", icon="t-editor",
         status=("Live", "live"),
         desc="A VCF Operations Orchestrator 9.1 script console that runs your JavaScript on the real Rhino 1.9.1 engine, in the browser. Mocked vRO APIs, an API explorer and autocomplete for 12 plug-ins. Nothing is sent to a server.",
         win=("Cloudblogger Editor · Rhino 1.9.1", ['<span class="k">var</span> vm = <span class="a">VcPlugin</span>.getAllVirtualMachines()[0];', '<span class="a">System</span>.log(vm.name);', '<span class="s">[info] web-01</span>  <span class="m">· 12 ms</span>']),
         links=[("Open the editor", "https://cloudblogger-editor.vercel.app/", "primary"), ("GitHub", GH + "cloudblogger-editor", "gh")]),
    dict(id="vcfa-lld-studio", section="apps", name="VCFA LLD Studio", kind="Design tool", color="orange", icon="t-design",
         status=("Live", "live"),
         desc="Answer requirement questions, pick VCF and VCF Automation design decisions, and export an Excel design reference sheet to write a low-level design from.",
         win=("LLD Studio · Decisions", ['<span class="s">✓</span> VCF-AUTO-NET-001', '<span class="s">✓</span> VCF-AUTO-IAM-002', '<span class="m">→ export .xlsx</span>']),
         links=[("Open LLD Studio", "https://imtrinity94.github.io/VCFA-LLD-Studio/", "primary"), ("GitHub", GH + "VCFA-LLD-Studio", "gh")]),

    # ---------- Learn ----------
    dict(id="vcf-orchestrator-guide", section="dev", name="VCF Orchestrator Guide", kind="Free book", color="green", icon="t-book",
         status=("Free", "live"),
         desc="A free, open book for Orchestrator beginners on VCF Operations Orchestrator 9.x, chapter by chapter with lab-tested samples and screenshots.",
         win=("Chapter 3 · Actions", ['<span class="k">function</span> <span class="a">getVmByName</span>(name) {', '  <span class="m">// lab-tested on 9.1.1</span>', '}']),
         links=[("Start reading", "https://imtrinity94.github.io/vcf-orchestrator-guide/", "primary"), ("GitHub", GH + "vcf-orchestrator-guide", "gh")]),

    # ---------- Archived ----------
    dict(id="vrodoc", section="archive", name="vRODoc", kind="PowerShell script", color="blue", icon="t-doc",
         status=("Archived", "archived"),
         desc="Pulls a package from Orchestrator, turns its actions into JSDoc-annotated JavaScript and generates searchable HTML documentation.",
         links=[("GitHub", GH + "vRODoc", "gh"), ("Post", "https://cloudblogger.co.in/2025/04/29/vrodoc/", "post")]),
    dict(id="wdt4vro", section="archive", name="WDT4vRO", kind="Web app", color="orange", icon="t-flow",
         status=("Archived", "archived"),
         desc="Workflow documentation tool that drew vRO workflow schemas in the real Orchestrator design. Its schema view now lives on in vRO Peekage.",
         links=[("Use vRO Peekage instead", "#vro-peekage", "plain"), ("GitHub", GH + "wdt4vro", "gh")]),
]

SECTIONS = [
    ("mcp", "MCP servers", "Connect Claude or any MCP-capable agent to your VCF platform."),
    ("apps", "Web apps", "Open in a browser. Nothing to install, nothing leaves your machine unless you say so."),
    ("dev", "Editor add-ons and learning", "Make the editors you already use better, and learn Orchestrator from scratch."),
    ("archive", "Archived", "Older tools, no longer developed. Kept here for anyone still using them."),
]

e = html.escape


def link_html(label, url, style):
    if style == "primary":
        return f'<a class="btn btn--primary" href="{e(url)}">{e(label)} <svg><use href="#i-arrow"/></svg></a>'
    if style == "primary-gh":
        return f'<a class="btn btn--primary" href="{e(url)}"><svg><use href="#i-gh"/></svg>{e(label)}</a>'
    icon = {"gh": "i-gh", "npm": "i-npm", "post": "i-post"}.get(style)
    ic = f'<svg><use href="#{icon}"/></svg>' if icon else ""
    return f'<a class="btn" href="{e(url)}">{ic}{e(label)}</a>'


def art_html(t, feature=False):
    title, lines = t["win"]
    body = "".join(f"<div>{ln}</div>" for ln in lines)  # lines are trusted, hand-written markup
    return (f'<div class="art" aria-hidden="true">'
            f'<div class="art__glyph"><svg><use href="#{t["icon"]}"/></svg></div>'
            f'<div class="win"><div class="win__bar"><i></i><i></i><i></i><span>{e(title)}</span></div>'
            f'<div class="win__body">{body}</div></div>'
            f'<div class="art__chip"><b><svg><use href="#{t["icon"]}"/></svg></b>{e(t["kind"])}</div></div>')


def badge_html(status):
    label, kind = status
    if kind == "npm":
        return '<span class="badge badge--npm">npm</span>'
    return f'<span class="badge badge--{kind}">{e(label)}</span>'


def cmd_html(cmd):
    lines = cmd if isinstance(cmd, list) else [cmd]
    body = "".join(f'<span class="cmd__line"><span class="p">$ </span>{e(l)}</span>' for l in lines)
    return (f'<div class="cmd"><code>{body}</code>'
            f'<button class="copy" type="button" data-copy="{e(chr(10).join(lines))}" aria-label="Copy commands">'
            f'<svg class="i-copy"><use href="#i-copy"/></svg><svg class="i-done"><use href="#i-done"/></svg></button></div>')


def archived_html(t):
    links = "".join(link_html(*l) for l in t["links"])
    return (f'<article class="tool tool--archived c-{t["color"]}" id="{t["id"]}">'
            f'<div class="tool__top"><span class="tool__icon"><svg><use href="#{t["icon"]}"/></svg></span>'
            f'<div class="tool__title"><div class="tool__name">{e(t["name"])}</div>'
            f'<div class="tool__kind">{e(t["kind"])} <span class="badge badge--archived">Archived</span></div></div></div>'
            f'<p class="tool__desc">{e(t["desc"])}</p><div class="tool__links">{links}</div></article>')


def card_html(t):
    if t["section"] == "archive":
        return archived_html(t)
    parts = [f'<article class="tool tool--rich c-{t["color"]}" id="{t["id"]}">', art_html(t),
             f'<div class="eyebrow-sm">{e(t["kind"])}<span class="dot"></span>{badge_html(t["status"])}</div>',
             f'<h3 class="tool__name">{e(t["name"])}</h3>',
             f'<p class="tool__desc">{e(t["desc"])}</p>']
    if t.get("cmd"):
        parts.append(cmd_html(t["cmd"]))
    if t["links"]:
        parts.append('<div class="tool__links">' + "".join(link_html(*l) for l in t["links"]) + "</div>")
    parts.append("</article>")
    return "".join(parts)


def feature_html():
    t = dict(TOOLS[0])
    t["win"] = ("claude · vRO dev loop", [
        '<span class="m">1</span> look up <span class="a">RESTHost.createRequest</span> <span class="m">· modernvroapi.in</span>',
        '<span class="m">2</span> vro_save_action <span class="k">com.lab.rest</span> <span class="s">✓ 1.0.0</span>',
        '<span class="m">3</span> vro_run_action <span class="s">✓ passed</span>',
        '<span class="m">4</span> vro_export_package <span class="m">→ Peekage</span>'])
    t["kind"] = "Featured"
    return f'''
	<section class="section" aria-labelledby="featured-h">
		<div class="feature c-blue">
			{art_html(t, True)}
			<div class="feature__body">
				<div class="eyebrow-sm">Featured<span class="dot"></span>AI-driven vRO development</div>
				<h3 id="featured-h">From API lookup to a tested package, with an AI agent doing the clicks</h3>
				<p>Three of these tools close the loop for vRO developers: find the right scripting API, build and test workflows and actions in a real Orchestrator, then read the exported package back.</p>
				<div class="loop">
					<a href="#modernvroapi"><b>1 · Look up</b><span>modernvroapi.in</span></a>
					<a href="#vcf-orchestrator-mcp"><b>2 · Build and test</b><span>vcf-orchestrator-mcp</span></a>
					<a href="#vro-peekage"><b>3 · Review</b><span>vRO Peekage</span></a>
				</div>
			</div>
		</div>
	</section>'''


def main():
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    fonts = {k: base64.b64encode(open(os.path.join(HERE, f), "rb").read()).decode()
             for k, f in (("FLEX", "google-sans-flex-wght.woff2"), ("CODE", "google-sans-code-wght.woff2"))}
    sections = [feature_html()]
    for sid, title, sub in SECTIONS:
        cards = "".join(card_html(t) for t in TOOLS if t["section"] == sid)
        sections.append(f'''
	<section class="section" id="{sid}" aria-labelledby="{sid}-h">
		<div class="section__head"><div><h2 id="{sid}-h">{e(title)}</h2><p>{e(sub)}</p></div></div>
		<div class="grid">{cards}</div>
	</section>''')
    active = [t for t in TOOLS if t["section"] != "archive"]
    mosaic = "".join(f'<a class="tile c-{t['color']}{' tile--wide' if i == 0 and len(active) % 3 == 2 else ''}" href="#{t['id']}"><span class="tile__ic"><svg><use href="#{t['icon']}"/></svg></span><span class="tile__name">{e(t['name'])}</span></a>' for i, t in enumerate(active))
    jump = "".join(f'<a href="#{sid}">{e(title)}</a>' for sid, title, _ in SECTIONS if sid != "archive")
    out = (tpl.replace("{{FONT_FLEX}}", fonts["FLEX"]).replace("{{FONT_CODE}}", fonts["CODE"])
              .replace("{{COUNT_ALL}}", str(sum(1 for t in TOOLS if t["section"] != "archive")))
              .replace("{{COUNT_MCP}}", str(sum(1 for t in TOOLS if t["section"] == "mcp")))
              .replace("{{JUMP}}", jump).replace("{{MOSAIC}}", mosaic).replace("{{SECTIONS}}", "\n".join(sections)))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote", os.path.join(OUT, "index.html"), len(out), "bytes")


if __name__ == "__main__":
    main()
