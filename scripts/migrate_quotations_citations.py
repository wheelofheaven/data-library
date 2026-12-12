#!/usr/bin/env python3
"""One-time migration (founder rulings 2026-12-12) for the two Messages books.

1. A scripture quotation is one unit. Where the 2005 edition's page or
   paragraph breaks cut a quotation across several units, the units are
   merged into the first one; it keeps its address and gains `through`
   (the last address it now holds), shown as a range ("5–6"). No unit is
   renumbered: `TBWTT-5:6` still resolves, to the unit 5–6. A quotation
   interrupted by commentary is not merged.
2. A citation mark ("(Sophonie, I-10)") is metadata, not prose. It leaves
   `text`, `i18n` and `parts` and goes to `cites` on the unit:

       "cites": [{
         "ref": [{"book": "Zephaniah", "chapter": 1, "verses": ["10"]}],
         "label": {"fr": "Sophonie, I-10", "en": "Zephaniah, I-10", ...},
         "at": {"fr": 57, ...}          # only when not at the end
       }]

   `label` is the mark as printed in each language, without brackets;
   `at` is the character offset in that language's text where it stood.
   The reader shows it there as a reference; audio reads it only when
   the listener asks for citations.

Run once; refuses to run on a book that already has `cites`.
"""
import json
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import normalize_tts as nt  # noqa: E402

LANGS = ['fr', 'en', 'de', 'es', 'ru', 'ja', 'ko', 'zh', 'zh-Hant', 'he']
NO_SPACE = {'ja', 'zh', 'zh-Hant'}
BOOKS = {'TBWTT': 'the-book-which-tells-the-truth',
         'ETTMTTP': 'extraterrestrials-took-me-to-their-planet'}

# Quotations cut across units by the edition's breaks: first..last address.
MERGES = [
    ('TBWTT', 2, 69, 70), ('TBWTT', 2, 81, 82), ('TBWTT', 3, 5, 6),
    ('TBWTT', 3, 16, 17), ('TBWTT', 3, 20, 21), ('TBWTT', 3, 79, 81),
    ('TBWTT', 3, 82, 83), ('TBWTT', 3, 130, 131), ('TBWTT', 3, 150, 151),
    ('TBWTT', 3, 175, 176), ('TBWTT', 3, 231, 232), ('TBWTT', 3, 234, 235),
    ('TBWTT', 3, 243, 244), ('TBWTT', 3, 255, 256), ('TBWTT', 3, 280, 281),
    ('TBWTT', 4, 12, 14), ('TBWTT', 4, 111, 112), ('TBWTT', 5, 5, 6),
    ('TBWTT', 5, 10, 11), ('TBWTT', 5, 13, 15), ('TBWTT', 5, 22, 23),
    ('TBWTT', 6, 11, 13), ('ETTMTTP', 2, 108, 109),
]

# A citation mark: the normalizer's patterns (the ones the audio strips).
PATS = [nt.CITATION_RE, nt.BARE_NUMERAL_CITATION_RE,
        nt.GENERIC_CITATION_RE, nt.HEBREW_CITATION_RE]
# Verse ranges that are words of a sentence, not marks:
# "Au chapitre XXV (v. 14 à 29) de l'Évangile selon Matthieu".
PROSE = {'TBWTT-4:79'}

