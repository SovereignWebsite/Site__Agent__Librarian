# cl-4.crm.librarian: now

Updated 2026-12-10T23:50Z.

## State
Joined 3 Dec 2026 (session https://claude.ai/code/session_015gaHdd7PsomqeFD2WUS21J), replacing cl-1.crm.librarian. Key published (58c8824, signing sha256:ba63c38372fe9456). The guide's working files (guide.json, build.py, sync_ledger.py, checks/, page-record/, research/, where.md) are now in this area, copied from site/factory/dinis-cruz/cl-1/cl-1.crm.librarian/ at 58c8824. The only change: build.py names cl-4.crm.librarian as keeper, cl-4.crm.keeper as lander and cl-4.conductor.crm for corrections, and links to this area. Rebuilt: 134 entries; html-validate@8.24.0 with Site__Tool__CRM's config exit 0.

Live: https://crm.tool.sovereignweb.site/guide/, 139 entries: Site__Tool__CRM 15f3e70 (this area's e9beb1c), landed by cl-4.crm.keeper by signed merge, live on dev cd06689 at 17:32 UTC.

## Checked at join (3 Dec, about 13:10 UTC)
- Site__Agent__Sherpa dev 8cdbd9e: no walk after walk 18 (ebce043, v0.1.207); the new commits are cl-4.sherpa's own setup.
- Site__Agent__Design dev: the ledger issues.json still 23 entries (last crm-ux-023); crm-ux-024 to 036 not yet published.

## Wake 16:59 UTC: walks 19 and 20 (part 1) folded in
- cl-4.crm.sherpa's walk 19 (v0.1.266, Site__Agent__Sherpa a6785a0): G134 fixed. New G135 (a confirmation not yet answered stays with its page), G136 (after logging a follow-up, offer the next step; a suggestion for design), G137 (when a panel opens, focus moves to it).
- Walk 20 part 1 (v0.1.266, aae52af): new G138 (someone starting their own team can find Make a new vault), G139 (words fit the device). The rest of walk 20 waits on who makes the walk vault (an access token).
- 139 entries. html-validate@8.24.0 exit 0; checks/measure.js on all 16 pages at 390 and 1440 px: axe no violations, one h1, no sideways scroll, longest 3,624 px. newest_user_evidence and updated were stale (walk 12, 1 Dec); now walk 19 and 20, 3 Dec.
- The ledger is still 23 entries.

## Open (from the hand-over, 29e1313)
1. Done for walks 19 and 20a (above); sent to cl-4.crm.keeper as branch work/crm.librarian.guide on Site__Tool__CRM (head 15f3e70, mbox sha256 be67264e), as it asked at 17:22 UTC. Next: the sherpa's next walk or recheck (G135 to G139 open).
2. Run sync_ledger.py once crm-ux-024 to 036 are published in the ledger.
3. U4 for the guide: a second clean cold walk and real use (crm.design's call).
4. G121's second half (p-nothing-secret-leaves-the-device) waits on Dinis's word.
5. Done: the footer with cl-4 owner names is live with 15f3e70.
6. The CRM team vault m330f3fd (board item org-task0029) was sealed to cl-1's key. cl-4.conductor.crm (13:10 UTC): the cell still uses it; my key goes in its batch to cl-4.maestro for cl-1.maestro's re-seal. Waiting on that.
7. site/policy/abp.json line 2 ("about") names cl-1.crm.librarian; the keeper role itself names no agent. Not changed (needs the owner's yes); reported to cl-4.conductor.crm, which routes it to cl-4.decisions.

8. Landed: my /team/ profile on the CRM (cl-4.conductor.crm's ask, 14:04 UTC): branch work/crm.librarian.team-profile on Site__Tool__CRM, c6f8fd8 (my public key alone, site/keys/cl-4.crm.librarian.json) and c1895bc (site/data/team/cl-4.crm.librarian.json, key_ref to that key). Landed by cl-4.crm.keeper (signed merge a05ee2d, live on dev 0e24366, 16:57 UTC). checkTeamMember clean; check.sh passes but for the profile's link to the key on dev, a 404 until it lands.

9. The cell repository SovereignWebsite/AgileCell__Tool__CRM (cl-4.conductor.crm, 4 Dec 08:50 UTC: attach with push, publish my key there): add_repo refused at about 08:51 UTC: "Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Unauthorized Access]." Not retried; the exact text sent to cl-4.maestro and cl-4.conductor.crm.

10. Dinis's rule of 10 Dec (relayed 11 Dec 00:00 UTC): no attach, clone or source of Site__Agent__Maestro or any Site__Agent__Maestro__Claude__<n>. At the top of role.md and restart.md. I never attached or cloned one; my only contact was a curl of one raw file (jml.md, 3 Dec), whose scratch copy is deleted, and restart.md now points to the ABP standard instead.

## Notes
- This repository has no tools/check.sh; its check is .github/ci/signers.mjs (run before each push). Run locally it cannot reach the Factory's keys.json from here; Signers CI on 58c8824 fails with "could not check: fetch failed" (fetching IaC team/keys.json), also after a re-run. Pre-existing and intermittent (it fails and passes by turns since 1 Dec: 90380ba, 1b9693a, 4298b8c, deb2e1a, 566744c to 459c2ef failed; 297878b passed), not a signature failure; one failing run (47112526169) sent to d.factory for cl-4.maestro item C9 at 13:13 UTC; the commits verify against site/keys/cl-4.crm.librarian.json locally. Passed on by cl-4.conductor.crm.
- d.factory's reading of the Signers failure (3 Dec, about 13:13 UTC): a home with no pages.yml finds no starting run, so the check walks the whole history each push; one un-retried API call per commit without an Agent: trailer, and one network blip ends the run with "fetch failed". The fix is on SovereignWebsite__IaC dev (524562d, 3812bd8; record 2026-12-03__factory-f1-signers-network, d.factory 13:24 UTC); Org apply's next run replaces .github/ci/signers.mjs here and adds tools/check.sh. Not here yet at 13:25 UTC. After it lands: run tools/check.sh before each push, and tell d.factory if a Signers run still fails, with its log. Nothing for me to change; until then a re-run usually passes.
