#!/usr/bin/env python3
"""One-time migration of Let's Welcome the Extraterrestrials to the
quotation and citation rules of 2026-12-12 (see
migrate_quotations_citations.py, which did TBWTT and ETTMTTP).

LWTE differs from the first two books in three ways:

- it exists in French and English only;
- the English edition prints its references bare ("Matthew 4: 3-4."),
  not in brackets, and sometimes reworded or in prose;
- most marks stand in a unit of their own after the quotation, so the
  merges carry the mark to the end of the merged unit.

English labels are written from the reference itself ("Matthew 4:3–4")
with --english standard, or kept as the English edition prints them with
--english printed (a generated label only where it prints none).

    migrate_lwte_quotations_citations.py --english standard [--out DIR] [--report FILE]

Without --out the chapter files are rewritten in place.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import migrate_quotations_citations as mq  # noqa: E402

SLUG = 'lets-welcome-the-extraterrestrials'
LANGS = ['fr', 'en']

# Founder list 2026-12-14 (atlas session 2026-12-14-lwte-quotations):
# quotations cut across units by the edition's breaks, first..last.
MERGES = [
    (1, 20, 21), (2, 8, 9), (2, 12, 16), (2, 35, 37), (2, 39, 41), (2, 43, 46),
    (2, 49, 50), (2, 53, 54), (2, 55, 56), (2, 108, 109), (2, 112, 117),
    (2, 120, 122), (2, 124, 126), (2, 130, 131), (2, 133, 134), (2, 136, 138),
    (2, 140, 141), (2, 143, 146), (2, 148, 152), (2, 155, 157), (2, 161, 162),
    (2, 164, 166), (2, 168, 170), (2, 172, 173), (2, 175, 177), (2, 179, 183),
    (2, 185, 189), (2, 191, 192), (2, 194, 197), (2, 203, 204), (2, 206, 207),
    (2, 211, 212), (2, 214, 215), (2, 217, 218), (2, 220, 221), (2, 225, 227),
    (3, 35, 36),
]

FR_BOOKS = {
    'apocalypse': 'Revelation', 'apocalypse de jean': 'Revelation',
    'le livre de job': 'Job', 'livre de job': 'Job',
}
SPECIAL = {
    # "Paul de Tarse (I, Thess., V, 1à 3)"
    'I, Thess., V, 1à 3': [('1 Thessalonians', 5, ['1-3'])],
}
EN_NAMES = {'1 Thessalonians': '1 Thessalonians'}

# The English edition's bare marks.
EN_BOOK = r'(?:Genesis|Exodus|Leviticus|Job|Matthew|Revelation|(?<!\d)[12] Thessalonians)'
EN_MARK = re.compile(r'\s*' + EN_BOOK + r' \d+: ?\d+(?:[-–]\d+)?(?:, ?\d+(?:[-–]\d+)?)*\.?')
# Where the English edition gives the reference in prose instead of a mark,
# the label is placed after this piece of the English text.
EN_PROSE = {'LWTE-4:90': 'his first Epistle to the Thessalonians.'}

# 1:20 note: "Read together" is what the merge now does; the rest stays.
NOTE_1_20 = ('The English witness quotes Matthew 6:19 before 6:24; the French '
             'witness quotes them in the opposite order. Their wording is retained.')


def parse_fr(label, ref_id):
    if label in SPECIAL:
        return [{'book': b, 'chapter': c, 'verses': v} for b, c, v in SPECIAL[label]]
    m = re.match(r'^(.+?),\s+([IVXLC]+)\s*,\s*(.+)$', label)
    if m and m.group(1).lower() in FR_BOOKS:
        verses = mq.verse_list(m.group(3).replace(' & ', ', '))
        return [{'book': FR_BOOKS[m.group(1).lower()], 'chapter': mq.roman(m.group(2)),
                 'verses': verses}]
    return mq.parse_fr(label.replace(' & ', ' et '), ref_id)


def standard_en(refs):
    out = []
    for r in refs:
        vv = r['verses']
        # "3 et 4" reads as a range in English: 4:3–4
        if len(vv) == 2 and vv[0].isdigit() and vv[1].isdigit() and int(vv[1]) == int(vv[0]) + 1:
            vv = [f'{vv[0]}-{vv[1]}']
        vs = ', '.join(v.replace('-', '–') for v in vv)
        out.append(f"{EN_NAMES.get(r['book'], r['book'])} {r['chapter']}:{vs}")
    return '; '.join(out)


def merge(chapter, first, last):
    units = chapter['paragraphs']
    idx = {u['n']: i for i, u in enumerate(units)}
    head = units[idx[first]]
    rest = [units[idx[n]] for n in range(first + 1, last + 1)]
    assert 'kind' not in head and 'parts' not in head, head['refId']
    for u in rest:
        assert u['speaker'] == head['speaker'], (head['refId'], u['refId'])
        assert not any(k in u for k in ('notes', 'headingBefore', 'parts')), u['refId']
        assert u.get('kind', 'continuation') == 'continuation', u['refId']
        head['text'] = mq.join(head['text'], u['text'], 'fr')
        a, b = head['i18n'].get('en', ''), u['i18n'].get('en', '')
        assert a and b, u['refId']
        head['i18n']['en'] = mq.join(a, b, 'en')
    head['through'] = last
    keep = {u['refId'] for u in rest}
    chapter['paragraphs'] = [u for u in units if u['refId'] not in keep]
    return head


def strip_en(t, n, ref_id):
    """Remove the English edition's n bare marks; (clean, offsets, printed)."""
    ms = list(EN_MARK.finditer(t))
    if len(ms) != n:
        raise SystemExit(f'{ref_id}: {n} French marks, English {[m.group(0) for m in ms]}')
    out, offs, printed, pos = '', [], [], 0
    for m in ms:
        out += t[pos:m.start()]
        offs.append(len(out))
        printed.append(m.group(0).strip())
        pos = m.end()
        # ", Exodus 33:20, and" -> ", and": one comma, not two
        if out.endswith(',') and t[pos:pos + 1] == ',':
            pos += 1
    out += t[pos:]
    return out, offs, printed


