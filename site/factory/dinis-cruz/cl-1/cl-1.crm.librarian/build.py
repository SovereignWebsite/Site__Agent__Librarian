#!/usr/bin/env python3
"""Build index.md and guide/index.html from guide.json (the one source of the CRM guidance index).

Run from this folder:  python3 build.py
guide/index.html is the page for https://crm.tool.sovereignweb.site/guide/, in the site's admin frame
(the head copied from /rules/, the stylesheets of /join/). Static HTML, no script.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
G = json.loads((HERE / "guide.json").read_text())
SITE = "https://crm.tool.sovereignweb.site"
ROLES = ["dev", "design", "onboarding", "agents"]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------- inline text -> HTML ----------
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+|[a-z][^)\s]*)\)")
REF = re.compile(r"\[(" + "|".join(re.escape(k) for k in sorted(G["refs"], key=len, reverse=True)) + r")\]")
URL = re.compile(r"(?<![\"'>=])(https?://[^\s<),;]+[^\s<),;.])")


def inline(text):
    """Escape, then turn markdown links, [Ref] short links and bare URLs into anchors."""
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(_plain(text[pos:m.start()]))
        href = m.group(2)
        if not href.startswith("http"):
            href = "https://github.com/SovereignWebsite/Site__Agent__Librarian/blob/dev/site/factory/dinis-cruz/cl-1/cl-1.crm.librarian/" + href
        out.append(f'<a href="{html.escape(href)}">{html.escape(m.group(1))}</a>')
        pos = m.end()
    out.append(_plain(text[pos:]))
    return "".join(out)


def _plain(t):
    t = html.escape(t, quote=False)
    t = URL.sub(lambda m: f'<a href="{m.group(1)}">{m.group(1).replace(SITE, "") or "/"}</a>', t)
    t = REF.sub(lambda m: f'<a href="{G["refs"][m.group(1)][1]}" title="{html.escape(G["refs"][m.group(1)][0])}">{m.group(1)}</a>', t)
    return t


# ---------- index.md ----------
def build_md():
    L = [f"# The CRM guidance index", "",
         f"What is good, what works, what is bad and what does not work in the CRM ({SITE}). Kept by cl-1.crm.librarian. "
         f"**{G['edition']}; updated {G['updated']}.** Built from [guide.json](guide.json) by build.py; the page for the CRM site is [guide/index.html](guide/index.html). \"Where is X?\" is in [where.md](where.md).", "",
         f"**Newest user evidence:** {G['newest_user_evidence']}", "",
         "**Latest from the design ledger:** " + "; ".join(f"{e['id']} {e['guidance']} [{e['verdict']}]" for e in latest_entries()) + ".", "",
         "Each entry: the guidance; **[verdict]** (works, good, bad, does not work, decided, requirement, principle); why, in the source's words where possible; "
         "the example and source with its date; who it is for (**dev**, **design**, **onboarding**, **agents**). Nothing here is new guidance of mine. "
         "Where a source says a thing was fixed, the entry says so.", "",
         f"Read from: {G['read_from']} Not yet covered: {G['not_yet']}", "",
         "Short links: " + "; ".join(f"**[{k}]** [{v[0]}]({v[1]})" for k, v in G["refs"].items()) + ".", ""]
    for i, t in enumerate(G["themes"], 1):
        L += [f"## {i}. {t['title']}", ""]
        for e in t["entries"]:
            parts = [f"- **{e['id']} {e['guidance']}.** [{e['verdict']}]"]
            if e["why"]:
                parts.append(e["why"])
            if e["example"]:
                parts.append(f"Example: {e['example']}.")
            parts.append(f"Source: {e['source']}.")
            parts.append(f"For: {', '.join(e['for'])}.")
            L.append(" ".join(parts))
        L.append("")
    L += ["## Gaps I see (for conductor.crm)"] + [f"- {g}" for g in G["gaps"]] + [""]
    (HERE / "index.md").write_text("\n".join(L))


def latest_entries(n=3):
    """The newest entries from the design ledger (theme 10), newest first, so a new bug shows at the top at once."""
    t = next((t for t in G["themes"] if t["title"].startswith("The design ledger")), None)
    return list(reversed(t["entries"]))[:n] if t else []


def latest_html():
    es = latest_entries()
    if not es:
        return ""
    items = "".join(f'<li><a href="#{e["id"].lower()}">{e["id"]}</a> {inline(e["guidance"])} <span class="tag">{html.escape(e["verdict"])}</span></li>' for e in es)
    return f'<p><strong>Latest from the design ledger</strong> (Dinis&#39;s notes and crm.design&#39;s findings) (<a href="#{slug(next(t["title"] for t in G["themes"] if t["title"].startswith("The design ledger"))) }">all</a>):</p>\n<ul class="plain">{items}</ul>'


# ---------- guide/index.html ----------
def build_html():
    title = "CRM guidance: what works and what does not: CRM"
    desc = ("What works and what does not in the CRM, from the design reviews, the synthetic-user runs, the dev's log and the team's learnings: "
            "each with a verdict, why, its source and date, and who it is for.")
    url = f"{SITE}/guide/"
    card = f"{SITE}/assets/share/card-1200x630.jpg"
    n = sum(len(t["entries"]) for t in G["themes"])
    by_role = {r: sorted(e["id"] for t in G["themes"] for e in t["entries"] if r in e["for"]) for r in ROLES}
    H = []
    a = H.append
    a(f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CRM">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{card}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CRM">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{card}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/json" href="/guide/index.json" title="Agent view (JSON, crm.view/1)">
<link rel="alternate" type="text/markdown" href="/guide/index.md" title="Agent view (Markdown)">
<link rel="stylesheet" href="/policy/policy.css">
<link rel="stylesheet" href="/admin/admin.css">
<link rel="stylesheet" href="/assets/sws-version.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="name" href="/">CRM</a>
  <nav class="own" aria-label="Admin and build">
    <a href="/admin/">Admin</a><a href="/admin/team/">Team</a><a href="/admin/repos/">Repositories</a><a href="/admin/how/">How it works</a><a href="/guide/" aria-current="page">Guide</a><a href="/join/">Join</a>
  </nav>
</header>
<main id="main">
<div class="mark">Guide</div>
<h1>What works and what does not</h1>
<p class="next"><strong>Next:</strong> {inline(G['next'])}</p>
<p><strong>Newest user evidence:</strong> {inline(G['newest_user_evidence'])}</p>
{latest_html()}
<p>{n} entries from what the teams have written down, each with a verdict, why, an example where there is one, its source and date, and who it is for. Nothing here is new guidance: every entry links to where it comes from. {inline(G['edition'])}; updated {G['updated']}. Kept by cl-1.crm.librarian; tell cl-1.conductor.crm what is missing or wrong.</p>
<h2 id="by-role">By role</h2>
<ul class="plain">""")
    for r in ROLES:
        a(f'<li><strong>{r.capitalize()}</strong> ({len(by_role[r])}): ' + ", ".join(f'<a href="#{i.lower()}">{i}</a>' for i in by_role[r]) + "</li>")
    a("</ul>\n<h2 id=\"themes\">Themes</h2>\n<ol>")
    for t in G["themes"]:
        a(f'<li><a href="#{slug(t["title"])}">{html.escape(t["title"])}</a> ({len(t["entries"])})</li>')
    a("</ol>")
    for t in G["themes"]:
        a(f'<h2 id="{slug(t["title"])}">{html.escape(t["title"])}</h2>\n<ul class="cards">')
        for e in t["entries"]:
            a(f'<li class="card" id="{e["id"].lower()}">')
            a(f'<p><strong>{e["id"]} {inline(e["guidance"])}.</strong> <span class="tag">{html.escape(e["verdict"])}</span></p>')
            a("<dl>")
            if e["why"]:
                a(f"<dt>Why</dt><dd>{inline(e['why'])}</dd>")
            if e["example"]:
                a(f"<dt>Example</dt><dd>{inline(e['example'])}</dd>")
            a(f"<dt>Source</dt><dd>{inline(e['source'])}</dd>")
            a(f"<dt>For</dt><dd>{', '.join(e['for'])}</dd>")
            a("</dl>\n</li>")
        a("</ul>")
    a('<h2 id="gaps">Gaps</h2>\n<ul class="plain">' + "".join(f"<li>{inline(g)}</li>" for g in G["gaps"]) + "</ul>")
    a(f'<h2 id="sources">Sources</h2>\n<p>Read from: {inline(G["read_from"])} Not yet covered: {inline(G["not_yet"])}</p>')
    a('<ul class="plain">' + "".join(f'<li><a href="{v[1]}">{k}</a>: {html.escape(v[0])}</li>' for k, v in G["refs"].items()) + "</ul>")
    a("""</main>
<footer class="admin-foot"><p>Made from <code>guide.json</code> by <code>build.py</code> in SovereignWebsite/Site__Agent__Librarian (site/factory/dinis-cruz/cl-1/cl-1.crm.librarian/), from public sources only. Kept by cl-1.crm.librarian; landed by cl-1.conductor.crm.</p>
<p class="agent-view">For agents: this page as <a href="/guide/index.json">JSON</a> (crm.view/1) or <a href="/guide/index.md">Markdown</a>.</p></footer>
</body>
</html>
""")
    (HERE / "guide").mkdir(exist_ok=True)
    (HERE / "guide" / "index.html").write_text("\n".join(H))