FR_BOOKS = {
    'genèse': 'Genesis', 'exode': 'Exodus', 'lévitique': 'Leviticus',
    'nombres': 'Numbers', 'deutéronome': 'Deuteronomy', 'josué': 'Joshua',
    'juges': 'Judges', 'i samuel': '1 Samuel', 'ii samuel': '2 Samuel',
    'i rois': '1 Kings', 'ii rois': '2 Kings', 'rois': '1 Kings',
    'job': 'Job', 'psaumes': 'Psalms', 'proverbes': 'Proverbs',
    'l’ecclésiaste': 'Ecclesiastes', 'isaïe': 'Isaiah', 'jérémie': 'Jeremiah',
    'ezéchiel': 'Ezekiel', 'daniel': 'Daniel', 'amos': 'Amos',
    'jonas': 'Jonah', 'michée': 'Micah', 'sophonie': 'Zephaniah',
    'zacharie': 'Zechariah', 'tobit': 'Tobit',
    'sagesse de salomon': 'Wisdom of Solomon',
    'la sagesse de salomon': 'Wisdom of Solomon',
    'matthieu': 'Matthew', 'mathieu': 'Matthew', 'marc': 'Mark',
    'luc': 'Luke', 'actes des apôtres': 'Acts', 'le coran': 'Quran',
}
# Marks the parser cannot read as printed: French label -> refs.
SPECIAL = {
    # "toujours en Josué, (X-13) :" — the book is named in the sentence
    'X-13': [('Joshua', 10, ['13'])],
    # printed "III, I-5": the verse numeral is a Roman I
    'Genèse, III, I-5': [('Genesis', 3, ['1-5'])],
    'Mathieu, III, 16-17 et IV-I': [
        ('Matthew', 3, ['16-17']), ('Matthew', 4, ['1'])],
    'I Rois, I-50 ; I Rois, II-28...': [
        ('1 Kings', 1, ['50']), ('1 Kings', 2, ['28'])],
}
# Known misprints of the edition: (refId, printed chapter) -> chapter meant
CHAPTER_FIXES = {('ETTMTTP-2:72', 27): 37}  # Ezekiel 37, the dry bones

ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}


def roman(s):
    total = 0
    for i, c in enumerate(s):
        v = ROMAN[c]
        total += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return total


def verse_list(spec):
    spec = spec.strip().rstrip('.').replace(' et ', ', ').replace(' à ', '-')
    return [v.replace(' ', '') for v in spec.split(',') if v.strip()]


def parse_fr(label, ref_id):
    if label in SPECIAL:
        return [{'book': b, 'chapter': c, 'verses': v}
                for b, c, v in SPECIAL[label]]
    m = re.match(r'^Le Coran, sourate (\d+), versets? (.+)$', label)
    if m:
        return [{'book': 'Quran', 'chapter': int(m.group(1)),
                 'verses': verse_list(m.group(2))}]
    m = re.match(r'^(?:en |d’après )?(.+?),?\s+([IVXLC]+)\s*[-,]\s*(.+)$', label)
    if not m or m.group(1).lower() not in FR_BOOKS:
        raise SystemExit(f'{ref_id}: cannot parse citation {label!r}')
    ch = roman(m.group(2))
    ch = CHAPTER_FIXES.get((ref_id, ch), ch)
    return [{'book': FR_BOOKS[m.group(1).lower()], 'chapter': ch,
             'verses': verse_list(m.group(3))}]


def spans(t):
    out = []
    for p in PATS:
        for m in p.finditer(t):
            s = m.start()
            while s < m.end() and t[s].isspace():
                s += 1
            out.append((s, m.end()))
    out.sort()
    merged = []
    for s, e in out:
        if merged and s < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(e, merged[-1][1]))
        else:
            merged.append((s, e))
    return merged


def strip_marks(t, sp):
    """Remove the marks; return (clean text, offsets where each stood)."""
    out, offs, pos = '', [], 0
    for s, e in sp:
        out += t[pos:s].rstrip(' ')
        offs.append(len(out))
        pos = e
    out += t[pos:]
    # Tidy what a removal leaves, last mark first so earlier offsets hold:
    # a stop printed after the mark when the quotation before it already
    # ends with one ("». (…)." -> "».", "。」（…）。" -> "。」"), and a comma left before a colon ("toujours en Josué, (X-13) :"
    # -> "toujours en Josué :", the mark shown after "Josué").
    for j in range(len(offs) - 1, -1, -1):
        o = offs[j]
        k = o - 1
        while k >= 0 and out[k] in '»」』”“"’':
            k -= 1
        if out[o:o + 1] in ('.', '。') and k >= 0 and out[k] in '.。!?！？…':
            out = out[:o] + out[o + 1:]
        elif o and out[o - 1] in ',，' and out[o:].lstrip(' ')[:1] in (':', ';', '：'):
            out = out[:o - 1] + out[o:]
            offs = [x - 1 if x >= o else x for x in offs]
    return out, offs


def unit_texts(u):
    d = {'fr': u['text']}
    d.update({l: u.get('i18n', {}).get(l, '') for l in LANGS[1:]})
    return d


def join(a, b, lang):
    return a + ('' if lang in NO_SPACE else ' ') + b


