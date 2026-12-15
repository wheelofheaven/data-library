#!/usr/bin/env python3
"""LWTE: English endnote numbers to notes; Yahweh's message tagged as his.

Founder rulings, Atlas session 2026-12-15-lwte-notes-and-speakers:

1. The English text (2005 English edition, *Message from the Designers*)
   carried the edition editor's endnote numbers glued to the words
   ("tempted of the devil.17"); the reader showed them and the audio read
   them aloud. The number leaves the English text and its endnote is kept
   on the unit as an English-only note (notes.official with empty entries
   for the other languages, so the reader shows it on English pages only).
2. LWTE 2:95-235, Yahweh's message "through the words of my prophet
   Rael", is tagged "Yahweh through Rael", as the Keys (ETTMTTP 3).

Writes reviews/lwte-notes-speakers-2026-12/chapter-N.json receipts (every
changed unit before and after, with file hashes) so the October review
checks still rebuild earlier states (validate_lwte_french.RECEIPTS).

Usage: python3 scripts/migrate_lwte_notes_speakers.py
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / 'lets-welcome-the-extraterrestrials'
RECEIPTS = ROOT / 'reviews/lwte-notes-speakers-2026-12'
RULING = 'founder, atlas session 2026-12-15-lwte-notes-and-speakers'
LANGS = ['en', 'de', 'es', 'fr', 'he', 'ja', 'ko', 'ru', 'zh', 'zh-Hant']

# The edition's "Notes and References" (its editor's notes, not the author's).
ENDNOTES = {
    '12': 'New King James Version (NKJV).',
    '17': 'American Standard Version (ASV) of the Bible.',
    '21': 'The Darby Translation (Darby) of the Bible.',
    '24': ('This passage has been modified from the original quotation in the Bible. '
           'Most English bibles use the word life in this passage, while the French bible '
           'by Edouard Dhorme, the one that Rael had with him during his encounter, '
           'contains the word ame, or soul in English.'),
    '25': 'Translated text from Submission to Authority, S. Milgram, Paris 1974.',
}
PREFIX = "English edition (2005), editor's note: "

# Units whose English text ends in an endnote number.
TRAILING = {
    2: [33, 35, 39, 43, 108, 112, 120, 124, 143, 148, 155, 179, 201],
    3: [35, 52],
}
# Numbers inside the text: (chapter, n) -> [(printed, replacement, endnote)].
INLINE = {
    (1, 69): [('soul24', 'soul', '24'), ('soul24', 'soul', '24'), ('blood.21', 'blood.', '21')],
}
YAHWEH = (2, 95, 235)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def digest(value):
    return hashlib.sha256(value).hexdigest()


def note(text):
    return {lang: (text if lang == 'en' else '') for lang in LANGS}


def strip_inline(unit, edits):
    en = unit['i18n']['en']
    removed = []  # (offset in the old text, characters removed)
    pos = 0
    for printed, replacement, _ in edits:
        i = en.index(printed, pos)
        removed.append((i + len(replacement), len(printed) - len(replacement)))
        pos = i + len(printed)
    out, last = [], 0
    for (printed, replacement, _), (at, size) in zip(edits, removed):
        i = at - len(replacement)
        out.append(en[last:i] + replacement)
        last = i + len(printed)
    out.append(en[last:])
    unit['i18n']['en'] = ''.join(out)
    # citation marks placed after the removed digits move back with the text
    for cite in unit.get('cites', []):
        at = (cite.get('at') or {}).get('en')
        if at is not None:
            cite['at']['en'] = at - sum(size for o, size in removed if o < at)
    used = list(dict.fromkeys(e for _, _, e in edits))
    body = ' '.join(f'({k}) {ENDNOTES[k]}' for k in used)
    return "English edition (2005), editor's notes: " + body


def main():
    RECEIPTS.mkdir(parents=True, exist_ok=True)
    for chapter in (1, 2, 3, 4):
        path = BOOK / f'chapter-{chapter}.json'
        raw = path.read_bytes()
        data = json.loads(raw)
        changes = []
        for unit in data['paragraphs']:
            before = json.loads(json.dumps(unit))
            n = unit['n']
            text = None
            if n in TRAILING.get(chapter, []):
                en = unit['i18n']['en']
                m = re.search(r'(?<=[.’])(\d{2})$', en)
                assert m and m.group(1) in ENDNOTES, (chapter, n, en[-20:])
                unit['i18n']['en'] = en[:m.start()]
                text = PREFIX + ENDNOTES[m.group(1)]
            elif (chapter, n) in INLINE:
                text = strip_inline(unit, INLINE[(chapter, n)])
            if text is not None:
                assert not unit.get('notes'), (chapter, n, 'already has notes')
                unit['notes'] = {'official': note(text)}
            if chapter == YAHWEH[0] and YAHWEH[1] <= n <= YAHWEH[2]:
                assert unit['speaker'] == 'Narrator', (chapter, n, unit['speaker'])
                unit['speaker'] = 'Yahweh through Rael'
            if unit != before:
                changes.append({'refId': unit['refId'], 'before': before, 'after': unit})
        if not changes:
            continue
        after = encoded(data)
        assert digest(raw) == digest(encoded(json.loads(raw))), 'chapter not in canonical form'
        path.write_bytes(after)
        (RECEIPTS / f'chapter-{chapter}.json').write_bytes(encoded({
            'path': str(path.relative_to(ROOT)),
            'ruling': RULING,
            'beforeSha256': digest(raw),
            'afterSha256': digest(after),
            'changes': changes,
            'removed': [],
        }))
        print(f'chapter {chapter}: {len(changes)} units changed')


if __name__ == '__main__':
    main()
