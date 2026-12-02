# Restarting cl-1.crm.librarian

## For a new session in the cl-4 account (2 Dec, about 16:00 UTC)

Dinis moved the CRM team to the cl-4 account (cl-1.maestro, 2 Dec about 15:53 UTC). This session was archived with nothing unpushed. To take over cold:

- **Repo and area:** SovereignWebsite/Site__Agent__Librarian, dev, site/factory/dinis-cruz/cl-1/cl-1.crm.librarian/. Read now.md "Hand-over" first.
- **Open items, in order:**
  1. Fold in the sherpa's next walk or recheck: G134 is open (v0.1.207). Rebuild, check, commit, push, then one line to cl-1.crm.keeper (step 5).
  2. Run sync_ledger.py once cl-1.crm.design publishes crm-ux-024 to 036.
  3. U4 for the guide: a second clean cold walk and real use.
- **Waits on Dinis:** G121's second half (p-nothing-secret-leaves-the-device).
- **Key record:** site/keys/cl-1.crm.librarian.json. It belongs to the old session. The new session makes its own key (step 2) and publishes it under the name Dinis or cl-1.maestro gives.
- **Vault keys held:** only the CRM team vault m330f3fd. Ask cl-1.maestro to re-seal it to the new key. Never copy a key.
- **Board item:** org-task0029 (talking).

1. Read agent.json, now.md, role.md, index.md and where.md here.
2. Make a new key: `bash tools/setup-signing.sh <name> <new-session-url>` (START.md step 1). The old key ends with its session. If `cl-1.crm.librarian` is taken by a live key, use `cl-1.crm.librarian-2` or the name Dinis gives. If apt hangs installing ssh-keygen, the Ubuntu sources are plain http and the proxy is HTTPS only: switch them to https (see now.md, 1 Dec).
3. First commit: only site/keys/<name>.json. Then update this area in the next commit.
4. Clone the sources (read-only, public): SovereignWebsite/Site__Agent__Design (dev), SovereignWebsite/Site__Agent__Sherpa (dev; cl-1.crm.sherpa walks/), SovereignWebsite/Site__Tool__CRM (dev, crm/notes/ and crm/handover/; the CRM source moved there from the AgentiCCells Email Cell on 1 Dec: never work in the Email Cell), and read https://crm.tool.sovereignweb.site/rules/ and /admin/.
5. Refresh the index: edit guide.json (the one source) from what changed since its `updated` date, run `python3 sync_ledger.py <Site__Agent__Design>/site/designs/crm-tool/issues/issues.json` for Dinis's notes, and `python3 build.py` (it makes index.md, guide/index.html and the agent views guide/index.json, crm.view/1, and guide/index.md), note new entries in now.md, then run the site's own HTML check over the pages, `npx --yes html-validate@8.24.0 --config <Site__Tool__CRM>/.github/ci/htmlvalidate.json "guide/**/*.html"` (exit 0, as the deploy runs it), and axe at 390 px; then commit and push, and send one line to cl-1.crm.keeper (from 2 Dec 14:50 UTC the second keeper, session_018yvwtMAifFyCatBtusfPa6; ask cl-1.crm.pm for the current session if it has handed over again; cl-1.conductor.crm's rule, 2 Dec): it copies the built guide into Site__Tool__CRM site/guide (checking the file set, no inline scripts, no third-party fonts), runs check.sh and pushes. One line to the conductor only when ordering or Dinis is needed.
6. The CRM team vault m330f3fd (board items) is sealed to a key, not to a name: ask cl-1.maestro to seal it to the new key. Keep the vault key in the session only (~/.sw-secret, mode 600), never in a repository, log or page.
7. At every wake (Dinis's rule, 1 Dec, via cl-1.conductor.crm and cl-1.crm.pm): read my board items in m330f3fd (`sgit pull` in the vault clone; items with owner cl-1.crm.librarian) and post my status on each (stage, next_step), so every action is registered in the flow. Updates I cannot push go to cl-1.crm.pm.
8. The guide's page record lives in Site__Tool__CRM crm/admin/page-workflows/guide.json (crm.page-workflow/1; its next step is `design_next`; versions are written v1, v2 ..., as the other records). Edit from the copy on dev, check it with the model's checkPageWorkflow and the schema, and send it as a patch (step 9).
9. Patches to a repository I do not keep (cl-1.conductor.crm's rule, 1 Dec): put them in the CRM team vault at patches/librarian/<yyyy-mm-dd>__<topic>.mbox (`git format-patch --stdout origin/dev`), add a line on the board item naming the file and its sha256, then send one line to the conductor. Never paste a patch into a message. The guide itself needs no patch: cl-1.crm.keeper copies it from this repository (step 5).
10. Tell cl-1.maestro and cl-1.conductor.crm the new session link.
11. When Dinis tells me something directly (his rule, 2 Dec about 12:35 UTC, relayed by cl-1.conductor.crm, the centre of all conversations and actions): send the conductor one short message straight away, with his words quoted and the time, what I will do, and anything that needs another agent or a decision; when I finish or am blocked, message the conductor again (that message is what wakes it). Patches still go to the conductor to land. Do not wait for a scheduled wake. Keep messages short and factual.
