#!/usr/bin/env python3
"""Bring the design ledger (Dinis's notes and crm.design's findings) from cl-1.crm.design into guide.json (theme 10), then rebuild.

Usage, from this folder:  python3 sync_ledger.py <path to Site__Agent__Design>/site/designs/crm-tool/issues/issues.json
- a crm-ux entry not yet in the guide becomes a new G entry (his words verbatim, measured facts, principle, article, fix);
- a ledger id already in the guide (matched by `issues`, in any theme) is not added again; if the entry is one of
  Dinis's notes (theme 10), its verdict's fix status is updated (sent, applied, verified ...); the rest of the
  entry (including any "See also" added by hand) is left alone;
- keeps two join fields for cl-1.crm.ontologist's graph: `issues` (the ledger ids) and `principle_ids` / `principle_id` (from the ledger);
- never touches `cites`: ledger ids an entry quotes without owning (each ledger id sits in exactly one entry's `issues`);
- prints what changed, so now.md and the commit message can say it. Never deletes an entry.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = "https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site"
THEME = "The design ledger: Dinis's notes and design findings"
FOR = {"design": ["design", "dev"], "information-design": ["design", "dev"], "principle": ["design", "dev"],
       "flow": ["onboarding", "design", "dev"], "wording": ["design", "dev"], "bug": ["dev"], "concern": ["design", "dev"]}


def link(p):
    if not p:
        return ""
    if p.startswith("/designs/"):
        name = p.rstrip("/").split("/")[-1]
        return f"[{name}]({D}{p}{'index.html' if p.endswith('/') else ''})"
    return p


def verdict(i):
    return {"principle": "decided (Dinis)", "concern": "requirement (Dinis)"}.get(i["kind"], "bad") + f", fix {i['status']}"


def entry(gid, i):
    # Who said it: Dinis's own notes carry no `source`; entries from agents (the sherpa's walks, crm.design's checks) name theirs.
    who = i.get("source") or "Dinis"
    why = f"{who}: \"{i['quote']}\""
    if i.get("observed"):
        why += f" Measured: {i['observed']}."
    if i.get("article"):
        why += f" Written up: {link(i['article'])}."
    ex = link(i["fix"]) if i.get("fix", "").startswith("/") else ""
    if i.get("fix") and not ex:
        why += f" Fix: {i['fix']}."
    day = str(int(i["date"][8:10]))
    month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(i["date"][5:7]) - 1]
    return {"id": gid, "guidance": i["principle"].rstrip("."), "verdict": verdict(i), "why": why, "example": ex,
            "source": f"[Ledger] {i['id']}, page {i['page']} ({day} {month})", "for": FOR.get(i["kind"], ["design", "dev"])}


def main(ledger_path):
    G = json.loads((HERE / "guide.json").read_text())
    L = json.loads(Path(ledger_path).read_text())["issues"]
    theme = next(t for t in G["themes"] if t["title"] == THEME)
    # A ledger id matches an entry by its `issues` field, in any theme: entries first written from other sources (the
    # sherpa's walks, reviews) carry the ledger ids that repeat them, and keep their own verdict (their source is newer).
    by_ux = {}
    for th in G["themes"]:
        for e in th["entries"]:
            for ux in e.get("issues", []) or re.findall(r"crm-ux-\d+", e["source"]):
                by_ux.setdefault(ux, e)
    in_theme = {id(e) for e in theme["entries"]}
    last = max(int(e["id"][1:]) for t in G["themes"] for e in t["entries"])
    changes = []
    for i in L:
        e = by_ux.get(i["id"])
        if e is None:
            last += 1
            theme["entries"].append(entry(f"G{last:02d}", i))
            changes.append(f"new G{last:02d} from {i['id']}: {i['principle']}")
        elif id(e) in in_theme and e["verdict"] != verdict(i):
            changes.append(f"{e['id']} ({i['id']}): {e['verdict']} -> {verdict(i)}")
            e["verdict"] = verdict(i)
        e = by_ux.get(i["id"]) or theme["entries"][-1]
        # Stable join fields for cl-1.crm.ontologist's graph: the ledger id(s), and the ledger's principle id once it has one.
        if i["id"] not in e.get("issues", []):
            e["issues"] = sorted(set(e.get("issues", [])) | {i["id"]})
            changes.append(f"{e['id']}: issues += {i['id']}")
    # Principle ids, per entry: `principle_ids` lists every principle of the ledger entries it carries; `principle_id`
    # is set only when there is exactly one (an entry such as G80 carries two issues with two principles).
    pid = {i["id"]: i.get("principle_id") for i in L}
    for th in G["themes"]:
        for e in th["entries"]:
            ps = sorted({pid[x] for x in e.get("issues", []) if pid.get(x)})
            if not ps:
                continue
            if e.get("principle_ids") != ps:
                e["principle_ids"] = ps
                changes.append(f"{e['id']}: principle_ids = {ps}")
            one = ps[0] if len(ps) == 1 else None
            if e.get("principle_id") != one:
                if one:
                    e["principle_id"] = one
                else:
                    e.pop("principle_id", None)
                changes.append(f"{e['id']}: principle_id = {one}")
    if changes:
        (HERE / "guide.json").write_text(json.dumps(G, indent=1, ensure_ascii=False) + "\n")
        subprocess.run([sys.executable, str(HERE / "build.py")], check=True)
    print("\n".join(changes) or "no change")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/home/user/Site__Agent__Design/site/designs/crm-tool/issues/issues.json")
