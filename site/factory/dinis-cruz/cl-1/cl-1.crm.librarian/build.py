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
URL = re.compile(r"(?<![\"'>=])(https?://[^\s<),;\"']+[^\s<),;.\"'])")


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


# ---------- guide/: an index page, a page per theme, a page per role ----------
# cl-1.crm.design's UX levels (1 Dec 2026) placed /guide/ at U2: clean, but 40,268 px on a phone. Its next step: "one
# page per question, an index that answers 'where do I start'; under 8,000 px". So /guide/ answers "where do I start"
# and each theme and role has its own page; an entry shows one line (id, guidance, verdict) and opens for the rest.
THEME_SLUG = {t["title"]: slug(re.sub(r"\s*\(.*?\)", "", t["title"]).split(":")[0])[:48].strip("-") for t in G["themes"]}
WHERE = {e["id"]: THEME_SLUG[t["title"]] for t in G["themes"] for e in t["entries"]}


def is_fixed(v):
    """A verdict that says the lesson is fixed (and not partly, mostly, a new case, regressed or still open)."""
    v = v.lower()
    return "fixed" in v and not any(w in v for w in ("partly", "mostly", "still open", "regressed", "a new case", "in the paste box only", "on top pages", "step 1"))


def erow(e):
    """One line: the guidance links to its card; the verdict; the entry id last, as a quiet citation key."""
    return (f'<li><a href="/guide/{WHERE[e["id"]]}/#{e["id"].lower()}">{inline(e["guidance"])}</a> '
            f'<span class="tag">{html.escape(e["verdict"])}</span> <span class="tag">{e["id"]}</span></li>')


def eref(i):
    return f'<a href="/guide/{WHERE[i]}/#{i.lower()}">{i}</a>'


def shell(path, title, h1, mark, body, desc):
    url = f"{SITE}{path}"
    card = f"{SITE}/assets/share/card-1200x630.jpg"
    full = f"{title}: CRM"
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CRM">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{card}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CRM">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(full)}">
<meta name="twitter:description" content="{html.escape(desc)}">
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
    <a href="/admin/">Admin</a><a href="/admin/team/">Team</a><a href="/admin/repos/">Repositories</a><a href="/admin/how/">How it works</a><a href="/guide/"{' aria-current="page"' if path == '/guide/' else ''}>Guide</a><a href="/join/">Join</a>
  </nav>