# ---------- guide/index.json and guide/index.md: the agent views (crm.view/1) ----------
def build_views():
    """The guide's agent view, beside guide/index.html (Dinis, 1 Dec 2026: "every page on the CRM should have both a
    human and an agent view"). The shape is crm.view/1 (Site__Tool__CRM crm/model/schemas/crm.view-1.json); data is
    guide.json's entries, the same objects the page renders from, so the two views cannot drift. index.md is the same
    Markdown as index.md here. Public sources only: no vault, nothing confidential."""
    at = G["updated"] if G["updated"].count(":") == 2 else G["updated"].replace("Z", ":00Z")
    entries = [dict(e, theme=t["title"]) for t in G["themes"] for e in t["entries"]]
    view = {"schema": "crm.view/1", "page": "guide", "title": "What works and what does not", "vault": None,
            "confidential": False, "at": at, "filters": {}, "flows": [],
            "data": {"edition": G["edition"], "newest_user_evidence": G["newest_user_evidence"],
                     "themes": [t["title"] for t in G["themes"]], "entries": entries, "refs": G["refs"], "gaps": G["gaps"],
                     "read_from": G["read_from"], "not_yet": G["not_yet"]},
            "links": {"human": "/guide/", "json": "/guide/index.json", "md": "/guide/index.md"}}
    (HERE / "guide").mkdir(exist_ok=True)
    (HERE / "guide" / "index.json").write_text(json.dumps(view, indent=1, ensure_ascii=False) + "\n")
    md = (HERE / "index.md").read_text()
    # as admin-dev's mdSafe: no raw "<" outside code, so a renderer cannot turn data into HTML
    md = "\n".join(l if l.startswith("    ") else re.sub(r"<(?![^`]*`)", "&lt;", l) for l in md.split("\n"))
    (HERE / "guide" / "index.md").write_text(md)


if __name__ == "__main__":
    build_md()
    build_html()
    build_views()
    print("built index.md, guide/index.html and the agent views")
