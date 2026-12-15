"""Build berossus-woh source-grc-{1,2,3}.json from the adjudicated segment text (text-adj2.json)."""
import json, sys, unicodedata

src, outdir = sys.argv[1], sys.argv[2]
d = json.load(open(src))
S = d['segments']
LINES = {(l['page'], l['line']): l for l in d['lines']}
OPEN = d['adjudication2']['open']

A_DESC = "Paris, BnF, grec 1711 (A), dated 1021 — Gallica ark:/12148/btv1b10723005g"
DIN = "W. Dindorf, Georgius Syncellus (CSHB, Bonn 1829), vol. I"


def strip(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn' and c not in '()[]⟨⟩·.,;:\'’´-|')
    return s.replace('ς', 'σ')


def nfc(s):
    return unicodedata.normalize('NFC', s)


def chapter_of(i, s):
    k, r = s['kind'], s['refId'] or ''
    if k == 'HEAD-POL' or r.startswith('BER-POL'):
        return 1
    if k == 'HEAD-ABY' or r.startswith('BER-ABY'):
        return 2
    if r.startswith('BER-APO'):
        return 3
    return None


# Syncellus pieces take the chapter of the nearest preceding Berossus unit.
chap, last = [], 1
for i, s in enumerate(S):
    c = chapter_of(i, s)
    if c is None:
        c = last
    chap.append(c)
    last = c


def score(words, g):
    return sum(2 if w in g else (1 if w[:4] in g else 0) for w in words)


def line_span(s):
    ls = s['lines']
    return (ls[0][0], ls[0][1]), (ls[-1][0], ls[-1][1])


def in_span(pl, a, b):
    return a <= pl <= b


def score(words, g):
    return sum(2 if w in g else (1 if w[:4] in g else 0) for w in words)


S_REF = {s['refId']: i for i, s in enumerate(S) if s['refId']}


def open_places(a, b):
    out = []
    for o in OPEN:
        ref = o['item'].split(' ', 1)[1]
        p, l = ref.split(',')
        l = l.split('-')[0]
        pl = (int(p), int(l))
        if not in_span(pl, a, b):
            continue
        if o.get('refId'):
            if S_REF.get(o['refId']) is not None and line_span(S[S_REF[o['refId']]]) == (a, b):
                out.append(o)
            continue
        cands = [i for i, s in enumerate(S) if in_span(pl, *line_span(s))]
        words = [strip(w) for w in o['reading'].replace('-', ' ').replace('/', ' ').split() if len(strip(w)) > 2]
        best = max(cands, key=lambda i: (score(words, strip(S[i]['greek'])), -cands.index(i)))
        if line_span(S[best]) == (a, b):
            out.append(o)
    return out


# Each line-level difference belongs to one unit: the unit spanning that line whose text shares most words with it.
OWNER = {}
for (p, l), L in LINES.items():
    cands = [i for i, s in enumerate(S) if in_span((p, l), *line_span(s))]
    for df in L['diffs']:
        words = [strip(w) for w in (df['ours'] + ' ' + df['dindorf_text']).replace('-', ' ').split()]
        words = [w for w in words if len(w) > 3]
        g = {i: strip(S[i]['greek']) for i in cands}
        best = max(cands, key=lambda i: (score(words, g[i]), -cands.index(i))) if cands else None
        OWNER[(p, l, id(df))] = best

SPEAKER = {'text': None, 'HEAD-POL': 'Syncellus (lemma)', 'HEAD-ABY': 'Syncellus (lemma)',
           'SYN': 'Syncellus', 'SYN-aside': 'Syncellus (aside)'}

meta = {
    1: ("Polyhistor's Berossus: Oannes, the creation, the flood of Xisouthros",
        "Alexander Polyhistor's excerpt of Berossus, Babyloniaca books 1–2, as quoted by George Syncellus (Chronographia, Mosshammer pp. 28–32)"),
    2: ("Abydenus: the kings before the flood and the flood of Sisithros",
        "Abydenus' excerpt of Berossus, as quoted by George Syncellus (Chronographia), with Syncellus' comment"),
    3: ("Apollodorus: the ten kings and the appearances from the sea",
        "'Apollodorus' on Berossus' ten kings, as quoted by George Syncellus (Chronographia), with Syncellus' asides"),
}

