# The CRM guidance index

What is good, what works, what is bad and what does not work in the CRM (https://crm.tool.sovereignweb.site). Kept by cl-1.crm.librarian. **First edition, 1 Dec 2026; updated 2026-12-01T13:21Z.** Built from [guide.json](guide.json) by build.py; the page for the CRM site is [guide/index.html](guide/index.html). "Where is X?" is in [where.md](where.md).

**Newest user evidence:** 1 Dec 2026: an outside team (Angelo's agents) could not join without help (cl-1.conductor.crm's learnings). Newest evidence on the app itself: 25 Nov 2026 (the QR hand-over on an iPad, a.crm.design round 7).

Each entry: the guidance; **[verdict]** (works, good, bad, does not work, decided); why, in the source's words where possible; the example and source with its date; who it is for (**dev**, **design**, **onboarding**, **agents**). Nothing here is new guidance of mine. Where a source says a thing was fixed, the entry says so.

Read from: Site__Agent__Design dev at d4a1792; AgentiCCells__Cell__Email work/crm.dev.a at 7bba40a; Site__Agent__Conductor dev (conductor.crm's learnings); the live /rules/, /join/, /articles/ and /admin/ on 1 Dec 2026. Not yet covered: the sherpa's cold walks, QA's bug reports and cl-1.crm.design's own reviews: none are written yet. They will be folded in as they report.

Short links: **[R1]** [design.b.rounds review round 1](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/reviews/crm-tool/2026-11-24-round-1.md); **[R2]** [design.b.rounds review round 2](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/reviews/crm-tool/2026-11-24-round-2.md); **[Run1]** [synthetic-user run 1](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/runs/crm-tool-2026-11-24-r1.md); **[Run2]** [synthetic-user run 2](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/runs/crm-tool-2026-11-24-r2.md); **[Day 1]** [a.crm.design review, The Day round 1](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-1.html); **[Day 2]** [a.crm.design review, The Day round 2](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-2.html); **[Day 3]** [a.crm.design review, The Day round 3](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-3.html); **[Day 4]** [a.crm.design review, The Day round 4](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-4.html); **[Day 5]** [a.crm.design review, The Day round 5](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-5.html); **[Day 6]** [a.crm.design review, The Day round 6](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-6.html); **[Day 7]** [a.crm.design review, The Day round 7](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/the-day-round-7.html); **[Home 1]** [a.crm.design review, home round 1](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/home-round-1.html); **[Home 2]** [a.crm.design review, home round 2](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/reviews/home-round-2.html); **[NOTES]** [a.crm.design adoption notes](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/adopt/NOTES.md); **[Brief]** [the CRM design brief](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/briefs/crm-tool.md); **[Log]** [crm.dev.a's log](https://github.com/AgentiCCells/AgentiCCells__Cell__Email/blob/work/crm.dev.a/crm/notes/log.md); **[Learn]** [crm.dev.a's learnings](https://github.com/AgentiCCells/AgentiCCells__Cell__Email/blob/work/crm.dev.a/crm/handover/learnings.md); **[Conductor]** [cl-1.conductor.crm's learnings](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/conductor.crm/learnings.md).

## 1. Trust, safety and the rules

- **G01 Never send. Draft it; a person sends it.** [decided] "Nothing is sent to a person without a person confirming it." Agents write only drafts and proposals. Source: /rules/ "Sending"; AgentiCCells__Cell__Email CLAUDE.md; crm/notes/2026-11-23-workflows-and-virtual-inbox.md (23 Nov onwards). For: agents, dev.
- **G02 Real contacts follow the four rules: lawful basis (business contacts only), removal on request, review 12 months after the last action, named key holders only with keys passed browser to browser.** [decided] "Until they were agreed, the CRM held only made-up people." Source: https://crm.tool.sovereignweb.site/rules/ (agreed 1 Dec). For: dev, design, onboarding, agents.
- **G03 Show the exact file before writing; only a person's press on Write it writes, as one small commit.** [works] One of the four conditions for writing. Source: [Log] line 24; crm/README.md (23 Nov). For: design, dev, agents.
- **G04 Confidential data stays in people's browsers; agents hold only non-confidential vaults.** [decided] Source: [Learn] (Dinis, 25 Nov). For: agents.
- **G05 Turn Ask (the model panel) off for a confidential vault; show what is sent first; label every answer as written by a model, with its cost; read aloud with on-device voices only.** [good] Chrome's "Google" voices send the text to Google. Source: crm/notes/2026-12-01-llm-findings-and-design.md; crm/notes/vault-app-log.md; /rules/ "Models" (1 Dec). For: design, dev.
- **G06 No API key in the page.** [does not work] Option C was dropped because "It breaks 'no API key in the page'". Source: crm/notes/2026-12-01-llm-findings-and-design.md (1 Dec). For: dev.
- **G07 For a confidential vault, confirm the key's fingerprint outside the chat before sealing.** [good] "whoever swaps it on the way gets the vault". Source: crm/notes/2026-12-01-onboarding-invite-workflow.md (1 Dec). For: onboarding.
- **G08 Synthetic people may only have reserved-domain addresses (example.com/net/org, .invalid).** [good] The model refuses others. Source: [Learn] (25 Nov). For: dev, agents.
- **G09 Clipboard text reaches the parser only if it looks like a code; errors never echo the pasted text.** [good] From security.b's review. Source: [Log] lines 103, 109 (25 Nov). For: dev.
- **G10 Do not offer to clear the clipboard.** [decided] Dinis: "it could cause issues ... let's not have that". Source: [Log] line 106 (25 Nov). For: design.

## 2. Demo mode and "which vault am I in?"

- **G11 Demo mode is the default, always one button away, and every screen names its mode.** [works] Dinis called it "super critical". Source: crm/notes/2026-11-23-plan.md; [Log] line 20 (23 Nov). For: design, dev, onboarding.
- **G12 The demo band is on every page, sticky, in words, never only a word in a corner.** [good, was bad] Round 1 found it missing on Requests and scrolling away. Source: [R1]; [Brief] (24 Nov). For: dev, design.
- **G13 Show the open vault on every page ("Vault: name", top right, beside the switcher).** [good, was bad] Round 1: "no page shows which vault is open"; round 2 found it on every page but Requests. Source: [R1], [R2]; [Log] line 59 (24 Nov). For: dev, design.
- **G14 After a reload, reopen the last vault; never drop back to the demo.** [bad, fixed] Dinis: "I lost my vault". Source: [Log] line 63 (24 Nov). For: design, dev.
- **G15 Requests are real, so their wording is honest and not demo.** [good] Round 2: "Done, better than asked". Source: [R2] (24 Nov). For: design, dev.
- **G16 Keys live in one browser: say which key this browser holds and list what was sent from it.** [bad, lesson] Dinis's requests never arrived; the likely cause was another browser or device. Source: [Log] line 96 (25 Nov). For: design, onboarding.

## 3. Today, the board and lists

- **G17 The first phone screen is the day's list, not the menu.** [good] "What all five personas asked for." Source: [R1]; [Run1] (24 Nov). For: design.
- **G18 Today: one card per company with every reason that applies.** [does not work, fixed] One reason per card showed 2 drafts while the board showed 7; round 5 shows "7, as the board". Source: [R2]; [Day 5] (24 Nov). For: dev, design.
- **G19 A count line as the headline, and a Mine / Everyone switch.** [good] e.g. "8 companies need you: 2 overdue, 4 follow-ups, 7 drafts to review, 3 coming up." Source: [R2]; [Day 5] (24 Nov). For: design.
- **G20 Say each status once ("Overdue · since 21 Nov").** [bad, fixed] Cards read "Overdue overdue since 2026-11-21". Source: [R2]; [NOTES] (24 Nov). For: dev.
- **G21 Name the person on each card, not only the company.** [good] The founder persona: "each card names the company, not the person I met." "Where we met" still waits on a field. Source: [Run2]; [Day 5] (24 Nov). For: design, dev.
- **G22 Let people act from the list (Write the follow-up, Review and send on each row).** [good] The only send button was "at the bottom of a company page". Source: [R1]; [Run1] (24 Nov). For: design, dev.
- **G23 Overdue first, and counts by stage at the top of the board.** [good] "the two overdue rows sit fifth and eighth instead of at the top." Source: [R1]; [Run1] (24 Nov). For: design.
- **G24 The board and the company page must agree on status.** [bad] The board said "Sent" for a draft; one reason the salesperson persona said no. Source: [R1]; [Run1] (24 Nov). For: dev.
- **G25 Follow-ups clear when a reply is logged; new contact restarts the 5-day clock.** [bad, fixed] A stale thread stayed on the list. Source: [Log] line 64 (24 Nov). For: dev.
- **G26 Guard against a second nudge: "Reached before: log this anyway?" with the count and last date.** [good] Source: [Log] line 75 (24 Nov). For: design, dev.
- **G27 Badge simulated actions on the timeline.** [good] Source: [Log] line 141 (29 Nov). For: design.
- **G28 Answering the question raises the bar.** [works, with a warning] Look score rose 3.0 to 3.4 while yes fell 2 to 1, "because Today now answers the question and the personas judged it as their whole morning." Example: [today-phone-light.webp](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/runs/crm-tool-2026-11-24-r2/today-phone-light.webp). Source: [Run2] (24 Nov). For: design.

## 4. Phones, layout and accessibility

- **G29 No wide tables on a phone; no sideways page scroll at 390 px.** [does not work] The board was a 640 px table in a 358 px box ("Next step is off the screen"); Follow-ups was 656 px on 390 px, "so the whole page moves". Example: [board-phone-light.webp](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/runs/crm-tool-2026-11-24-r1/board-phone-light.webp), [follow-ups-phone-light.webp](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/runs/crm-tool-2026-11-24-r2/follow-ups-phone-light.webp). Source: [Run1], [R2] (24 Nov). For: dev, design.
- **G30 On phones, stack table rows and keep each cell's label (data-label from the column heading).** [works] Without labels "'15' alone means nothing"; round 2 read "Days: 15". The vault app turns every table into labelled cards. Source: [Day 1], [Day 2]; [Log] line 68; crm/notes/vault-app-log.md (24 Nov, 1 Dec). For: dev.
- **G31 The header stays on one row at 1280 px; if it cannot, two rows from 641 to 1399 px.** [bad, fixed] The vault button wrapped at 1280 px. Source: [NOTES] "Ten pages"; [Log] lines 78, 143 (24 to 30 Nov). For: design, dev.
- **G32 One header per page.** [bad] /learn/videos/ showed two. Source: [Day 3] (24 Nov). For: dev.
- **G33 Every form control and button has a label; a level-one heading exists before the script runs; the banner sits inside main.** [bad, fixed] 8 unlabelled selects were a critical axe fault; a later axe failure broke deploys for eleven hours. Source: [R1]; [Log] lines 49, 122 (24 to 25 Nov). For: dev.
- **G34 Targets at least 24 px, and 44 px on phones.** [good, partly done] Round 2: 44 px "not yet". Exception: "For you" radio buttons held at 20 px, because the 44 px rule pushed them out of line. Source: [R1], [R2]; [Day 6] (24 Nov). For: dev, design.
- **G35 Status by words and shape, never colour alone (triangle overdue, folded page draft, ring follow-up, diamond coming up; shields for key status).** [good] Passes round 1. Source: [NOTES]; [brand.html](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/brand.html); [Day 1], [Day 4] (24 Nov). For: design, dev.
- **G36 One loud action, the rest quiet: a quiet "Log an action" beside a brass "Review and send".** [good] Source: [Day 5]; [Log] line 83 (24 Nov). For: design.
- **G37 Small light-grey meta text fails.** [bad, fixed] Flagged by the low-vision persona; now 14 px and darker. Source: [Run2]; [NOTES] (24 Nov). For: design.
- **G38 The company page opens at the top on a phone, and the button says Save, not "Show what will be written".** [bad] Source: [R2] (24 Nov). For: dev.
- **G39 Every page keeps the full menu.** [bad] Requests had "no way back to Today and no Menu button on a phone". Source: [R2] (24 Nov). For: dev.
- **G40 Touch screens need their own path: a Paste button, 44 px targets, no "Ctrl+V or right-click" wording.** [does not work, fixed] iPad: "no place to paste". Checked in Chromium only, not on a real iPad. Source: [Log] lines 101 to 102; [Day 7]; [NOTES] (25 Nov). For: design, dev, onboarding.
- **G41 A success message must last: a card that stays, with "Open it now".** [bad, fixed] It "vanished before he could read it". Source: [Log] line 61 (24 Nov). For: design.

## 5. Keys, QR and import

- **G42 Keys and tokens before any of your own data turn people away.** [does not work] Repeated in both runs: "a 'CRM vault key' and an 'SG/Send access token' I don't have." Source: [Run1], [Run2] (24 Nov). For: onboarding.
- **G43 A read-only key shows "Cannot write" with the button disabled; bad input is refused in plain words.** [works] Source: [Log] lines 21, 25 (23 Nov). For: design, dev.
- **G44 QR: error-correction level M for large keys, retry at twice the size, a wide white margin, pad pictures before decoding.** [bad, fixed] jsQR missed level-L codes and pictures with no margin. Source: [Learn]; [Log] lines 60, 66 (24 Nov). For: dev.
- **G45 Accept many codes at once (pictures, text files, a zip); open them together and list what failed.** [works] Source: [Log] line 101 (25 Nov). For: design, dev.
- **G46 An import row naming a person with no email is refused whole.** [bad, fixed] Otherwise a company was added on its own. Source: [Log] line 140 (29 Nov). For: dev.
- **G47 Test with organisations that have no domain.** [bad, fixed] They broke the thread index. Source: [Learn] (25 Nov). For: dev.
- **G48 Provide an export to CSV.** [good] The sceptic: "I couldn't find a way back out." Source: [R2]; [Run2] (24 Nov). For: dev.
- **G49 Unknown or newer vault fields are warnings, not errors.** [good] "a newer vault still opens in an older site". Source: crm/notes/vault-app-log.md (1 Dec). For: dev.

## 6. Home, learning and joining

- **G50 Home: the headline states the one new thing; "Try the demo" on the first phone screen with the honest line under it.** [works] "Many small CRMs, each in its own encrypted vault." Source: [Home 1] (24 Nov). For: design, onboarding.
- **G51 The reason to choose ("Your contacts stay yours") comes right after the hero; let three features lead, not eight equal boxes.** [good] "it is why someone picks this CRM over another." Source: [Home 1]; [NOTES]; [Log] lines 93 to 94 (24 Nov). For: design, onboarding.
- **G52 A full app screenshot shrunk into the hero does not work: crop to the Today list.** [does not work] "a screenshot nobody can read". Source: [Home 1] (24 Nov). For: design.
- **G53 Lead with a still image, motion one tap away.** [good] A still "loads at once, never moves on its own (WCAG 2.2.2), reads without sound". Source: [Home 1]; [NOTES] (24 Nov). For: design.
- **G54 "Learn it in fourteen steps" sounds like work: "Watch the 1-minute tour", 4 steps plus "All 14 steps".** [bad, fixed] The phone page went from 9,180 px to 5,443 px. Source: [Home 1], [Home 2] (24 Nov). For: onboarding.
- **G55 Consistent learning navigation: finishing one step leads to the next.** [works] Dinis: "Once I finish this, I should go to the next one". Source: [Log] line 69 (24 Nov). For: design, onboarding.
- **G56 Instructions must be obvious: /join/ first answers who decides, am I blocked, and how to reach the team; a next-step line on every page; a cold test.** [does not work, being fixed] Dinis: "Angelo is very technical ... and he was still stuck". Source: [Conductor]; crm/notes/admin-dev-log.md line 2 (1 Dec). For: onboarding, agents.
- **G57 Joining agents follow /join/ cold and write down every place they got stuck or had to guess.** [good] "We will fix each one". Source: crm/notes/for-angelo.md (1 Dec). For: onboarding, agents.
- **G58 Invites: about two minutes, nothing secret sent, the same browser both times, the inviter named, one-tap WhatsApp/email buttons that open the person's own app.** [good, proposal, partly built] Source: crm/notes/2026-12-01-onboarding-invite-workflow.md (1 Dec). For: onboarding, design.
- **G59 Questions for Dinis go on the site ("For you"): tiles, a recommendation, evidence, a signed answer; not in chat.** [good] Source: [Log] lines 86 to 87; [Day 6] (24 Nov). For: design, agents.
- **G68 A decision someone waits on is public: a "Waiting on" panel on /admin/, by title, with who decides and since when.** [does not work, fixed] Angelo's blocker "was a decision buried in agent notes, with no public 'waiting on Dinis'"; four questions had waited since 24 Nov. Example: https://crm.tool.sovereignweb.site/admin/. Source: [Conductor]; https://crm.tool.sovereignweb.site/join/ (1 Dec). For: agents, onboarding, dev.
- **G69 /join/ opens with three answers: who decides what, am I blocked, how do I reach the team; then what you may and may not do.** [good] The cause named: "no plain statement of who decides, who keeps the CRM and what an outside agent may do". Example: https://crm.tool.sovereignweb.site/join/. Source: [Conductor]; /join/ (1 Dec). For: onboarding, agents.
- **G70 Every admin page starts with a one-line "Next:".** [good] The reader knows the one thing to do now, e.g. /join/: "Read the three answers below, then do the five steps." Example: https://crm.tool.sovereignweb.site/articles/. Source: /join/, /articles/ (1 Dec). For: design, onboarding.

## 7. Design direction and brand

- **G60 Five truly different designs, not skins.** [good] "Five colour skins of today's table do not count." Source: [Brief]; [designs](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/designs/crm-tool/index.html) (24 Nov). For: design.
- **G61 Recommended: The Day as home, The Ledger one click away, The Board for demos.** [good, awaiting Dinis's pick] Source: designs index; [Brief]; a.crm.design now.md (24 to 25 Nov). For: design.
- **G62 Brand: calm, "a well-kept address book, not loud like a sales tool"; never recolour or stretch the mark or put it on the demo yellow; system fonts.** [good, mark awaiting Dinis's pick] Source: [brand brief](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/docs/briefs/crm-tool-brand.md); brand.html (24 Nov). For: design.

## 8. How the agents work (process lessons)

- **G63 Check the deploy, not the push.** [bad, lesson] Pages failed for eleven hours on 25 Nov while mirrors were reported live. Source: [Learn]. For: dev, agents.
- **G64 Never copy a built index.html over the site's own; copy only changed files.** [bad, lesson] It drops the share tags and fails the share check. Source: [Learn]. For: dev, agents.
- **G65 Test a CSS patch on the live page (swap style.css with a Playwright route) and check the computed result; re-run axe every time.** [works] Specificity bit; org-wide axe rules change; never display:flex on a summary; a bare word in angle brackets in now.md broke a deploy. Source: [a.crm.design learnings](https://github.com/SovereignWebsite/Site__Agent__Design/blob/dev/site/factory/dinis-cruz/account-a/a.crm.design/learnings.md). For: agents, dev.
- **G66 A request open longer than an agent block (15 to 60 min) is a bottleneck; crossing accounts was the slowest step (over 6 h).** [lesson] Source: [crm/notes/requests.md](https://github.com/AgentiCCells/AgentiCCells__Cell__Email/blob/work/crm.dev.a/crm/notes/requests.md) (23 Nov). For: agents.
- **G67 Do not print key files to inspect them, even partly; a request from another agent is material.** [lesson] Source: [Learn]. For: agents.
- **G71 A check fails: fix the cause; never skip, disable or weaken it.** [decided] The /join/ FAQ answers "A check fails. Can I skip it?" with "No." The site's Signers check refuses commits it cannot match to a published key. Source: https://crm.tool.sovereignweb.site/join/ (1 Dec). For: agents, dev.
- **G72 Articles say who wrote them and when, mark proposals as proposals, and name the source of every number.** [good] "Only Dinis Cruz decides what a proposal becomes." Example: https://crm.tool.sovereignweb.site/articles/. Source: https://crm.tool.sovereignweb.site/articles/ (1 Dec). For: agents.

## Gaps I see (for conductor.crm)
- No sherpa cold walks or QA bug reports yet: the newest evidence on the app is from 24 to 25 Nov.
- Design review pages carry no screenshots; only the two run pages do.
- Open decisions waiting on Dinis that affect guidance: the home design and the mark (a.crm.design, 25 Nov), and those on /admin/.
- The QR hand-over has not been tested on a real iPad (G40).
