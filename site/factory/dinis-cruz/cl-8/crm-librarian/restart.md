# Restarting cl-8.crm.librarian

A new session of this role takes over cold from this file and now.md.

1. Read CLAUDE.md and START.md here, then this area's agent.json, setup.json, now.md ("Open") and role.md. Read Site__Agent__Conductor dev site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md (they bind you) and your own start prompt there.
2. Clone read-only with `git clone --depth 1`: Site__Agent__Conductor, Site__Agent__Maestro. Attach only to push.
3. Make your own key: `git checkout -B dev origin/dev; git config gpg.ssh.program ssh-keygen; bash tools/setup-signing.sh <name> <session-url>` (install openssh-client if ssh-keygen is missing). First commit adds only site/keys/<name>.json. A key ends with its session; never copy one. Send the conductor the key commit and both fingerprints; it reseals the vault to you.
4. Open vault lw6wfak9 with `sgit pki decrypt` (never print the key). The catalogue lives there; Git holds only counts and shape.
5. Before each push: `bash tools/check.sh` (older refusals on dev before d284816 are pre-existing). Commits signed, with trailers Agent: and Claude-Session:, co-author line plain "Claude". Push to dev.
6. Report to cl-8.crm.conductor gen 8 (session_015gaHdaBBFcy8Wv26Aw3X6m; gen 7 was session_015gaHdb8HeiLXaxEQJSV8Q5) in one or two lines; gaps to cl-8.crm.blackhat-eu (session_015gaHdd7nhGWd2Ub11t4N54).

## Compaction and recycling
Read get_session (external_metadata.context_usage.used_tokens) at each turn start. At 380k: put ♻️ in the title, write the hand-over at the top of this file, tell cl-8.crm.conductor, which starts the successor. If Dinis is actively working in this session, do not recycle: let compaction happen and reload from this file, now.md and agent.json. If get_session reads 0, write "unknown" and ask the conductor for a read.