for ch in (1, 2, 3):
    units = []
    n = 0
    for i, s in enumerate(S):
        if chap[i] != ch:
            continue
        n += 1
        a, b = line_span(s)
        u = {
            'n': n,
            'refId': s['refId'] or f"BER-SYN-{ch}.{n}",
            'kind': 'berossus' if s['kind'] == 'text' else 'syncellus',
            'grc': nfc(s['greek'].strip()),
            'witness_primary': A_DESC,
            'attestation_line': 'manuscript',
            'locus': {'A': f"p. {a[0]}, l. {a[1]} – p. {b[0]}, l. {b[1]}", 'dindorf': s.get('dindorf')},
        }
        if SPEAKER.get(s['kind']):
            u['speaker'] = SPEAKER[s['kind']]
        if s.get('jacoby_or_mueller'):
            u['fragment'] = s['jacoby_or_mueller']
        var = []
        gnorm = strip(s['greek'])
        for (p, l), L in sorted(LINES.items()):
            if not in_span((p, l), a, b):
                continue
            for df in L['diffs']:
                if OWNER.get((p, l, id(df))) != i:
                    continue
                if df['class'] in ('d',):  # numeral vs number word, orthography: not printed as variants
                    continue
                din = nfc(df['dindorf_text'])
                agrees = all(strip(w) in gnorm for w in din.replace('-', ' ').split() if len(strip(w)) > 2)
                var.append({'witness': DIN, 'reading': din, 'firstLookReading': nfc(df['ours']),
                            'printedAgreesWithEdition': agrees,
                            'reportOfA': df['dindorf_report_of_A'], 'class': df['class'],
                            'imageCheck': df.get('image_check', ''), 'at': f"A {p},{l}"})
        if var:
            u['variants'] = var
        notes = []
        for e in s.get('adjudication2', []):
            notes.append(f"{e['item']}: printed «{e['to']}» for «{e['from']}» — {e['basis']}")
        for o in open_places(a, b):
            notes.append(f"{'RESOLVED' if o['status'].startswith('RESOLVED') else 'OPEN'} {o['item']}: {o['reading']} — {o['status'].removeprefix('RESOLVED ')}")
        if notes:
            u['notes'] = notes
        units.append(u)
    title, comp = meta[ch]
    doc = {
        'schemaVersion': 2,
        'bookSlug': 'berossus-woh',
        'chapter': ch,
        'composition': comp,
        'title': title,
        'source': {
            'type': 'greek-manuscript-transcription',
            'composition': comp,
            'copyTextRule': ("Founder rule 2026-12-01 (oldest witness) and ruling D2: A, Paris gr. 1711 "
                             "(dated 1021), the only Greek manuscript of these pages, is printed as read. Dindorf 1829 "
                             "(who also had only A here), Müller 1848 and Schoene 1875 are collation aids; their "
                             "readings go to variants."),
            'method': ("A transcribed from the Gallica microfilm by two blind readers (AI) on full-width strips; "
                       "disagreements settled on the image; collated against Dindorf's text and apparatus (Schoene's "
                       "'Cod.' reports where the scan of Dindorf pp. 54–55 is missing). Third looks that went to "
                       "the edition and the remaining doubtful places were then checked on new crops at about twice "
                       "the resolution by a blind forced choice (readings shown unlabelled and in random order). "
                       "Places that stayed undecided are listed in notes as OPEN."),
            'witnesses': [{'id': 'A', 'description': A_DESC,
                           'images': 'https://gallica.bnf.fr/ark:/12148/btv1b10723005g (views f23, f24, f26, f27); black-and-white microfilm',
                           'reuse': 'We publish our transcription only, never the images.'}],
            'collationAids': [
                DIN + " — archive.org georgiussyncell01nikgoog (public domain); pp. 54–55 missing from that scan",
                "C. Müller, Fragmenta Historicorum Graecorum II (Paris 1848), Berosus — public domain",
                "A. Schoene, Eusebi Chronicorum libri duo I (Berlin 1875) — public domain",
            ],
            'apparatus': "variants[] list each place where the first reading of A differed from Dindorf's text: 'reading' is Dindorf's printed text, 'firstLookReading' our reading before the third look and the blind check, 'printedAgreesWithEdition' whether the grc now printed agrees with Dindorf there (computed, accent-blind), 'reportOfA' what Dindorf's apparatus says A has, 'imageCheck' the third-look result. The grc field is the reading of record.",
            'numbering': "Units are sentences. refIds BER-{POL|ABY|APO}-{§}.{s} follow Müller's paragraphing provisionally; to be checked against Jacoby FGrH 680/685 (open check O5). Syncellus' own sentences carry kind 'syncellus'.",
            'notation': "Diplomatic for A: spelling, iota adscript, accents and punctuation as read; proper names in lower case as written; abbreviations expanded in ( ); [..] letters lost or illegible; [αβ] letters lost in A and restored after the editions; ⟨ ⟩ letters supplied where A omits them.",
            'license': 'The ancient text is public domain. This transcription and apparatus: CC0 1.0.',
            'verificationStatus': ("two-reader transcription, collated, doubtful places re-checked blind on higher-resolution crops; "
                                   "OPEN places are listed in unit notes; refIds provisional (O5)."),
            'fetchedAt': '2026-12-15',
        },
        'segments': [{'id': f"ch{ch}", 'label': title, 'preceding_lacuna': None, 'lines': units}],
    }
    path = f"{outdir}/source-grc-{ch}.json"
    json.dump(doc, open(path, 'w'), ensure_ascii=False, indent=1)
    print(path, len(units), sum(1 for u in units if u['kind'] == 'berossus'), 'berossus units',
          sum(len(u.get('variants', [])) for u in units), 'variants',
          sum(1 for u in units for x in u.get('notes', []) if x.startswith('OPEN')), 'open')
