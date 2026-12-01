#!/usr/bin/env python3
"""Add the Pāli `original` to the Rhys Davids 1921 Aggañña Sutta (agganna-sutta).

Copies each paragraph's `text` from agganna-sutta-woh/chapter-1.json (the PTS
1911 Pāli, Carpenter ed.) verbatim into the same-numbered paragraph (n 0–33)
of agganna-sutta/chapter-1.json as `original`. The two books are segmented
section by section alike; the script refuses to run if the n sets differ.
Usage: python3 scripts/add_agganna_original.py [--dry-run]
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(f'{ROOT}/agganna-sutta-woh/chapter-1.json', encoding='utf-8'))
dst_path = f'{ROOT}/agganna-sutta/chapter-1.json'
dst = json.load(open(dst_path, encoding='utf-8'))
pali = {p['n']: p['text'] for p in src['paragraphs']}
assert set(pali) == {p['n'] for p in dst['paragraphs']}, 'paragraph numbering differs'
for p in dst['paragraphs']:
    p['original'] = pali[p['n']]
if '--dry-run' not in sys.argv:
    with open(dst_path, 'w', encoding='utf-8') as fh:
        json.dump(dst, fh, ensure_ascii=False, indent=2); fh.write('\n')
print(f"agganna-sutta: original added to {len(dst['paragraphs'])} paragraphs")
