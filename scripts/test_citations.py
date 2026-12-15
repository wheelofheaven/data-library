"""Quotations are whole units; citation marks are metadata (2026-12-12).

See migrate_quotations_citations.py and citations.py.
"""
import json
import re
import unittest

from citations import BOOK_NAMES, LANGS, position, speak
from dump_tts_text import LIB
from migrate_quotations_citations import PROSE, spans

BOOKS = {'the-book-which-tells-the-truth': 'TBWTT',
         'extraterrestrials-took-me-to-their-planet': 'ETTMTTP',
         'lets-welcome-the-extraterrestrials': 'LWTE'}
# LWTE exists in French and English only (migrated 2026-12).
BOOK_LANGS = {'lets-welcome-the-extraterrestrials': ['fr', 'en']}


def langs_of(slug):
    return BOOK_LANGS.get(slug, LANGS)
OPEN, CLOSE = '«“', '»”'
CJK = {'ja', 'ko', 'zh', 'zh-Hant'}


def chapters():
    for slug in BOOKS:
        for path in sorted((LIB / slug).glob('chapter-*.json'), key=lambda p: int(p.stem[8:])):
            yield slug, int(path.stem[8:]), json.loads(path.read_text())


def text_of(unit, lang):
    return unit['text'] if lang == 'fr' else unit['i18n'][lang]


def bare(s):
    return re.sub(r'[\W_]+', '', s)


class Citations(unittest.TestCase):
    def test_marks_are_metadata_not_prose(self):
        for slug, c, data in chapters():
            for u in data['paragraphs']:
                if u['refId'] in PROSE:
                    continue
                for piece in [u] + u.get('parts', []):
                    for lang in langs_of(slug):
                        t = text_of(piece, lang)
                        self.assertEqual(spans(t), [], (u['refId'], lang, t))

    def test_every_cite_is_complete_and_placed(self):
        for slug, c, data in chapters():
            for u in data['paragraphs']:
                for cite in u.get('cites', []):
                    where = u['refId']
                    self.assertTrue(cite['ref'], where)
                    for ref in cite['ref']:
                        self.assertIn(ref['book'], BOOK_NAMES, where)
                        self.assertIsInstance(ref['chapter'], int, where)
                        for v in ref['verses']:
                            self.assertRegex(v, r'^\d+(-\d+)?$', where)
                    langs = langs_of(slug)
                    self.assertEqual(set(cite['label']), set(langs), where)
                    self.assertTrue(all(cite['label'].values()), where)
                    if 'at' in cite:
                        self.assertEqual(set(cite['at']), set(langs), where)
                    for lang in langs:
                        t = text_of(u, lang)
                        at = position(cite, lang, t)
                        self.assertTrue(0 < at <= len(t), (where, lang))
                        if lang not in CJK and at < len(t):
                            # never inside a word
                            self.assertFalse(t[at - 1].isalnum() and t[at].isalnum(), (where, lang))
                        self.assertTrue(speak(cite, lang), (where, lang))

    def test_cited_quotations_are_never_cut(self):
        """The quotation a mark cites opens in the unit that carries the
        mark (merged quotations hold the range of their old addresses)."""
        for slug, c, data in chapters():
            units = data['paragraphs']
            full, bounds, marks = '', [], []
            for u in units:
                start = len(full)
                full += u['text'] + '\n'
                bounds.append((start, len(full), u))
                marks += [(start + position(m, 'fr', u['text']), u) for m in u.get('cites', [])]
            floor = -1
            for pos, u in marks:
                j = pos - 1
                while j > floor and full[j] in ' .\n':
                    j -= 1
                if j > floor and full[j] in CLOSE:
                    depth, k = 0, j
                    while k > floor:
                        depth += full[k] in CLOSE
                        depth -= full[k] in OPEN
                        if depth == 0:
                            break
                        k -= 1
                    if k > floor:
                        opener = next(x for s, e, x in bounds if s <= k < e)
                        self.assertEqual(opener['refId'], u['refId'], 'quotation cut across units')
                floor = pos

    def test_merged_units_cover_their_addresses(self):
        for slug, c, data in chapters():
            expected = 1
            for u in data['paragraphs']:
                self.assertEqual(u['n'], expected, u['refId'])
                self.assertEqual(u['refId'], f"{BOOKS[slug]}-{c}:{u['n']}")
                if 'through' in u:
                    self.assertGreater(u['through'], u['n'])
                expected = u.get('through', u['n']) + 1

    def test_cited_reading_says_the_same_words(self):
        """The citation version reads the plain text plus the citations."""
        for slug, c, data in chapters():
            by_n = {str(u['n']): u for u in data['paragraphs']}
            for lang in langs_of(slug):
                path = LIB / slug / 'tts' / f'chapter-{c}.{lang}.json'
                sidecar = json.loads(path.read_text())
                for n, entry in sidecar.items():
                    u = by_n[n]
                    if not u.get('cites') or entry.get('skip'):
                        self.assertNotIn('cited', entry, (u['refId'], lang))
                        continue
                    pieces = entry['cited']
                    plain = ''.join(p['text'] for p in entry.get('parts', [])) or entry['text']
                    said = ''.join(p.get('text', '') for p in pieces)
                    self.assertEqual(bare(said), bare(plain), (u['refId'], lang))
                    # same words, so the reader's word highlighting holds:
                    # no piece may start with punctuation split off a word
                    whole = [p['text'] for p in entry.get('parts', [])] or [entry['text']]
                    for p in pieces:
                        if 'text' in p and p['text'] not in whole:
                            self.assertRegex(p['text'], r'^\w|^[«“「『"(¿¡\-–—]', (u['refId'], lang, p['text'][:20]))
                    if lang not in CJK:
                        self.assertEqual(sum(len(p['text'].split()) for p in pieces if 'text' in p),
                                         len(plain.split()) if not entry.get('parts') else
                                         sum(len(p['text'].split()) for p in entry['parts']),
                                         (u['refId'], lang))
                    self.assertEqual(sum('cite' in p for p in pieces), len(u['cites']), (u['refId'], lang))


class SplitWordTest(unittest.TestCase):
    """A citation that cuts a CJK run must not add a word to the timing."""

    def test_split_inside_a_word_is_detected(self):
        from generate_audio import splits_a_word
        entry = {'text': '水をわき出させることを彼に可能にしたモーセの杖について言えば、それは地下の探知器です。'}
        self.assertTrue(splits_a_word('水をわき出させることを彼に可能にしたモーセの杖', 'について言えば、それは地下の探知器です。', entry))

    def test_split_at_a_space_is_not(self):
        from generate_audio import splits_a_word
        entry = {'text': 'As for the staff of Moses, it was merely a detector.'}
        self.assertFalse(splits_a_word('As for the staff of Moses,', 'it was merely a detector.', entry))


if __name__ == '__main__':
    unittest.main()
