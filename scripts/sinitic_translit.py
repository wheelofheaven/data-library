#!/usr/bin/env python3
"""Readings for Literary Chinese texts in the WoH library interlinear.

pinyin(text)   Hanyu Pinyin with tone marks (pypinyin), one syllable per
               character, separated by spaces. Punctuation and the
               full-width caesura space are left out. Citation tones: no
               tone sandhi for 一 and 不, no neutral tone (子 zǐ, 了 liǎo).
               Readings of polyphonic characters chosen in context are in
               PINYIN_CONTEXT below. Transcribed Middle Iranian words
               (鳥列弗哇阿富覽, 劫傷怒思, 慕闍, 耶俱孚) are given in plain pinyin
               like everything else; the book's notes identify them.
sino_korean(text)
               Sino-Korean reading (hanja → hangul via the `hanja`
               package's character table), romanised syllable by syllable
               in Revised Romanization and separated by spaces. The
               initial-sound rule (두음법칙) is applied to a syllable that
               begins a word (靈符 yeong bu, 立其堂 ip gi dang) and not
               inside a compound (以來 i rae, 天理 cheon ri); 不 is bu before
               ㄷ/ㅈ (不得 bu deuk). Context-dependent readings
               (則 jeuk, 禮樂 ye ak, 契 seol …) are in KOREAN_CONTEXT.
               Parentheses around the editor's interlinear notes are kept,
               attached to the neighbouring syllable; other punctuation is
               left out.

Both need the packages in a venv:  pip install pypinyin hanja
Usage:  python scripts/sinitic_translit.py --fill <slug> --mode pinyin|korean [--dry-run]
"""
import argparse
import glob
import json
import os
import sys
import unicodedata


def is_han(c):
    o = ord(c)
    return (0x3400 <= o <= 0x9FFF) or (0xF900 <= o <= 0xFAFF) or (0x20000 <= o <= 0x3FFFF)


# ------------------------------------------------------------------ pinyin
# context string -> pinyin for each character of the context
PINYIN_CONTEXT = {
    # transcriptions (readings as in the book's notes)
    '鳥列弗哇阿富覽': 'niǎo liè fú wā ā fù lǎn',
    '耶俱孚': 'yē jù fú',
    '慕闍': 'mù dū',
    # 降 'subdue' xiáng vs. 'descend' jiàng
    '能降黑暗': 'néng xiáng hēi àn',
    '降魔將': 'xiáng mó jiàng',
    '令諸降魔': 'lìng zhū xiáng mó',
    # 將 'general'
    '大將': 'dà jiàng',
    # 爲 'act as, make' wéi
    '爲伴侶': 'wéi bàn lǚ',
    '爲寬泰': 'wéi kuān tài',
    # 應 'answer'
    '應聲': 'yìng shēng',
    # 相 'likeness'
    '上人相': 'shàng rén xiàng',
    # 了 'understand'
    '了彼': 'liǎo bǐ',
    # 𮂶 (禾+升), normalised by CBETA to 科 'prune'
    '𮂶': 'kē',
}
NEUTRAL_FIX = {'zi': 'zǐ', 'le': 'liǎo', 'de': 'dé', 'wa': 'wā', 'me': 'me'}


def _apply_context(chars, readings, table):
    s = ''.join(chars)
    for ctx, val in table.items():
        vals = val.split()
        assert len(vals) == len(ctx), (ctx, val)
        start = 0
        while True:
            k = s.find(ctx, start)
            if k < 0:
                break
            for j, v in enumerate(vals):
                readings[k + j] = v
            start = k + 1
    return readings


def pinyin(text):
    from pypinyin import lazy_pinyin, Style
    chars = [c for c in text if is_han(c)]
    rd = lazy_pinyin(''.join(chars), style=Style.TONE, errors=lambda x: ['?'] * len(x))
    assert len(rd) == len(chars)
    rd = [NEUTRAL_FIX.get(r, r) for r in rd]
    rd = _apply_context(chars, rd, PINYIN_CONTEXT)
    return ' '.join(rd)


