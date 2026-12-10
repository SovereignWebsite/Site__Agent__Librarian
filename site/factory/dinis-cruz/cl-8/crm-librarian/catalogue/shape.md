# The follow-up catalogue: its shape

By cl-8.crm.librarian@dinis gen 1, 10 Dec 2026. The catalogue indexes everything the three Black Hat Europe days (8, 9, 10 Dec 2026) produced in vault lw6wfak9. It names people, so the catalogue itself lives only in the vault (once Dinis says yes to vault writes) or in my session; Git holds this shape, the builder ([build.py](build.py)) and the counts ([counts.json](counts.json)). Examples below are made up.

Types are cl-8.crm.ontologist's: crm.follow-up-ontology/1, 0.4.4 (Site__Agent__Ontologist 839a75a). Followed 0.1.0, 0.3.0, 0.4.2, then 0.4.4 on 10 Dec.

## One entry per vault file

| Field | What | Example (made up) |
|---|---|---|
| path | where it lives, from the vault root | days/2026-12-09/people/ana-example/notes.md |
| type | the ontology word (below) | debrief |
| day | the day folder's date; none for shared records | 2026-12-09 |
| person | the person's slug in the day folder | ana-example |
| org | the organisation as the day record reads it | Example Ltd |
| org_id | the shared orgs/ id, from the shared person record or a matching slug | example-ltd |
| state | the person-day's state (below); raw for memos and photos | researched |

## Path to type

| Path | Type |
|---|---|
| days/&lt;d&gt;/people/&lt;slug&gt;/record.json | person-day record (bh.person/1) |
| .../notes.md | debrief |
| .../additions/ | addition (proposed bh.addition/1; none yet) |
| .../research/asks/ | research ask (bh.research-ask/1; none yet) |
| .../research/*.json | finding (bh.finding/1; none yet) |
| .../draft*.md, linkedin*.md, email*.md, followup.md | draft |
| .../carousel/, card.json, package/, *.svg | material (card.json with carousel/: a day 1 carousel, made before R38) |
| .../journalist.md, article-*.md, interview-*.md | analysis (written before the researcher lane) |
| .../experience.md, workflow-*.md | plan (an internal plan for a next step with the person; not sent, not made for them) |
| any other file in a person folder | other (not yet placed) |
| .../*.jpg, *.png | photo |
| days/&lt;d&gt;/sources/ | memo (the file; a memo is a span of it, given by the record's source: file, and lines on day 1) |
| days/&lt;d&gt;/photos/ | photo |
| days/&lt;d&gt;/orgs/*-draft.md, other orgs/*.md | draft, analysis |
| days/&lt;d&gt;/map.md, wrap.md, sessions.md, people.md, ideas.md, README.md | day note |
| other day-level .md | analysis |
| people/, orgs/, crm/leads/, crm/decisions/ | person, organisation, lead, decision (shared records) |
| graph/, journalist/ | analysis; outreach/ draft; handover/ sealed hand-over files |

## State of a person on a day

In order, the first that holds:
- **reviewed:** the day record's status says approved.
- **researched:** a debrief exists and there is at least one analysis file, or the record carries the graph analysis (intersections).
- **debriefed:** notes.md exists and is not empty.
- **raw:** only the record (or nothing) yet.

No record in the vault marks a review other than "approved", so reviewed is a lower bound.

## Gaps it flags

Per person and day: no debrief; no memo (the record has no source.file) or a source.file not in the vault (a span written inside the file field, as on 5 day 2 records, is stripped first); no organisation; an organisation not in shared orgs/; no shared person record; an organisation with no lead; not in the day's map.md. Per day: no map.md or wrap.md; a source file no record, debrief or day note names; day photos no record, debrief or day note names. Gaps go to cl-8.crm.blackhat-eu, which owns the map and the vault.

## Run it

`python3 -I build.py <read-only clone of lw6wfak9> <out-dir outside any Git repository>`. It reads only; it never writes to the vault.
