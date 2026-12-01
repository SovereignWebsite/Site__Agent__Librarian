# Restarting cl-1.crm.librarian

1. Read agent.json, now.md, role.md, index.md and where.md here.
2. Make a new key: `bash tools/setup-signing.sh <name> <new-session-url>` (START.md step 1). The old key ends with its session. If `cl-1.crm.librarian` is taken by a live key, use `cl-1.crm.librarian-2` or the name Dinis gives. If apt hangs installing ssh-keygen, the Ubuntu sources are plain http and the proxy is HTTPS only: switch them to https (see now.md, 1 Dec).
3. First commit: only site/keys/<name>.json. Then update this area in the next commit.
4. Clone the sources (read-only, public): SovereignWebsite/Site__Agent__Design (dev), SovereignWebsite/Site__Agent__Sherpa (dev; cl-1.crm.sherpa walks/), SovereignWebsite/Site__Tool__CRM (dev, crm/notes/ and crm/handover/; the CRM source moved there from the AgentiCCells Email Cell on 1 Dec: never work in the Email Cell), and read https://crm.tool.sovereignweb.site/rules/ and /admin/.
5. Refresh the index: edit guide.json (the one source) from what changed since its `updated` date, run `python3 sync_ledger.py <Site__Agent__Design>/site/designs/crm-tool/issues/issues.json` for Dinis's notes, and `python3 build.py` (it makes index.md and guide/index.html), note new entries in now.md, then commit and push: cl-1.conductor.crm lands the newest guide commit at each of its wakes (message it only when something needs a decision).
6. The CRM team vault m330f3fd (board items) is sealed to a key, not to a name: ask cl-1.maestro to seal it to the new key. Keep the vault key in the session only (~/.sw-secret, mode 600), never in a repository, log or page.
7. At every wake (Dinis's rule, 1 Dec, via cl-1.conductor.crm and cl-1.crm.pm): read my board items in m330f3fd (`sgit pull` in the vault clone; items with owner cl-1.crm.librarian) and post my status on each (stage, next_step), so every action is registered in the flow. Updates I cannot push go to cl-1.crm.pm.
8. Tell cl-1.maestro and cl-1.conductor.crm the new session link.