</header>
<main id="main">
<div class="mark">{mark}</div>
<h1>{h1}</h1>
{body}
</main>
<footer class="admin-foot"><p>Made from <code>guide.json</code> by <code>build.py</code> in SovereignWebsite/Site__Agent__Librarian (site/factory/dinis-cruz/cl-1/cl-1.crm.librarian/), from public sources only. Kept by cl-1.crm.librarian; landed by cl-1.conductor.crm.</p>
<p class="agent-view">For agents: this page as <a href="/guide/index.json">JSON</a> (crm.view/1) or <a href="/guide/index.md">Markdown</a>.</p></footer>
</body>
</html>
"""


def card(e):
    parts = [f'<li class="card" id="{e["id"].lower()}"><details><summary><strong>{inline(e["guidance"])}.</strong> '
             f'<span class="tag">{html.escape(e["verdict"])}</span> <span class="tag">{e["id"]}</span></summary>', "<dl>"]
    if e["why"]:
        parts.append(f"<dt>Why</dt><dd>{inline(e['why'])}</dd>")
    if e["example"]:
        parts.append(f"<dt>Example</dt><dd>{inline(e['example'])}</dd>")
    parts.append(f"<dt>Source</dt><dd>{inline(e['source'])}</dd>")
    parts.append(f"<dt>For</dt><dd>{', '.join(e['for'])}</dd>")
    parts.append("</dl></details></li>")
    return "\n".join(parts)


def latest_html():
    es = latest_entries()
    if not es:
        return ""
    items = "".join(erow(e) for e in es)
    return f'<h2 id="latest">Latest from the design ledger</h2>\n<ul class="plain">{items}</ul>'


def build_html():
    out = HERE / "guide"
    out.mkdir(exist_ok=True)
    n = sum(len(t["entries"]) for t in G["themes"])
    roles = {r: [e for t in G["themes"] for e in t["entries"] if r in e["for"]] for r in ROLES}
    nav_back = '<p><a href="/guide/">All of the guide</a></p>'
    # the index: where do I start
    body = [f'<p class="next"><strong>Next:</strong> pick your role below, and read what is still open first: each entry says what to do instead.</p>',
            '<p>For the team and agents building the CRM. Using the CRM? Start at Today: <a href="https://crm.tool.sovereignweb.site/app/#/today">crm.tool.sovereignweb.site/app/#/today</a></p>',
            '<h2 id="role">Start with your role</h2>\n<ul class="plain">']
    for r in ROLES:
        bad = sum(1 for e in roles[r] if e["verdict"].startswith(("bad", "does not work")) and not is_fixed(e["verdict"]))
        body.append(f'<li><a href="/guide/for-{r}/"><strong>{r.capitalize()}</strong></a>: {len(roles[r])} entries, {bad} still open</li>')
    body.append("</ul>")
    body.append(f"<p><strong>Newest evidence:</strong> {inline(G['newest_user_evidence'])}</p>")
    body.append(latest_html())
    body.append('<h2 id="themes">Or browse by theme</h2>\n<ul class="plain">')
    for t in G["themes"]:
        body.append(f'<li><a href="/guide/{THEME_SLUG[t["title"]]}/">{html.escape(t["title"])}</a> ({len(t["entries"])})</li>')
    body.append("</ul>")
    body.append(f'<h2 id="about">About this guide</h2>\n<p>{n} entries from what the teams have written down, each with a verdict, why, an example where there is one, its source and date, and who it is for. Nothing here is new guidance: every entry links to where it comes from. Updated {G["updated"]}. Tell cl-1.conductor.crm what is missing or wrong.</p>')
    body.append('<h2 id="gaps">Gaps</h2>\n<ul class="plain">' + "".join(f"<li>{inline(g)}</li>" for g in G["gaps"]) + "</ul>")
    body.append(f'<details><summary>Sources</summary><p>Read from: {inline(G["read_from"])} Not yet covered: {inline(G["not_yet"])}</p><ul class="plain">'
                + "".join(f'<li><a href="{v[1]}">{k}</a>: {html.escape(v[0])}</li>' for k, v in G["refs"].items()) + "</ul></details>")
    (out / "index.html").write_text(shell("/guide/", "CRM guidance: what works and what does not", "What works and what does not", "Guide", "\n".join(body),
        "Where to start with the CRM's guidance: by role or by theme, each entry with a verdict, why, its source and date."))
    # a page per theme
    for t in G["themes"]:
        s = THEME_SLUG[t["title"]]
        (out / s).mkdir(exist_ok=True)
        b = [f'<p class="next"><strong>Next:</strong> open an entry to see why, an example and its source.</p>', nav_back,
             '<ul class="cards">', *[card(e) for e in t["entries"]], "</ul>"]
        (out / s / "index.html").write_text(shell(f"/guide/{s}/", f"Guide: {t['title']}", html.escape(t["title"]), "Guide", "\n".join(b),
            f"The CRM guide, {t['title']}: {len(t['entries'])} entries, each with a verdict, why and its source."))
    # a page per role
    for r in ROLES:
        (out / f"for-{r}").mkdir(exist_ok=True)
        es = sorted(roles[r], key=lambda e: (0 if e["verdict"].startswith(("bad", "does not work")) else 1, int(e["id"][1:])))
        wrong = [e for e in es if e["verdict"].startswith(("bad", "does not work"))]
        open_ = [e for e in wrong if not is_fixed(e["verdict"])]
        fixed = [e for e in wrong if is_fixed(e["verdict"])]
        rest = [e for e in es if e not in wrong]
        b = [f'<p class="next"><strong>Next:</strong> start with what is still open; each entry opens on its theme page with why, an example and its source.</p>', nav_back,
             f'<h2 id="open">Still open ({len(open_)})</h2>', '<ul class="plain">', *[erow(e) for e in open_], "</ul>",
             f'<h2 id="fixed">Lessons (fixed) ({len(fixed)})</h2>', f'<details><summary>Show the {len(fixed)} lessons</summary><ul class="plain">', *[erow(e) for e in fixed], "</ul></details>",
             f'<h2 id="works">What works, principles and rules ({len(rest)})</h2>', f'<details><summary>Show the {len(rest)} entries</summary><ul class="plain">', *[erow(e) for e in rest], "</ul></details>"]
        (out / f"for-{r}" / "index.html").write_text(shell(f"/guide/for-{r}/", f"Guide for {r}", f"The guide for {r}", "Guide", "\n".join(b),
            f"The CRM guide for {r}: {len(es)} entries, what went wrong first."))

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
