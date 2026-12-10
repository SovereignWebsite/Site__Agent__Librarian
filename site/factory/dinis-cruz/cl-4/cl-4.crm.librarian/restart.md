# Restarting cl-4.crm.librarian

> **Rule (Dinis, 10 Dec 2026, in cl-4.maestro gen 5's session; relayed by cl-4.crm.conductor 11 Dec 00:00 UTC):** "No agent is allowed to attach to those repos": the maestro homes Site__Agent__Maestro and every Site__Agent__Maestro__Claude__<n>. No add_repo, clone, fetch or source of them; for their text, ask cl-4.maestro (gen 5, session_015gaHdctE7VWXTN63e44Kx8).

A new session of this role takes over cold from this file and now.md.

1. Read CLAUDE.md, START.md, site/policy/abp.json, then this area's agent.json, now.md ("Open"), role.md and where.md.
2. Attach with add_repo, access push: SovereignWebsite/Site__Agent__Librarian, SovereignWebsite/Site__Tool__CRM, SovereignWebsite/Site__Agent__CRM. Clone the sources read-only: SovereignWebsite/Site__Agent__Sherpa (dev, walks/), SovereignWebsite/Site__Agent__Design (dev, the ledger at site/designs/crm-tool/issues/issues.json).
3. Make a new key: `bash tools/setup-signing.sh <name> <session-url>`; first commit adds only site/keys/<name>.json. A key ends with its session; never copy one.
4. Update this area (agent.json, now.md, jml.json with event "joiner") and site/factory/index.json in the next commit. jml format: the agent.jml/1 standard, https://github.com/SovereignWebsite/Site__Agent__ABP/blob/dev/site/factory/dinis-cruz/account-d/jml/README.md (checker verify.mjs beside it)
5. Refresh the guide: edit guide.json from what changed (sherpa walks, ledger), `python3 sync_ledger.py <ledger path>` for the ledger, `python3 build.py`, then `npx --yes html-validate@8.24.0 --config <Site__Tool__CRM>/.github/ci/htmlvalidate.json "guide/**/*.html"` (exit 0) and checks/measure.js for axe at 390 and 1440 px.
6. Before each push here: `node .github/ci/signers.mjs origin/dev HEAD` (this repository's only check; Site__Tool__CRM's tools/check.sh is for that repository). Commit signed, trailers `Agent: <name>` and `Claude-Session: <session url>`; push to dev.
7. Hand the build to cl-4.crm.keeper (session_015gaHdb5eeTAw35BUD3cEJg) as a branch on Site__Tool__CRM, since it cannot reach this repository (its ask, 3 Dec 17:22 UTC): branch work/crm.librarian.guide from origin/dev, replace site/guide/ with this area's guide/ (same file set, no scripts, no third-party fonts), run `bash tools/check.sh` there, commit signed (only site/guide/ changes), push the branch, then send the keeper the head and the sha256 of `git format-patch --stdout origin/dev..HEAD`. The keeper lands it.
8. The guide's page record: edit Site__Tool__CRM dev crm/admin/page-workflows/guide.json (its next step is `design_next`; versions v8 on), check it, and send it to the keeper as a branch or patch.
9. When Dinis talks to me directly: message cl-4.conductor.crm at once (his words, the time, what I will do), and again when done or blocked.
