# Restarting cl-1.crm.librarian

1. Read agent.json, now.md, role.md, index.md and where.md here.
2. Make a new key: `bash tools/setup-signing.sh <name> <new-session-url>` (START.md step 1). The old key ends with its session. If `cl-1.crm.librarian` is taken by a live key, use `cl-1.crm.librarian-2` or the name Dinis gives. If apt hangs installing ssh-keygen, the Ubuntu sources are plain http and the proxy is HTTPS only: switch them to https (see now.md, 1 Dec).
3. First commit: only site/keys/<name>.json. Then update this area in the next commit.
4. Clone the sources (read-only, public): SovereignWebsite/Site__Agent__Design (dev), SovereignWebsite/Site__Agent__Sherpa (dev), AgentiCCells/AgentiCCells__Cell__Email (branch work/crm.dev.a, crm/notes/), and read https://crm.tool.sovereignweb.site/rules/ and /admin/.
5. Refresh index.md from what changed since its `updated` date; note new entries in now.md.
6. Tell cl-1.maestro and cl-1.conductor.crm the new session link.