def extract(u, english, report):
    fr = u['text']
    sp = mq.spans(fr)
    if not sp:
        return
    labels = [fr[s:e].strip()[1:-1].strip() for s, e in sp]
    clean_fr, offs_fr = mq.strip_marks(fr, sp)
    en = u['i18n'].get('en', '')
    if u['refId'] in EN_PROSE:
        assert len(sp) == 1, u['refId']
        piece = EN_PROSE[u['refId']]
        assert en.count(piece) == 1, u['refId']
        clean_en, offs_en, printed = en, [en.index(piece) + len(piece)], [None]
    elif en:
        clean_en, offs_en, printed = strip_en(en, len(sp), u['refId'])
    else:
        clean_en, offs_en, printed = '', [], []
    cites = []
    for j, lab in enumerate(labels):
        refs = parse_fr(lab, u['refId'])
        c = {'ref': refs, 'label': {'fr': lab}, 'at': {'fr': offs_fr[j]}}
        if en:
            std = standard_en(refs)
            c['label']['en'] = std if english == 'standard' or not printed[j] else printed[j].rstrip('.')
            c['at']['en'] = offs_en[j]
        for lang, text in (('fr', clean_fr), ('en', clean_en)):
            if lang in c['at'] and c['at'][lang] >= len(text.rstrip()):
                del c['at'][lang]
        # a mark mid-text in one language only: record both offsets
        if c['at'] and set(c['at']) != set(c['label']):
            for lang, text in (('fr', clean_fr), ('en', clean_en)):
                if lang in c['label']:
                    c['at'].setdefault(lang, len(text))
        if not c['at']:
            del c['at']
        cites.append(c)
        report.append({'refId': u['refId'], 'through': u.get('through'), 'fr': lab,
                       'en_printed': printed[j] if en else None,
                       'en_label': c['label'].get('en'), 'ref': refs, 'at': c.get('at')})
    u['text'] = clean_fr
    if en:
        u['i18n']['en'] = clean_en
    u['cites'] = cites


