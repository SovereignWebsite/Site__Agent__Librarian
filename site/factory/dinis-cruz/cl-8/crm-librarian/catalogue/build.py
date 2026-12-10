#!/usr/bin/env python3
"""Build the follow-up catalogue from a local read-only clone of the Black Hat Europe vault.

  python3 build.py <vault-clone> <out-dir>

Writes to <out-dir> (never inside a Git repository):
  catalogue.json  every item: path, type, day, person, org, state  (names people: vault or session only)
  gaps.json       what is missing, per person and per day        (names people: vault or session only)
  counts.json     counts only, no names                           (the one file that may go in Git)

Types are cl-8.crm.ontologist's (crm.follow-up-ontology/1, 0.4.4). The rules that turn a path into a
type and a person folder into a state are in shape.md next to this file. No network, no writes to the vault.
"""
import json, os, re, sys, collections

VAULT, OUT = sys.argv[1], sys.argv[2]
DAY = re.compile(r'^days/(\d{4}-\d{2}-\d{2})/')
STATES = ['raw', 'debriefed', 'researched', 'reviewed']

def load(p):
    try:
        return json.load(open(os.path.join(VAULT, p)))
    except Exception:
        return None

def files():
    for root, dirs, fs in os.walk(VAULT):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for f in fs:
            if not f.startswith('.'):
                yield os.path.relpath(os.path.join(root, f), VAULT)

DRAFT = re.compile(r'^(draft[^/]*|linkedin[^/]*|email[^/]*|followup)\.md$')
ANALYSIS = re.compile(r'^(journalist|article-[^/]*|interview-[^/]*)\.md$')
MATERIAL_DIRS = ('carousel/', 'package/')

def person_item_type(rest):
    """rest: the path inside days/<date>/people/<slug>/"""
    base = rest.split('/')[-1]
    if rest == 'record.json': return 'person-day record'
    if rest == 'notes.md': return 'debrief'
    if rest.startswith('additions/'): return 'addition'
    if rest.startswith('research/asks/'): return 'research ask'
    if rest.startswith('research/') and base.endswith('.json'): return 'finding'
    if rest.startswith('research/'): return 'analysis'
    if rest.startswith(MATERIAL_DIRS) or base.endswith('.svg') or base == 'card.json': return 'material'
    if base.endswith(('.jpg', '.jpeg', '.png')): return 'photo'
    if DRAFT.match(base): return 'draft'
    if ANALYSIS.match(base): return 'analysis'
    if base == 'experience.md' or re.match(r'^workflow-[^/]*\.md$', base): return 'plan'
    return 'other'

def day_item_type(rest):
    if rest.startswith('sources/'): return 'memo'
    if rest.startswith('photos/'): return 'photo'
    if rest.startswith('orgs/'): return 'draft' if rest.endswith('-draft.md') else 'analysis'
    if rest in ('map.md', 'wrap.md', 'sessions.md', 'people.md', 'README.md', 'ideas.md'): return 'day note'
    if rest.endswith('.md'): return 'analysis'
    return 'other'

def shared_item_type(p):
    top = p.split('/')[0]
    return {'people': 'person', 'orgs': 'organisation', 'graph': 'analysis', 'journalist': 'analysis',
            'outreach': 'draft', 'sources': 'memo', 'handover': 'handover (sealed)'}.get(top) or (
        'lead' if p.startswith('crm/leads/') else 'decision' if p.startswith('crm/decisions/') else 'other')

def text(p):
    try:
        return open(os.path.join(VAULT, p), encoding='utf-8', errors='replace').read()
    except Exception:
        return ''

items, persons = [], {}
for p in sorted(files()):
    m = DAY.match(p)
    if m:
        day, rest = m.group(1), p[m.end():]
        if rest.startswith('people/'):
            parts = rest.split('/')
            if len(parts) < 3: continue
            slug, inner = parts[1], '/'.join(parts[2:])
            t = person_item_type(inner)
            persons.setdefault((day, slug), []).append((t, p))
            items.append({'path': p, 'type': t, 'day': day, 'person': slug})
        else:
            items.append({'path': p, 'type': day_item_type(rest), 'day': day})
    else:
        items.append({'path': p, 'type': shared_item_type(p)})

shared_people = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(VAULT, 'people'))} if os.path.isdir(os.path.join(VAULT, 'people')) else set()
shared_orgs = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(VAULT, 'orgs'))} if os.path.isdir(os.path.join(VAULT, 'orgs')) else set()
leads = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(VAULT, 'crm/leads'))} if os.path.isdir(os.path.join(VAULT, 'crm/leads')) else set()
day_maps = {d: text(f'days/{d}/map.md') for d in sorted({k[0] for k in persons})}

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', (s or '').lower()).strip('-')

