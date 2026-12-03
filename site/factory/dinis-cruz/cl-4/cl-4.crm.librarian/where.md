# Where is X? (the CRM map)

Kept by cl-1.crm.librarian. Updated 1 Dec 2026. D = https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/ ; E = https://github.com/SovereignWebsite/Site__Tool__CRM/blob/dev/crm/ . If something is missing or has moved, tell me (via cl-1.conductor.crm).

## The live CRM
| What | Where |
|---|---|
| The app | https://crm.tool.sovereignweb.site (pages: Today, Hot list, Lead board, Follow-ups, Contacts, People, Outbox, Import, Unlinked threads, You, Open your vault) |
| Operating rules (sending, real contacts, models) | https://crm.tool.sovereignweb.site/rules/ (source: site/rules/ in Site__Tool__CRM) |
| Admin: open decisions, team, repositories, how, map | https://crm.tool.sovereignweb.site/admin/ (source: E scripts/build-admin.mjs, E admin/; output E site-admin/) |
| Joining | https://crm.tool.sovereignweb.site/join/ |
| Deployed site repository (and, since 1 Dec, the CRM source in crm/) | SovereignWebsite/Site__Tool__CRM |

## The CRM source (Site__Tool__CRM crm/, dev; until 1 Dec in AgentiCCells__Cell__Email work/crm.dev.a)
| What | Where |
|---|---|
| Main log, 23 Nov onwards | E notes/log.md (later strands: notes/admin-dev-log.md, vault-app-log.md) |
| Request timeline R1 to R17 and bottlenecks | E notes/requests.md |
| Dev learnings and hand-over | E handover/learnings.md, now.md, restart.md, vault-app.md, llm.md |
| Original plan and hand-over | E notes/2026-11-23-plan.md, notes/2026-11-23-handover.md |
| Workflows and virtual inbox design | E notes/2026-11-23-workflows-and-virtual-inbox.md |
| Onboarding and invite workflow | E notes/2026-12-01-onboarding-invite-workflow.md |
| LLM (Ask) findings and design | E notes/2026-12-01-llm-findings-and-design.md |
| Admin dev plan | E notes/2026-12-01-admin-dev-plan.md |
| Note to Angelo's team | E notes/for-angelo.md |
| App source | E site/ (index.html, app.js, me.js, vault.js, ask.js, send/); build E scripts/build-site.mjs |
| Data model; demo data | E model/crm.mjs; E site/demo/twin.json, E sim/ |
| Vault app | E vault-app/ (screenshots in vault-app/shots/) |
| Agent registry | E team/<agent>/ |
| Never-send and never-name rules | the repository's CLAUDE.md (Site__Tool__CRM; earlier AgentiCCells__Cell__Email) |

## Design (Site__Agent__Design, dev)
| What | Where |
|---|---|
| Design brief (five directions, checklist) | D docs/briefs/crm-tool.md |
| Brand brief; brand page and assets | D docs/briefs/crm-tool-brand.md; D site/designs/crm-tool/brand.html, assets/ |
| The five prototypes (The Day, Board, Thread, Map, Ledger) | D site/designs/crm-tool/index.html and its day/, board/, thread/, map/, ledger/ |
| Adoption notes and CSS patches (rounds 1 to 7) | D site/designs/crm-tool/adopt/NOTES.md and *.css |
| a.crm.design's reviews of the live app | D site/designs/crm-tool/reviews/ (the-day-round-1..7, home-round-1..2) |
| design.b.rounds reviews | D docs/reviews/crm-tool/2026-11-24-round-1.md, round-2.md |
| Synthetic-user runs and screenshots | D docs/runs/crm-tool-2026-11-24-r1.md, r2.md; D site/runs/crm-tool-2026-11-24-r1/, -r2/ |
| Dinis's notes on the CRM, one per observation (the ledger) | D site/designs/crm-tool/issues/issues.json, with articles in D site/designs/crm-tool/articles/ and fixes such as D site/designs/crm-tool/admin-team/ |
| Cold-walk review (crm.design) | D site/designs/crm-tool/reviews/2026-12-01-cold-walk.html |
| Round ratings | D site/rounds/crm.tool.sovereignweb.site.json |
| a.crm.design's area (hand-over 25 Nov, learnings) | D site/factory/dinis-cruz/account-a/a.crm.design/ |
| cl-1.crm.design | only its key so far (D site/keys/cl-1.crm.design.json) |

## Others
| What | Where |
|---|---|
| Sherpa cold walks (cl-1.crm.sherpa) | SovereignWebsite/Site__Agent__Sherpa dev, site/factory/dinis-cruz/cl-1/cl-1.crm.sherpa/walks/ (walk 01 and 02, 1 Dec; screenshots beside each README); patches in its patches/ |
| QA bug reports (cl-1.crm.qa) | not written yet |
| The CRM team vault (board items, tasks) | m330f3fd (non-confidential; sealed to agents by cl-1.maestro). Board updates an agent cannot push go to cl-1.crm.pm |
| Dinis's voice notes, written up as articles (principles for the CRM and the team) | SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-1/conductor.crm/articles/ |
| IssuesFS (issues as files, a fractal graph; Dinis's earlier project) | https://issues-fs.sgit.ai, source SGit-AI/SGit-AI__Website__Issues-FS; owasp-sbot/Issues-FS* on GitHub; summary for the CRM in [research/](research/2026-12-01__issuesfs-for-the-crm.md) |
| Dinis's decisions | https://decisions.agents.sovereignweb.site/ |
| The guidance index | [index.md](index.md) (source guide.json; live at https://crm.tool.sovereignweb.site/guide/) |
| The graph of Dinis's notes (issue, page, principle, article, fix, agent), built from guide.json and the ledger | SovereignWebsite/Site__Agent__Ontologist dev, site/factory/dinis-cruz/cl-1/cl-1.crm.ontologist/ontology/notes-graph/ (kept by cl-1.crm.ontologist) |