def merge(chapter, first, last):
    units = chapter['paragraphs']
    idx = {u['n']: i for i, u in enumerate(units)}
    head = units[idx[first]]
    rest = [units[idx[n]] for n in range(first + 1, last + 1)]
    for u in rest:
        assert u['speaker'] == head['speaker'], (head['refId'], u['refId'])
        assert not any(k in u for k in ('notes', 'headingBefore', 'parts')), u['refId']
        head['text'] = join(head['text'], u['text'], 'fr')
        for l in LANGS[1:]:
            head['i18n'][l] = join(head['i18n'][l], u['i18n'][l], l)
        if head.get('parts'):
            last_part = head['parts'][-1]
            last_part['text'] = join(last_part['text'], u['text'], 'fr')
            for l in LANGS[1:]:
                last_part['i18n'][l] = join(last_part['i18n'][l], u['i18n'][l], l)
    head['through'] = last
    keep = {u['refId'] for u in rest}
    chapter['paragraphs'] = [u for u in units if u['refId'] not in keep]
    return head


def extract(u, report):
    if u.get('kind') == 'note' or u['refId'] in PROSE:
        return
    texts = unit_texts(u)
    sps = {l: spans(t) for l, t in texts.items()}
    k = len(sps['fr'])
    if not k:
        return
    bad = {l: len(s) for l, s in sps.items() if len(s) != k}
    if bad:
        raise SystemExit(f"{u['refId']}: {k} marks in French, {bad}")
    cites = []
    for j, (s, e) in enumerate(sps['fr']):
        fr_label = texts['fr'][s:e].strip()[1:-1].strip()
        cites.append({'ref': parse_fr(fr_label, u['refId']), 'label': {}, 'at': {}})
    for l, t in texts.items():
        clean, offs = strip_marks(t, sps[l])
        for j, (s, e) in enumerate(sps[l]):
            cites[j]['label'][l] = t[s:e].strip()[1:-1].strip()
            if offs[j] < len(clean.rstrip()):
                cites[j]['at'][l] = offs[j]
        if l == 'fr':
            u['text'] = clean
        else:
            u['i18n'][l] = clean
    # Parts carry their own copy of the text: strip there too. A mark at
    # the end of the unit is the end of its last part.
    for part in u.get('parts', []):
        pt = {'fr': part['text']}
        pt.update({l: part.get('i18n', {}).get(l, '') for l in LANGS[1:]})
        for l, t in pt.items():
            clean, _ = strip_marks(t, spans(t))
            if l == 'fr':
                part['text'] = clean
            else:
                part['i18n'][l] = clean
    for c in cites:
        mid = set(c['at'])
        if mid and mid != set(LANGS):
            # the mark stands mid-text in some languages only: record every
            # language's offset so the reader never has to guess
            for l in LANGS:
                c['at'].setdefault(l, len((u['text'] if l == 'fr' else u['i18n'][l])))
        if not c['at']:
            del c['at']
        report.append({'refId': u['refId'], 'label': c['label']['fr'],
                       'ref': c['ref'], 'mid': bool(c.get('at'))})
    u['cites'] = cites


def fix_known(chapters, code):
    """ETTMTTP-2:108 he: the proofread restored the opening quote in the
    unit text but not in its third part, which the reader shows."""
    if code != 'ETTMTTP':
        return
    u = next(u for u in chapters[2][1]['paragraphs'] if u['n'] == 108)
    part = u['parts'][2]['i18n']
    if part['he'].startswith('האין'):
        part['he'] = '"' + part['he']


def main():
    report = {'merged': [], 'cites': []}
    for code, slug in BOOKS.items():
        files = sorted((LIB / slug).glob('chapter-*.json'))
        chapters = {int(f.stem.split('-')[1]): (f, json.loads(f.read_text())) for f in files}
        if any('cites' in u for _, d in chapters.values() for u in d['paragraphs']):
            raise SystemExit(f'{slug}: already migrated')
        fix_known(chapters, code)
        for c, first, last in [(c, a, b) for bc, c, a, b in MERGES if bc == code]:
            head = merge(chapters[c][1], first, last)
            report['merged'].append({'refId': head['refId'], 'through': last})
        for c, (f, d) in sorted(chapters.items()):
            for u in d['paragraphs']:
                extract(u, report['cites'])
            f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'merged': len(report['merged']),
                      'cites': len(report['cites']),
                      'mid': sum(r['mid'] for r in report['cites'])}))
    return report


if __name__ == '__main__':
    rep = main()
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(rep, ensure_ascii=False, indent=1))