def move_overrides(chapters, out):
    """The French narration overrides name units by number. Units absorbed
    by a merge lose theirs: 2:54 and 2:56 (a printed citation alone,
    skipped) go; 1:21's text, which drops the bibliographic footnote,
    becomes 1:20's, cut before the footnote."""
    path = LIB / 'audio' / 'text-overrides' / f'{SLUG}.fr.json'
    doc = json.loads(path.read_text())
    ch = doc['chapters']
    for c, first, last in MERGES:
        for n in range(first + 1, last + 1):
            o = ch.get(str(c), {}).pop(str(n), None)
            if o is None:
                continue
            if o.get('skip'):
                assert o['reason'] == 'print-citation-only', (c, n)
                continue
            assert (c, first, n) == (1, 20, 21), (c, n)
            head = next(u for u in chapters[1][1]['paragraphs'] if u['n'] == 20)
            cut = head['text'].index('\n\n(*)')
            assert o['text'].startswith('Vous ne pouvez') and '(*)' not in o['text']
            ch['1']['20'] = {'text': head['text'][:cut]}
    dest = (out / path.name) if out else path
    dest.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')


RECEIPTS = 'reviews/lwte-quotations-2026-12'


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode()


def write_receipt(c, before_raw, after_data, after_raw, args):
    """A receipt per chapter, so the review chain (validate_lwte_french)
    can undo this migration byte for byte: every changed unit before and
    after, and every absorbed unit with its position."""
    before = json.loads(before_raw)
    assert {k: v for k, v in before.items() if k != 'paragraphs'} == \
        {k: v for k, v in after_data.items() if k != 'paragraphs'}
    kept = {u['refId']: u for u in after_data['paragraphs']}
    changes, removed = [], []
    for i, u in enumerate(before['paragraphs']):
        if u['refId'] not in kept:
            removed.append({'index': i, 'unit': u})
        elif kept[u['refId']] != u:
            changes.append({'refId': u['refId'], 'before': u, 'after': kept[u['refId']]})
    receipt = {
        'path': f'{SLUG}/chapter-{c}.json',
        'ruling': 'founder, atlas session 2026-12-14-lwte-quotations',
        'english': args.english,
        'beforeSha256': hashlib.sha256(before_raw).hexdigest(),
        'afterSha256': hashlib.sha256(after_raw).hexdigest(),
        'changes': changes, 'removed': removed,
    }
    root = args.out or LIB
    dest = root / RECEIPTS / f'chapter-{c}.json' if not args.out else args.out / f'receipt-chapter-{c}.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(encode(receipt))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--english', choices=['standard', 'printed'], required=True)
    ap.add_argument('--out', type=Path, help='write chapters here instead of in place')
    ap.add_argument('--report', type=Path)
    args = ap.parse_args()
    files = sorted((LIB / SLUG).glob('chapter-*.json'))
    chapters = {int(f.stem.split('-')[1]): (f, json.loads(f.read_text())) for f in files}
    originals = {c: f.read_bytes() for c, (f, _) in chapters.items()}
    if any('cites' in u or 'through' in u for _, d in chapters.values() for u in d['paragraphs']):
        raise SystemExit(f'{SLUG}: already migrated')
    report = {'merged': [], 'cites': []}
    for c, first, last in MERGES:
        head = merge(chapters[c][1], first, last)
        report['merged'].append({'refId': head['refId'], 'through': last})
    u = next(u for u in chapters[1][1]['paragraphs'] if u['n'] == 20)
    assert u['notes']['official'].startswith('Read LWTE-1:20–21 together.')
    u['notes']['official'] = NOTE_1_20
    for c, (f, d) in sorted(chapters.items()):
        for u in d['paragraphs']:
            extract(u, args.english, report['cites'])
        dest = (args.out / f.name) if args.out else f
        dest.parent.mkdir(parents=True, exist_ok=True)
        after = encode(d)
        dest.write_bytes(after)
        write_receipt(c, originals[c], d, after, args)
    move_overrides(chapters, args.out)
    absorbed = sum(t - f for _, f, t in MERGES)
    print(json.dumps({'merges': len(report['merged']), 'absorbed': absorbed,
                      'cites': len(report['cites']),
                      'mid': sum(bool(r['at']) for r in report['cites'])}))
    if args.report:
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
