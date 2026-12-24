#!/usr/bin/env python3
"""Verify the French source repair and reconstruct the preceding English audit."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / 'reviews/lwte-french-2026-10-19'


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


QUOTATIONS = ROOT / 'reviews/lwte-quotations-2026-12'
NOTES_SPEAKERS = ROOT / 'reviews/lwte-notes-speakers-2026-12'
SPLIT_WORD = ROOT / 'reviews/lwte-split-word-2026-12'
# Later migrations first: each receipt is undone in turn.
RECEIPTS = [SPLIT_WORD, NOTES_SPEAKERS, QUOTATIONS]


def undo_receipt(raw, receipt):
    """The chapter bytes before the migration that wrote `receipt`."""
    if digest(raw) != receipt['afterSha256']:
        raise ValueError(f"Chapter changed since {receipt['ruling']}")
    data = json.loads(raw)
    units = data['paragraphs']
    by_ref = {u['refId']: i for i, u in enumerate(units)}
    for change in receipt['changes']:
        i = by_ref[change['refId']]
        if units[i] != change['after']:
            raise ValueError('Invalid receipt')
        units[i] = change['before']
    for r in receipt['removed']:
        units.insert(r['index'], r['unit'])
    baseline = encoded(data)
    if digest(baseline) != receipt['beforeSha256']:
        raise ValueError('Receipt does not reconstruct its baseline')
    return baseline


def before_quotations(chapter):
    """The chapter as it was before the quotations migration (2026-12),
    rebuilt by undoing that migration's receipt and every later one; the
    chapter as it is when it has no such receipts."""
    receipts = [json.loads((d / f'chapter-{chapter}.json').read_text())
                for d in RECEIPTS if (d / f'chapter-{chapter}.json').exists()]
    if not receipts:
        return (ROOT / json.loads((REVIEW / f'chapter-{chapter}.json').read_text())['path']).read_bytes()
    raw = (ROOT / receipts[0]['path']).read_bytes()
    for receipt in receipts:
        raw = undo_receipt(raw, receipt)
    return raw


def preceding_chapter(chapter, verify_witness=False):
    receipt = json.loads((REVIEW / f'chapter-{chapter}.json').read_text())
    raw = before_quotations(chapter)
    if digest(raw) != receipt['afterSha256']:
        raise ValueError('French chapter changed since review')
    source = ROOT.parent / receipt['source']['path']
    if verify_witness and digest(source.read_bytes()) != receipt['source']['sha256']:
        raise ValueError('French PDF witness changed')
    data = json.loads(raw)
    paragraphs = {p['refId']: p for p in data['paragraphs']}
    seen = set()
    for change in receipt['changes']:
        ref = change['refId']
        if ref in seen or paragraphs[ref] != change['after']:
            raise ValueError('Invalid or duplicate French repair')
        seen.add(ref)
        before, after = copy.deepcopy(change['before']), copy.deepcopy(change['after'])
        for p in (before, after):
            p.pop('text')
            p.get('kindByLang', {}).pop('fr', None)
            if not p.get('kindByLang'):
                p.pop('kindByLang', None)
        if before != after:
            raise ValueError('French repair changed another language or reference')
        paragraphs[ref].clear()
        paragraphs[ref].update(change['before'])
    baseline = encoded(data)
    if digest(baseline) != receipt['beforeSha256']:
        raise ValueError('French review does not reconstruct its baseline')
    english = json.loads((ROOT / 'reviews/lwte-alignment-2026-10-18' / f'chapter-{chapter}.json').read_text())
    if digest(baseline) != english['afterSha256']:
        raise ValueError('French review does not follow the English alignment')
    return baseline


if __name__ == '__main__':
    for chapter in range(1, 5):
        preceding_chapter(chapter, verify_witness=True)
        print(f'Chapter {chapter}: French repair verified; preceding English alignment conserved')
