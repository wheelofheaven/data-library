#!/usr/bin/env python3
"""DMG transliteration of fully vocalised Qur'anic Arabic (Ḥafṣ, Cairo 1924 / Tanzil Uthmani).

Convention (that of quran-woh 1.0.0, e.g. 21:1 "iqtaraba li-n-nāsi ḥisābuhum
wa-hum fī ġaflatin muʿriḍūna"):

* consonants ʾ b t ṯ j ḥ ḫ d ḏ r z s š ṣ ḍ ṭ ẓ ʿ ġ f q k l m n h w y; long
  vowels ā ī ū (dagger alif = ā, small wāw/yāʾ = ū/ī); diphthongs aw, ay;
  shadda doubles the consonant; word-initial hamza is not written.
* full case endings everywhere (no pausal forms, also verse-finally);
  tanwīn -un/-in/-an (also the open and iqlāb-mīm tanwīn forms).
* article: "al-" after a pause, "l-" after a vowel, assimilated before the
  sun letters ("an-nāsi" / "n-nāsi"); Allāh and allaḏī/allaḏīna/allatī are
  written without a hyphen ("allāhu", "llāhi", "llaḏīna").
* hamzat al-waṣl: elided after a vowel (long vowels are still written long,
  "fī l-arḍi", "illā stamaʿūhu"); after a pause or at the start of an ayah it
  is read i- (u- when the stem vowel is u); tanwīn before it takes the helping
  vowel i ("nūḥuni bnahū").
* proclitics are hyphenated: wa- fa- bi- li- ka- la- (emphatic) sa- (future)
  a- (interrogative) yā- (vocative), e.g. "wa-l-arḍi", "a-fa-taʾtūna",
  "bi-mā". bi-/li- before a bare pronoun suffix are not split ("bihī", "lī").
  The proclitic decisions that rules cannot make are in the word lists below,
  built for the quran-woh selection; extend them for new text.
* the imāla of Ḥafṣ in 11:41 مجر۪ىٰها (U+06EA) is written ē ("majrēhā").

Word alignment: the output has exactly as many space-separated words as the
input. Qur'anic pause marks (ۖ ۗ ۚ ۛ ۘ ۙ) and the ḥizb sign ۞, which stand as
separate words in the Tanzil text, become "·"; the end-of-ayah sign with its
number (۝٣٠) becomes "(30)". After a pause mark the next word is read as after
a pause (hamzat al-waṣl pronounced); the word before it keeps its full ending.

Usage:  python3 scripts/arabic_translit.py "ٱقْتَرَبَ لِلنَّاسِ ..."
        python3 scripts/arabic_translit.py --fill quran-woh [--dry-run]
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

CONS = {
    'ب': 'b', 'ت': 't', 'ث': 'ṯ', 'ج': 'j', 'ح': 'ḥ', 'خ': 'ḫ', 'د': 'd', 'ذ': 'ḏ',
    'ر': 'r', 'ز': 'z', 'س': 's', 'ش': 'š', 'ص': 'ṣ', 'ض': 'ḍ', 'ط': 'ṭ', 'ظ': 'ẓ',
    'ع': 'ʿ', 'غ': 'ġ', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n',
    'ه': 'h', 'ة': 't', 'و': 'w', 'ي': 'y', 'ى': 'y',
    'ء': 'ʾ', 'أ': 'ʾ', 'إ': 'ʾ', 'ؤ': 'ʾ', 'ئ': 'ʾ', 'آ': 'ʾ',
}
HAMZA = set('ءأإؤئآ')
SUN = set('تثدذرزسشصضطظلن')
FATHA, DAMMA, KASRA = 'َ', 'ُ', 'ِ'
TANWIN = {'ً': 'an', 'ٌ': 'un', 'ٍ': 'in',
          'ࣰ': 'an', 'ࣱ': 'un', 'ࣲ': 'in'}
VOWEL = {FATHA: 'a', DAMMA: 'u', KASRA: 'i'}
SHADDA, SUKUN = 'ّ', 'ْ'
DAGGER, MADDA, HAMZA_ABOVE, HAMZA_BELOW = 'ٰ', 'ٓ', 'ٔ', 'ٕ'
SILENT = {'۟', '۠'}            # small high rounded / upright rectangular zero
IQLAB = {'ۢ', 'ۭ'}             # small high / low meem
IMALA = '۪'
TATWEEL = 'ـ'
SMALL_WAW, SMALL_YEH = 'ۥ', 'ۦ'
WASLA = 'ٱ'
PAUSE = set('ۖۗۘۙۚۛ۞')
AYAH = '۝'
AR_DIGITS = {chr(0x660 + i): str(i) for i in range(10)}
PRONOUN_SUFFIXES = {'ه', 'هم', 'هما', 'هن', 'ها', 'ك', 'كم', 'كما', 'ي', 'ى', 'نا'}

# Undiacritised keys (hamza seats kept, tatweel/marks dropped).
INTERROGATIVE = {'اتجعل', 'افتاتون', 'ارءيتم', 'انلزمكموها', 'افلا', 'الم'}
EMPHATIC_LA = {'لقد', 'لمن', 'لغفور', 'لازينن', 'لاغوينهم', 'لموعدهم'}
FUTURE_SA = {'سنمتعهم', 'سـاوى', 'ساوى'}
NOT_WA = {'وعدك'}               # stem-initial w-
NOT_FA = {'فضل'}                         # stem-initial f-


def strip_marks(w):
    out = []
    for ch in w:
        if ch == WASLA:
            out.append('ا')
        elif unicodedata.category(ch) == 'Mn' or ch in (TATWEEL, SMALL_WAW, SMALL_YEH) or ch in SILENT:
            continue
        else:
            out.append(ch)
    return ''.join(out)


def units(w):
    """Group a word into [base, marks] units; tatweel+hamza-above becomes a hamza letter."""
    us = []
    for ch in w:
        if unicodedata.category(ch) == 'Mn' or ch in SILENT or ch in IQLAB or ch == IMALA:
            if us:
                us[-1][1].append(ch)
            continue
        us.append([ch, []])
    out = []
    for base, marks in us:
        if base == TATWEEL:
            if HAMZA_ABOVE in marks:
                out.append(['ء', [m for m in marks if m != HAMZA_ABOVE]])
            elif out:
                # tatweel carrying a dagger alif / vowel: attach to previous letter
                out[-1][1].extend(marks)
            continue
        if HAMZA_ABOVE in marks and base in 'اويى':
            base = {'ا': 'أ', 'و': 'ؤ', 'ي': 'ئ', 'ى': 'ئ'}[base]
            marks = [m for m in marks if m != HAMZA_ABOVE]
        elif HAMZA_BELOW in marks and base == 'ا':
            base = 'إ'
            marks = [m for m in marks if m != HAMZA_BELOW]
        out.append([base, marks])
    return out


def vowel_of(marks):
    for m in marks:
        if m in VOWEL:
            return m
    return None


def _ka_prefix(rest):
    """ka- 'like' is a proclitic before the article or a vowelled hamza (كَأَمْثَـٰلِ, كَٱلْجِبَالِ)."""
    us = units(rest)
    if not us:
        return False
    b, m = us[0]
    return b == WASLA or (b in HAMZA and vowel_of(m) is not None)


def segment(word):
    """Split proclitics off a vocalised word. Returns (prefixes, stem)."""
    pre = []
    w = word
    key = strip_marks(word)

    def first(wd):
        us = units(wd)
        return us[0] if us else None

    def drop_first(wd):
        # drop the first base letter with its marks (and a tatweel that only carries a dagger alif)
        i = 1
        while i < len(wd):
            c = wd[i]
            if unicodedata.category(c) == 'Mn' or c in SILENT or c in IQLAB:
                i += 1
            elif c == TATWEEL and i + 1 < len(wd) and wd[i + 1] == DAGGER:
                i += 1
            else:
                break
        return wd[i:]

    if key in INTERROGATIVE:
        pre.append('a')
        w = drop_first(w)
        key = key[1:]
    u = first(w)
    if u and u[0] in 'وف' and FATHA in u[1] and len(key) > 2 and key not in NOT_WA | NOT_FA:
        pre.append('wa' if u[0] == 'و' else 'fa')
        w = drop_first(w)
        key = key[1:]
    u = first(w)
    if u and u[0] == 'ي' and FATHA in u[1] and len(units(w)) > 1 and DAGGER in units(w)[0][1]:
        pre.append('yā')
        w = drop_first(w)
        return pre, w
    u = first(w)
    if u is None:
        return pre, w
    rest = strip_marks(drop_first(w))
    if u[0] == 'ب' and KASRA in u[1] and rest and rest not in PRONOUN_SUFFIXES:
        pre.append('bi'); w = drop_first(w)
    elif u[0] == 'ل' and KASRA in u[1] and rest and rest not in PRONOUN_SUFFIXES:
        pre.append('li'); w = drop_first(w)
        # li- + article: the article's alif is not written (لِلنَّاسِ)
        nu = first(w)
        if nu and nu[0] == 'ل' and not vowel_of(nu[1]):
            w = WASLA + w
        elif nu and nu[0] == 'ل' and SHADDA in nu[1]:
            w = WASLA + w                 # لِلَّذِينَ → li-llaḏīna
    elif u[0] == 'ل' and SUKUN in u[1] and pre and pre[-1] in ('fa', 'wa'):
        pre.append('l'); w = drop_first(w)  # lām al-amr: fa-l-yaʾtinā
    elif u[0] == 'ك' and FATHA in u[1] and _ka_prefix(drop_first(w)):
        pre.append('ka'); w = drop_first(w)
    elif u[0] == 'ل' and FATHA in u[1] and key in EMPHATIC_LA:
        pre.append('la'); w = drop_first(w)
    elif u[0] == 'س' and FATHA in u[1] and key in FUTURE_SA:
        pre.append('sa'); w = drop_first(w)
    return pre, w


def translit_stem(stem, after_pause, has_prefix):
    us = units(stem)
    out = []
    key = strip_marks(stem)
    i = 0
    n = len(us)

    def lengthen(v, long_):
        if out and out[-1] == v:
            out[-1] = long_
        else:
            out.append(long_)

    # --- hamzat al-waṣl / article
    if us and us[0][0] == WASLA:
        allah = key.startswith('الله') and len(us) > 2 and us[1][0] == 'ل' and SHADDA in us[2][1]
        is_article = len(us) > 1 and us[1][0] == 'ل' and not vowel_of(us[1][1]) and not allah
        if allah:
            # Allāh: "allāh…" / "llāh…" without a hyphen (no dagger alif in the Tanzil spelling)
            if after_pause and not has_prefix:
                out.append('a')
            out.append('llā')
            i = 3
        elif is_article:
            if after_pause and not has_prefix:
                out.append('a')
            nxt = us[2] if len(us) > 2 else None
            if nxt and nxt[0] in SUN and SHADDA in nxt[1]:
                out.append(CONS[nxt[0]] + '-')
                nxt[1] = [m for m in nxt[1] if m != SHADDA]
            else:
                out.append('l-')
            i = 2
        else:
            if after_pause and not has_prefix:
                if len(us) > 1 and us[1][0] == 'ل' and SHADDA in us[1][1]:
                    out.append('a')        # allaḏī / allaḏīna / allatī
                else:
                    vs = [vowel_of(m) for _, m in us[2:4]]
                    vs = [v for v in vs if v]
                    out.append('u' if vs and vs[0] == DAMMA else 'i')
            i = 1
        start_idx = i
    else:
        start_idx = 0

    last_an = False          # previous letter carried tanwīn -an (its alif/yāʾ seat is silent)
    imala = False
    while i < n:
        base, marks = us[i]
        initial = i == start_idx
        if any(m in SILENT for m in marks):
            i += 1; continue
        if base == 'ا':
            if not last_an:
                lengthen('a', 'ē' if imala else 'ā')
            i += 1; last_an = False; imala = False; continue
        if base == SMALL_WAW:
            lengthen('u', 'ū'); i += 1; continue
        if base == SMALL_YEH:
            lengthen('i', 'ī'); i += 1; continue
        v = vowel_of(marks)
        tan = next((TANWIN[m] for m in marks if m in TANWIN), None)
        if base in 'وىي' and not v and not tan and SHADDA not in marks:
            prevv = out[-1][-1:] if out else ''
            if last_an and base == 'ى':
                pass                                   # هُدࣰى hudan
            elif DAGGER in marks or (base == 'ى' and prevv == 'a'):
                lengthen('a', 'ē' if imala else 'ā')
            elif SUKUN in marks:
                out.append(CONS[base])
            elif base in 'ىي' and prevv == 'i':
                lengthen('i', 'ī')
            elif base == 'و' and prevv == 'u':
                lengthen('u', 'ū')
            else:
                out.append(CONS[base])
            i += 1; last_an = False; imala = False; continue
        c = CONS.get(base)
        if c is None:
            i += 1; continue
        if base in HAMZA and initial and (v or tan or base in 'أإآ' and SUKUN not in marks):
            c = ''                                     # word-initial hamza is not written
        assimilated = i > 0 and not us[i - 1][1] and us[i - 1][0] in CONS and us[i - 1][0] not in 'اوىي'
        if SHADDA in marks and not (i == 0) and not assimilated:   # a word-initial shadda marks idġām of the previous word's n
            c = c + c
        out.append(c)
        if base == 'إ' and not v and not tan:
            v = KASRA
        if base == 'أ' and not v and not tan and SUKUN not in marks:
            v = FATHA
        if tan:
            out.append(tan)
        elif v:
            if any(m in IQLAB for m in marks):
                out.append(VOWEL[v] + 'n')             # vowel + small mīm = tanwīn (iqlāb)
                tan = VOWEL[v] + 'n'
            else:
                out.append(VOWEL[v])
        if DAGGER in marks:
            lengthen('a', 'ē' if IMALA in marks else 'ā')
        imala = IMALA in marks
        last_an = tan == 'an'
        i += 1
    return ''.join(out)


def translit_word(word, after_pause):
    pre, stem = segment(word)
    body = translit_stem(stem, after_pause, bool(pre))
    if not pre:
        return body
    return '-'.join(pre) + '-' + body.lstrip('-')


def is_token_mark(tok):
    return all(ch in PAUSE for ch in tok)


def translit_text(text):
    text = unicodedata.normalize('NFD', text)
    toks = text.split()
    res = []
    after_pause = True
    for k, tok in enumerate(toks):
        if is_token_mark(tok):
            res.append('·'); after_pause = True; continue
        if tok.startswith(AYAH):
            num = ''.join(AR_DIGITS.get(c, '') for c in tok)
            res.append(f'({num})' if num else '·'); after_pause = True; continue
        w = translit_word(tok, after_pause)
        # waṣla elision across words: a word starting with ٱ after a consonant/tanwīn
        if not after_pause and tok.startswith(WASLA) and res:
            prev = res[-1]
            if prev.endswith(('un', 'in', 'an')) and _prev_had_tanwin(toks[k - 1]):
                res[-1] = prev + 'i'
            elif prev and prev[-1] not in 'aiuāīūē':
                res[-1] = prev + 'i'
        res.append(w)
        after_pause = False
    assert len(res) == len(toks), (text, res)
    return ' '.join(res)


def _prev_had_tanwin(tok):
    return any(m in tok for m in TANWIN) or any(m in tok for m in IQLAB)


def fill(slug, dry):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    n = mism = 0
    for f in sorted(glob.glob(f'{root}/{slug}/chapter-*.json')):
        j = json.load(open(f, encoding='utf-8'))
        for p in j.get('paragraphs', []):
            t = p.get('text', '')
            tr = translit_text(t)
            if len(tr.split()) != len(t.split()):
                mism += 1
            p['translit'] = tr
            n += 1
        if not dry:
            with open(f, 'w', encoding='utf-8') as fh:
                json.dump(j, fh, ensure_ascii=False, indent=2); fh.write('\n')
    print(f'{slug}: {n} paragraphs, word-count mismatches {mism}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('text', nargs='?')
    ap.add_argument('--fill')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.fill:
        fill(a.fill, a.dry_run)
    elif a.text:
        print(translit_text(a.text))
