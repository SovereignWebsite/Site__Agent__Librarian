# Restarting cl-8.crm.librarian

A new session of this role takes over cold from this file and now.md.

1. Read CLAUDE.md and START.md here, then this area's agent.json, setup.json, now.md ("Open") and role.md. Read Site__Agent__Conductor dev site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md (they bind you) and your own start prompt there.
2. Clone read-only with `git clone --depth 1`: Site__Agent__Conductor, Site__Agent__Maestro. Attach only to push.
3. Make your own key: `git checkout -B dev origin/dev; git config gpg.ssh.program ssh-keygen; bash tools/setup-signing.sh <name> <session-url>` (install openssh-client if ssh-keygen is missing). First commit adds only site/keys/<name>.json. A key ends with its session; never copy one. Send the conductor the key commit and both fingerprints; it reseals the vault to you.
4. Open vault lw6wfak9 with `sgit pki decrypt` (never print the key). The catalogue lives there; Git holds only counts and shape.
5. Before each push: `bash tools/check.sh` (older refusals on dev before d284816 are pre-existing). Commits signed, with trailers Agent: and Claude-Session:, co-author line plain "Claude". Push to dev.
6. Report to cl-8.crm.conductor gen 8 (session_015gaHdaBBFcy8Wv26Aw3X6m; gen 7 was session_015gaHdb8HeiLXaxEQJSV8Q5) in one or two lines; gaps to cl-8.crm.blackhat-eu (session_015gaHdd7nhGWd2Ub11t4N54).

## Compaction and recycling (updated 2026-12-11T10:46Z)
- **Recycle at 600k, not before** (Dinis Cruz, 11 Dec 2026 10:44:10 UTC, event fcfe734a; Site__Agent__Maestro CLAUDE.md e2afb83): no new generation of me (♻️, hand-over at the top of this file, tell cl-8.crm.conductor, which starts the successor) before 600k context_usage, as long as compaction has not happened. Supersedes 380k. If Dinis is actively working in this session, compact rather than recycle.
- Read get_session (external_metadata.context_usage.used_tokens) at each turn start; if it reads 0, write "unknown" and ask the conductor for a read.
- **Compact hook:** this home has no SessionStart "compact" hook yet. Root files (.claude/settings.json, tools/after-compact.sh) are infra's alone (Dinis, 10 Dec 18:52:57 UTC; cl-8.decisions record 2026-12-10__infra-keeps-root-files, Site__Agent__Decisions a916162), so I do not write them; asked of cl-8.infra through the conductor.
- **Reload by hand after a compaction (until the hook exists):** read, in order, this file, now.md ("State", "Open", "Licence conditions"), agent.json (waiting_on), setup.json (parent, vaults_held, budget), role.md (Never), then CLAUDE.md here and Site__Agent__Conductor site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md. Check the title matches now.md's state. The vault clone is not kept (key-policy rule 8): reopen it only for a task.