gaps, per = [], {}
for (day, slug), fs in sorted(persons.items()):
    kinds = collections.Counter(t for t, _ in fs)
    rec = load(f'days/{day}/people/{slug}/record.json') or {}
    notes = text(f'days/{day}/people/{slug}/notes.md').strip()
    status = str(rec.get('status', ''))
    researched = kinds['analysis'] > 0 or bool(rec.get('intersections'))
    if 'approved' in status.lower(): state = 'reviewed'
    elif researched and notes: state = 'researched'
    elif notes: state = 'debriefed'
    else: state = 'raw'
    org = rec.get('org') or ''
    shared = load(f'people/{slug}.json') or {}
    org_id = shared.get('org') or (slugify(org) if slugify(org) in shared_orgs else '')
    per[(day, slug)] = {'state': state, 'org': org, 'org_id': org_id}
    g = []
    src = rec.get('source') if isinstance(rec.get('source'), dict) else {}
    sf = re.sub(r'\s*\(.*\)\s*$', '', str(src.get('file') or ''))  # some records put the span in the file field
    if not notes: g.append('no debrief (notes.md missing or empty)')
    if not sf: g.append('no memo: the record has no source.file')
    elif not any(os.path.exists(os.path.join(VAULT, c)) for c in (sf, f'days/{day}/{sf}', f'days/{day}/sources/{os.path.basename(sf)}')):
        g.append('memo not found: source.file is not in the vault')
    if not org or org.lower() in ('unknown', 'not known', '?'): g.append('no organisation')
    elif not org_id: g.append('organisation not in shared orgs/')
    if slug not in shared_people: g.append('no shared person record (people/)')
    if org_id and org_id not in leads: g.append('organisation has no lead (crm/leads/)')
    if day_maps.get(day) is not None and day_maps[day] and slug not in day_maps[day]: g.append('not in the day map')
    if g: gaps.append({'day': day, 'person': slug, 'gaps': g})

for it in items:
    k = (it.get('day'), it.get('person'))
    if k in per:
        it['state'] = per[k]['state']; it['org'] = per[k]['org']; it['org_id'] = per[k]['org_id']
    elif it['type'] in ('memo', 'photo'):
        it['state'] = 'raw'

day_gaps = []
for d in sorted({k[0] for k in persons}):
    if not day_maps.get(d): day_gaps.append({'day': d, 'gap': 'no map.md in the vault'})
    if not os.path.exists(os.path.join(VAULT, f'days/{d}/wrap.md')): day_gaps.append({'day': d, 'gap': 'no wrap.md in the vault'})
    srcs = [i['path'] for i in items if i.get('day') == d and i['type'] == 'memo']
    alltext = ''.join(text(i['path']) for i in items if i.get('day') == d and i['type'] in ('debrief', 'day note', 'person-day record'))
    for s in srcs:
        if s.split('/')[-1] not in alltext and not s.endswith(('.qr.txt',)):
            day_gaps.append({'day': d, 'gap': 'memo not named by any record, debrief or day note', 'path': s})
    phot = [i['path'] for i in items if i.get('day') == d and i['type'] == 'photo' and '/people/' not in i['path']]
    unref = [x for x in phot if x.split('/')[-1] not in alltext]
    if unref: day_gaps.append({'day': d, 'gap': f'{len(unref)} of {len(phot)} day photos not named by any record, debrief or day note'})

counts = {
    'about': 'Counts only from the Black Hat Europe vault catalogue; no names. Built by cl-8.crm.librarian with catalogue/build.py.',
    'items': len(items),
    'by_type': dict(collections.Counter(i['type'] for i in items).most_common()),
    'by_day': {d: dict(collections.Counter(i['type'] for i in items if i.get('day') == d).most_common())
               for d in sorted({i['day'] for i in items if i.get('day')})},
    'person_days': {d: dict(collections.Counter(v['state'] for (dd, _), v in per.items() if dd == d)) for d in sorted({k[0] for k in per})},
    'distinct_people_in_day_folders': len({s for _, s in per}),
    'people_on_more_than_one_day': sum(1 for c in collections.Counter(s for _, s in per).values() if c > 1),
    'shared_records': {'people': len(shared_people), 'orgs': len(shared_orgs), 'leads': len(leads)},
    'gaps': dict(collections.Counter(x for g in gaps for x in g['gaps']).most_common()),
    'day_gaps': dict(collections.Counter(re.sub(r'^\d+ of \d+ ', 'N of M ', g['gap']) for g in day_gaps)),
}
os.makedirs(OUT, exist_ok=True)
json.dump(items, open(os.path.join(OUT, 'catalogue.json'), 'w'), indent=1)
json.dump({'people': gaps, 'days': day_gaps}, open(os.path.join(OUT, 'gaps.json'), 'w'), indent=1)
json.dump(counts, open(os.path.join(OUT, 'counts.json'), 'w'), indent=2)
print(json.dumps(counts, indent=2))
