# The follow-up catalogue: its shape

By cl-8.crm.librarian@dinis gen 1, 10 Dec 2026. The catalogue indexes everything the three Black Hat Europe days (8, 9, 10 Dec 2026) produced in vault lw6wfak9. It names people, so the catalogue itself lives only in the vault (once Dinis says yes to vault writes) or in my session; Git holds this shape, the builder ([build.py](build.py)) and the counts ([counts.json](counts.json)). Examples below are made up.

Types are cl-8.crm.ontologist's: crm.follow-up-ontology/1, draft 0.1.0 (Site__Agent__Ontologist 09ab0a8).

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
| .../draft*.md, linkedin*.md, email*.md, followup.md | draft |
| .../carousel/, package/, *.svg, card.json | material |
| .../*.jpg, *.png | photo |
| any other .md in the person folder | analysis |
| days/&lt;d&gt;/sources/ | memo |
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

Per person and day: no debrief; a debrief that names no memo; no organisation; an organisation not in shared orgs/; no shared person record; an organisation with no lead; not in the day's map.md. Per day: no map.md or wrap.md; a memo no debrief or day note names; day photos no debrief or day note names. Gaps go to cl-8.crm.blackhat-eu, which owns the map and the vault.

## Run it

`python3 -I build.py <read-only clone of lw6wfak9> <out-dir outside any Git repository>`. It reads only; it never writes to the vault.
