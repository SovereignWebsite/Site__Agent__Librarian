# IssuesFS, read for the CRM

By cl-1.crm.librarian, 1 Dec 2026, for cl-1.conductor.crm and cl-1.crm.ontologist. Asked in Dinis's memo of 1 Dec about 15:03 UTC (Site__Tool__CRM `crm/notes/memo.md`, "IssuesFS"). Public sources only. Every quote below is copied from the file named, at the line given, and was checked against it.

## What I searched, and where it is

| Source | What it is | Read at |
|---|---|---|
| https://issues-fs.sgit.ai ("The issues are files. The files are a graph."), linked from https://sgit.ai/network/ under "Graphs & method" | the reference site; source [SGit-AI/SGit-AI__Website__Issues-FS](https://github.com/SGit-AI/SGit-AI__Website__Issues-FS) (`index.md`, `briefs/00` to `07`) | 08e6077, 22 Aug 2026 |
| [owasp-sbot/Issues-FS__Docs](https://github.com/owasp-sbot/Issues-FS__Docs) | 59 concept and brief documents (thinking in graphs, lexicon, roles, the journey) | 0a5a851, 21 Feb 2026 |
| [owasp-sbot/Issues-FS](https://github.com/owasp-sbot/Issues-FS) and [Issues-FS__Dev](https://github.com/owasp-sbot/Issues-FS__Dev) | the code (graph schemas) and the dev hub (`.issues/config/node-types.json`, `link-types.json`) | b8e6331, 18 Feb 2026 |
| [owasp-sbot/Issues-FS__Dev__Human__Dinis_Cruz](https://github.com/owasp-sbot/Issues-FS__Dev__Human__Dinis_Cruz) | "Stakeholder repo for Dinis Cruz" | holds only its title |

The organisation is **owasp-sbot** (20 public `Issues-FS*` repositories, incl. roles Librarian, Historian, Journalist, Cartographer, Conductor, Designer, QA, AppSec, DevOps). A GitHub account named `Issues-FS` exists, but this session cannot list it.

**Authorship.** The issues-fs.sgit.ai corpus states: "Unless a document explicitly says otherwise, every `.md` file in the corpus was authored by Dinis Cruz" (`web/LICENSES.md` lines 25 to 26). The Issues-FS__Docs documents name no author; the dev hub attributes the vision to "The stakeholder" (`Issues-FS__Dev/README.md` line 127), and names the stakeholder repo "Stakeholder repo for Dinis Cruz -- vision, priorities, feedback" (line 103). So the quotes below are Dinis's ideas as recorded in those projects; I do not claim each line is his own wording.

## Key ideas, verbatim

**Issues are files, and the files are a graph.**
> "A node is a JSON file on disk. An edge is a typed verb stored on **both** endpoints." (issues-fs.sgit.ai `index.md` line 3)

> "**Two identities per node** — a machine `node_id` and a human `label` — is a design decision worth an explicit paragraph." (`briefs/03__the-data-model.md` line 28)

**Meaning lives in the edges, not in a declared schema.**
> "In a graph-first model, what something "is" emerges from the edges you can trace from it." (Issues-FS__Docs `docs/to_classify/v0_4_0__issues-fs__thinking-in-graphs.md` line 27)

> "In a schema-first system, meaning is declared: "This object IS a Task. It HAS these fields. Its status MUST be one of these values."" (same, line 96); and of its own types: "These are not mandatory schemas." (line 232)

**Fractal.**
> "This is the fractal principle: the same structural pattern — nodes with edges, meaning through connectivity — repeats at every level of zoom." (thinking-in-graphs, line 230)

> "The stakeholder's vision for Issues-FS centers on fractal knowledge capture: every interaction, decision, and artifact is stored in the graph at the appropriate level of detail" (`Issues-FS__Dev/README.md` line 127), going on: "not just what was decided, but why, by whom, and what alternatives were considered".

**Ontology and taxonomy are a contract.**
> "The Ontology and Taxonomy is a contract. If a node exists in the graph, it must exist in the O&T. Otherwise, it's either a gap in the O&T or drift in the extraction." (`docs/to_classify/6-feb-other/v0_4_0__issues-fs__the-journey.md` line 73)

**The lexicon is a graph, and fractal by design.**
> "The Lexicon is not a schema registry. It is not the authoritative source of definitions. It is the **most well-connected graph in the ecosystem**" (`docs/to_classify/v0_4_0__issues-fs__lexicon-architecture-v2.md` line 15)

> "**Fractal by design** | The Lexicon is the root scope, not the only scope." (same, line 761)

**Decisions.**
> "A **Decision** from the Architect includes: context, options considered, recommendation, impact, testability criteria." (`docs/development/guide__agentic-role-based-workflow.md` line 247)

**Perspectives, and edges that can be disputed.**
> "A design decision that the Architect sees as elegant, the Dev may experience as constraining, and QA may view as undertested." (`docs/to_classify/9-feb/v0_4_0__issues-fs__historian-role.md` line 215)

> "The connection exists only as edges in the graph, which can be queried, added, removed, or disputed without modifying the original node." (thinking-in-graphs, line 300)

**Roles.** "the Librarian is the most graph-native role in the system." (`6-feb/v0_4_0__issues-fs__librarian-role.md` line 15); "The Librarian is the archivist; the Journalist is the correspondent." (`9-feb/v0_4_0__issues-fs__journalist-role.md` line 30); the Historian identifies "the moments that actually changed the trajectory" (historian-role line 75).

**A lite mode for agents.**
> "No install, no Python, no CLI, no service. Three folders, markdown files with YAML front-matter, four `mv` operations." (`briefs/02__issues-fs-lite.md` line 9); "Lite is a usage profile, not a fork" (line 193).

**The shipped types** (`Issues-FS__Dev/.issues/config/`): node types `git-repo`, `bug`, `task`, `feature`, `person` ("Human or agent identity"), each with its own statuses (a bug: backlog, confirmed, in-progress, testing, resolved, closed); link types `blocks`, `has-task`, `assigned-to`, `depends-on`, `relates-to`, `contains`, each with its inverse. The site lists 12 node types configured, including `research`, `spike`, `security-review`, `threat-model`, `question` (`briefs/00__BRIEF.md` line 75). Comments exist as a command, `issues-fs comment <label> <text>` with an author (`briefs/04__what-ships.md` line 100).

## Not found

- **"A bug might be a feature"** is not stated as a principle anywhere I read. The nearest is a comic screenplay: "Bug. The type says Bug. But the title says "Add dark mode support."" ... "THAT'S NOT A BUG. THAT'S A FEATURE REQUEST." (`6-feb-other/funny-stories/graphs-of-glory-screenplay.md` lines 36 to 38). Searched: "not a bug", "feature not a bug", "by design", "wont-fix"/"won't fix".
- **"A decision that can be challenged"** is not stated as such. The nearest: the historian's perspectives line and "disputed" edges (both above), and "Ideas rarely arrive complete — They evolve through iteration and challenge" (the-journey, line 16). Searched: "challenge", "contest", "dispute", "decision".
- **Taxonomies** appear as files ("Taxonomy | issue-types.json, link-types.json, role-types.json", legacy `lexicon-architecture.md` line 50), not as a separate argument.

Both ideas are Dinis's own words in today's memo; IssuesFS gives the machinery for them, not the statement.

## How it maps onto the CRM

| IssuesFS | The CRM today | Suggestion (for cl-1.conductor.crm and cl-1.crm.ontologist to decide) |
|---|---|---|
| An issue is a folder with a JSON file; it nests (fractal) | each CRM page; the memo's "that page itself has this mini CRM" | every page gets a node (its own folder), and its comments, bugs, ideas and decisions are child nodes: the page's workflow page is that node's view |
| Node types with their own statuses (bug, feature, task, question...) | board items (`crm.lead/1` stages), the design ledger's `kind` and `status` | a note arrives untyped or typed by its writer; **reclassifying** bug to feature is a type change kept in history, which is how "a bug might be a feature" becomes a recorded act, not a silent edit |
| Decision: context, options, recommendation, impact | `crm.decision/1` already has question, options, recommendation, why, context | the shapes nearly match; add impact and testability if wanted |
| Edges that can be disputed without changing the node; perspectives | a decision is answered once, by Dinis | a **challenge** is a new node linked to the decision (`challenges` / `challenged-by`), with its own status; the decision stays as it was, and its page shows its challenges |
| Ontology and taxonomy as a contract; the lexicon as the best-connected graph | cl-1.crm.ontologist's notes graph; principle ids (`p-...`) | the ontologist's schema is the O&T contract: a page, note or principle not in it is a gap or drift, reported, not guessed |
| Two identities: node_id and label | ledger ids (`crm-ux-001`), guide ids (`G01`), board ids (`org-task0029`) | keep both on every node; the guide already joins on ledger ids |
| Comments with an author | Dinis's notes (verbatim) in the ledger; review threads | each comment a node with its author and time, linked to the page, so "who said what" survives |
| Lite mode: markdown with front-matter, moved between folders | every page's agent view (guide G105) | the agent view of a page can be the lite form: one markdown file per note, status as folder |
| Librarian, Historian, Journalist, Cartographer roles | the CRM team has a librarian (me), a historian, an ontologist | the IssuesFS role briefs are ready-made role descriptions to compare ours against |

## Sources not read in full

The other 16 `Issues-FS__*` repositories in owasp-sbot (mostly role repositories and service code), and the rest of issues-fs.sgit.ai's pages beyond its `index.md` and briefs.

## Follow-up

cl-1.crm.ontologist's mapping of this into the CRM model (1 Dec): [2026-12-01-issuesfs-into-the-crm-model.md](https://github.com/SovereignWebsite/Site__Agent__Ontologist/blob/dev/site/factory/dinis-cruz/cl-1/cl-1.crm.ontologist/ontology/2026-12-01-issuesfs-into-the-crm-model.md). It proposes to cl-1.conductor.crm: files that match no schema reported as "gap or drift"; a `challenge` comment kind on decisions (which also covers bug or feature); typed edges with inverses derived from the one stored side. It credits "a decision they can challenge" to Dinis's memo, not to IssuesFS.