# ------------------------------------------------------------ Sino-Korean
KOREAN_CONTEXT = {
    '則': '즉',            # conjunction 'then', not 칙 'rule'
    '星辰': '성신',
    '唇亡': '순망',        # 唇 = popular writing of 脣 'lips'
    '禮樂': '예악',
    '亂神': '난신',        # 怪力亂神 goe ryeok nan sin
    '生契': '생설',        # 契 Xie, Shang ancestor: 설
    '數意': '삭의',        # 數 'often'
    '𠌲': '점',            # read as 漸 (book note to v. 12)
    '旀': '미',            # Idu reduced form of 彌, read like it (Geummidal)
    '六十': '육십',
    '眞臨樂玄': '진임낙현',
    '樂浪': '낙랑',
}
# initial-sound rule: positions (context) where a ㄹ/ㄴ syllable begins a word
WORD_INITIAL = ['立其', '立都', '靈符', '靈艾', '略記', '洛出', '龍感', '龍交', '女登',
                '女身', '履跡', '理之', '理化']

CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
RR_I = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 'ss', '', 'j', 'jj', 'ch', 'k', 't', 'p', 'h']
RR_V = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe', 'yo', 'u', 'wo', 'we',
        'wi', 'yu', 'eu', 'ui', 'i']
RR_F = ['', 'k', 'k', 'k', 'n', 'n', 'n', 't', 'l', 'k', 'm', 'l', 'l', 'l', 'p', 'l', 'm', 'p', 'p',
        't', 't', 'ng', 't', 't', 'k', 't', 'p', 't']


def _parts(h):
    o = ord(h) - 0xAC00
    return o // 588, (o % 588) // 28, o % 28


def _make(i, v, f):
    return chr(0xAC00 + i * 588 + v * 28 + f)


def dooeum(h):
    """Word-initial form: 리→이, 녀→여, 라→나, 로→노 …"""
    i, v, f = _parts(h)
    yv = {2, 3, 6, 7, 12, 17, 20}          # ㅑ ㅒ ㅕ ㅖ ㅛ ㅠ ㅣ
    if i == 5:                             # ㄹ
        return _make(11 if v in yv else 2, v, f)
    if i == 2 and v in yv:                 # ㄴ + i/y
        return _make(11, v, f)
    return h


def rr(h):
    if not ('가' <= h <= '힣'):
        return h
    i, v, f = _parts(h)
    return RR_I[i] + RR_V[v] + RR_F[f]


def hangul_reading(text):
    from hanja.table import hanja_table
    chars = [c for c in text if is_han(c)]
    rd = [hanja_table.get(c, '?') for c in chars]
    s = ''.join(chars)
    for ctx in WORD_INITIAL:
        start = 0
        while (k := s.find(ctx, start)) >= 0:
            rd[k] = dooeum(rd[k]); start = k + 1
    rd = _apply_context(chars, rd, {k: ' '.join(v) for k, v in KOREAN_CONTEXT.items()})
    # 不 → 부 before ㄷ/ㅈ
    for k, c in enumerate(chars):
        if c == '不' and k + 1 < len(rd) and rd[k + 1] != '?' and _parts(rd[k + 1])[0] in (3, 12):
            rd[k] = '부'
    # the first syllable of a line begins a word
    if rd:
        rd[0] = dooeum(rd[0])
    return chars, rd


def sino_korean(text):
    chars, rd = hangul_reading(text)
    out = []
    k = 0
    pend_open = ''
    for c in text:
        if is_han(c):
            out.append(pend_open + rr(rd[k])); pend_open = ''; k += 1
        elif c in '（(':
            pend_open += '('
        elif c in '）)' and out:
            out[-1] += ')'
    return ' '.join(out)


def fill(slug, mode, dry):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fn = pinyin if mode == 'pinyin' else sino_korean
    n = 0
    for f in sorted(glob.glob(f'{root}/{slug}/chapter-*.json')):
        j = json.load(open(f, encoding='utf-8'))
        for p in j.get('paragraphs', []):
            p['translit'] = fn(p['text'])
            n += 1
            if '?' in p['translit']:
                print('UNREAD', p.get('refId'), p['translit'], file=sys.stderr)
        if not dry:
            with open(f, 'w', encoding='utf-8') as fh:
                json.dump(j, fh, ensure_ascii=False, indent=2); fh.write('\n')
    print(f'{slug}: {n} paragraphs ({mode})')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--fill'); ap.add_argument('--mode', choices=['pinyin', 'korean'])
    ap.add_argument('--dry-run', action='store_true'); ap.add_argument('text', nargs='?')
    a = ap.parse_args()
    if a.fill:
        fill(a.fill, a.mode, a.dry_run)
    elif a.text:
        print(pinyin(a.text) if a.mode == 'pinyin' else sino_korean(a.text))
