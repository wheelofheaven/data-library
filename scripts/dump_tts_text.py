#!/usr/bin/env python3
"""Generate TTS-ready sidecar files and an optional side-by-side review.

For each book (or specified book), walk every chapter × language, normalize each
paragraph via normalize_tts.normalize, and write a sidecar:

    data-library/{slug}/tts/chapter-N.{lang}.json

Sidecar format:
{
  "1": {"text": "..."},
  "2": {"text": "...", "skip": true, "reason": "address-line"},
  ...
}

Empty translations produce empty sidecars (just `{}`) and are not written.

A unit with citation marks (`cites`, see citations.py) also gets `cited`:
the same unit as the citation version of the chapter reads it, a list of
text pieces and citation clips in reading order,

  "cited": [{"text": "...", "speaker": "Yahweh", "part": 0},
            {"cite": "Sophonie, chapitre 1, verset 10"}]

A piece is the unit (or one of its parts) as in the plain version unless a
citation stands inside it; then it is split at the end of the sentence
that holds the citation, and the citation is read there.

Usage:
    python3 data-library/scripts/dump_tts_text.py                    # all books, all langs
    python3 data-library/scripts/dump_tts_text.py --slug the-book-which-tells-the-truth
    python3 data-library/scripts/dump_tts_text.py --slug ... --chapter 1 --lang fr
    python3 data-library/scripts/dump_tts_text.py --review --slug ... --chapter 1 --lang fr
        # also prints a side-by-side review of source vs normalized
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from normalize_tts import normalize, should_skip, skip_reason  # noqa: E402
from citations import speak, position  # noqa: E402

LIB = Path(__file__).resolve().parent.parent  # data-library/

LANGS = ['fr', 'en', 'de', 'es', 'ru', 'ja', 'ko', 'zh', 'zh-Hant', 'he']


def get_source_text(p: dict, lang: str) -> str:
    """Return the source text for the given language ('' if missing)."""
    if lang == 'fr':
        return p.get('text', '')
    return p.get('i18n', {}).get(lang, '')


# A full stop (with its closing quotes) that ends the sentence: not one
# inside a quotation the sentence carries on after ("l’Autel»., ce qui").
SENTENCE_END = re.compile(r'[.!?…。！？][»」』”“"’]*(?![.!?…,;:，、；：»」』”“"’])')


def sentence_end(text: str, at: int, limit: int) -> int:
    """The audio reads a citation where its sentence ends: the first
    sentence end at or after `at` (a mark printed after a closing quote
    or full stop is already there), else the end of the piece."""
    k = at
    while k > 0 and text[k - 1] in ' »」』”“"’':
        k -= 1
    if k > 0 and text[k - 1] in '.!?…。！？' and not re.match(r'\s*[,;:，、；：]', text[at:]):
        return at
    m = SENTENCE_END.search(text, at, limit)
    return m.end() if m else limit


PUNCT_ONLY = set('.,;:!?…«»"\'-–— 。、，．：；！？（）「」『』“”')


def cited_pieces(p: dict, lang: str, source: str, unit_speaker: str, use_parts: bool) -> list:
    """Reading order for the citation version: text pieces and citation
    clips. Offsets in `cites[].at` are in the unit's text; parts are
    located in it in order."""
    if use_parts:
        pieces, pos = [], 0
        for k, pt in enumerate(p['parts']):
            t = get_source_text(pt, lang)
            i = source.find(t, pos)
            if i < 0:
                raise ValueError(f"{p['refId']} {lang}: part {k} not found in the unit text")
            pieces.append([i, i + len(t), pt.get('speaker', unit_speaker), k])
            pos = i + len(t)
    else:
        pieces = [[0, len(source), unit_speaker, None]]
    marks = sorted(((position(c, lang, source), j) for j, c in enumerate(p['cites'])))
    out, mk = [], 0
    for start, end, spk, k in pieces:
        cur = start
        while mk < len(marks) and (marks[mk][0] <= end or not source[end:marks[mk][0]].strip()):
            at = sentence_end(source, min(max(marks[mk][0], cur), end), end)
            # a mark followed only by punctuation in this piece reads after it
            if all(ch in PUNCT_ONLY or ch.isspace() for ch in source[at:end]):
                at = end
            if at > cur:
                out.append({'text': source[cur:at], 'speaker': spk, 'part': k})
                cur = at
            out.append({'cite': speak(p['cites'][marks[mk][1]], lang)})
            mk += 1
        if cur < end:
            out.append({'text': source[cur:end], 'speaker': spk, 'part': k})
    while mk < len(marks):
        out.append({'cite': speak(p['cites'][marks[mk][1]], lang)})
        mk += 1
    result = []
    for piece in out:
        if 'text' in piece:
            norm = normalize(piece['text'], lang)
            if not norm or all(ch in PUNCT_ONLY or ch.isspace() for ch in norm):
                continue
            piece = {**piece, 'text': norm}
            if piece['part'] is None:
                del piece['part']
        result.append(piece)
    return result


def process_chapter(book: str, chap: int, lang: str, review: bool = False) -> dict:
    """Build the sidecar dict for one (book, chap, lang). Returns the dict."""
    ch_path = LIB / book / f'chapter-{chap}.json'
    if not ch_path.exists():
        # Some books have _meta.json chapterCount that exceeds actual chapter files
        # (in-progress translations etc). Skip silently.
        return {'sidecar': {}, 'changes': 0, 'skipped': 0, 'diffs': []}
    ch = json.loads(ch_path.read_text())
    # Reviewed, language-specific narration exceptions retain the printed
    # witness in the reader while excluding footnotes/address directories.
    overrides_path = LIB / 'audio' / 'text-overrides' / f'{book}.{lang}.json'
    overrides = {}
    if overrides_path.exists():
        overrides = json.loads(overrides_path.read_text())['chapters'].get(str(chap), {})
        unknown = set(overrides) - {str(p['n']) for p in ch['paragraphs']}
        if unknown:
            raise ValueError(f'Unknown narration references: {sorted(unknown)}')

    out = {}
    changes = 0
    skipped = 0
    diffs = []  # for review mode

    for p in ch['paragraphs']:
        pn = p['n']
        source = get_source_text(p, lang)
        override = overrides.get(str(pn), {})
        if override.get('skip'):
            out[str(pn)] = {'text': '', 'skip': True, 'reason': override['reason']}
            skipped += 1
            continue
        source = override.get('text', source)
        if not source:
            # Skip empty translations
            continue
        # Editorial notes (a caption, a footnote: kind "note") are shown
        # but not read aloud.
        if p.get('kindByLang', {}).get(lang, p.get('kind')) == 'note':
            out[str(pn)] = {'text': '', 'skip': True, 'reason': 'editorial-note'}
            skipped += 1
            continue
        skip = should_skip(book, chap, pn)
        if skip:
            out[str(pn)] = {'text': '', 'skip': True, 'reason': skip_reason(book, chap, pn)}
            skipped += 1
            continue
        normalized = normalize(source, lang)
        # Auto-skip paragraphs that became empty (or just punctuation) after normalization
        # — typically orphaned citations from OCR
        if not normalized or all(c in '.,;:!?…«»"\'-–— 。、，．：；！？（）「」『』' for c in normalized):
            out[str(pn)] = {'text': '', 'skip': True, 'reason': 'empty-after-normalization'}
            skipped += 1
            if review:
                diffs.append((pn, source, '[skipped — orphan citation/punct only]'))
            continue
        entry = {'text': normalized}
        # Paragraphs inside one address: give the normalised text of each
        # part, so the generator voices each as its own paragraph (with the
        # paragraph pause between them) and in its own speaker's voice. The
        # founder's split ruling (2026-12-12) reads every split unit aloud as
        # its parts, not only those where the speaker changes. A reviewed
        # text override replaces the whole unit and wins over its parts.
        parts = p.get('parts') or []
        unit_speaker = p.get('speaker', 'Narrator')
        if parts and 'text' not in override:
            part_texts = [get_source_text(pt, lang) for pt in parts]
            if all(part_texts):
                entry['parts'] = [{'speaker': pt.get('speaker', unit_speaker), 'text': normalize(t, lang)}
                                  for pt, t in zip(parts, part_texts)]
        # A restored edition heading printed before this unit is read
        # aloud before it (founder heading ruling, 2026-12-12).
        # A text override that only cuts the end of the unit (LWTE 1:20–21:
        # its bibliographic footnote) leaves the marks where they were.
        if p.get('cites') and ('text' not in override
                               or get_source_text(p, lang).startswith(override['text'])):
            entry['cited'] = cited_pieces(p, lang, source, unit_speaker, 'parts' in entry)
        heading = p.get('headingBefore') or {}
        heading_text = heading.get('text', '') if lang == 'fr' else (heading.get('i18n') or {}).get(lang, '')
        if heading_text:
            entry['heading'] = normalize(heading_text, lang)
        out[str(pn)] = entry
        if normalized != source:
            changes += 1
            if review:
                diffs.append((pn, source, normalized))

    return {'sidecar': out, 'changes': changes, 'skipped': skipped, 'diffs': diffs}


def write_sidecar(book: str, chap: int, lang: str, sidecar: dict) -> Path | None:
    """Write the sidecar to disk. Returns the path, or None if empty (skipped)."""
    if not sidecar:
        return None
    tts_dir = LIB / book / 'tts'
    tts_dir.mkdir(exist_ok=True)
    path = tts_dir / f'chapter-{chap}.{lang}.json'
    path.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2) + '\n')
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--slug', help='Book slug (default: all books)')
    ap.add_argument('--chapter', type=int, help='Chapter N (default: all chapters)')
    ap.add_argument('--lang', help='Language code (default: all langs)')
    ap.add_argument('--review', action='store_true', help='Print side-by-side diffs')
    ap.add_argument('--review-limit', type=int, default=30, help='Max diffs to print in review mode')
    args = ap.parse_args()

    # Discover books
    if args.slug:
        books = [args.slug]
    else:
        books = sorted(p.name for p in LIB.iterdir()
                       if p.is_dir() and (p / '_meta.json').exists())

    langs = [args.lang] if args.lang else LANGS

    grand_total_changes = 0
    grand_total_skipped = 0
    grand_total_files = 0

    for book in books:
        meta_path = LIB / book / '_meta.json'
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text())
        # Published chapters come from chapterFiles (LWTE 1 and 4 are kept in
        # the data but unpublished); chapterCount is only the fallback.
        chapters = [args.chapter] if args.chapter else (
            [int(c['n']) for c in meta.get('chapterFiles', [])]
            or list(range(1, meta['chapterCount'] + 1)))

        for chap in chapters:
            for lang in langs:
                result = process_chapter(book, chap, lang, review=args.review)
                sidecar = result['sidecar']
                if not sidecar:
                    continue
                path = write_sidecar(book, chap, lang, sidecar)
                grand_total_files += 1
                grand_total_changes += result['changes']
                grand_total_skipped += result['skipped']
                rel_path = path.relative_to(LIB)
                print(f'  {rel_path}: {len(sidecar):4d} paragraphs '
                      f'({result["changes"]} normalized, {result["skipped"]} skipped)')

                if args.review and result['diffs']:
                    print(f'\n    === DIFFS ({len(result["diffs"])} total, showing first {args.review_limit}) ===')
                    for pn, source, normalized in result['diffs'][:args.review_limit]:
                        # Compact one-line view: show only the changed parts via short context
                        src_short = source[:140].replace('\n', ' ')
                        norm_short = normalized[:140].replace('\n', ' ')
                        print(f'    p{pn:3d} SRC : {src_short!r}')
                        print(f'    p{pn:3d} TTS : {norm_short!r}')
                        print()

    print(f'\nTotal: {grand_total_files} sidecar files written, '
          f'{grand_total_changes} paragraphs normalized, '
          f'{grand_total_skipped} paragraphs skipped')


if __name__ == '__main__':
    main()
