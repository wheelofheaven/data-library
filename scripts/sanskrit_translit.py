#!/usr/bin/env python3
"""Editorial IAST transliteration for the Vedic books.

devanagari_to_iast(): Devanāgarī (Müller 1854, Weber 1855) -> IAST, word for word.
  Accent marks (U+0951 U+0952 U+0347 U+1CDF) are dropped: the transliteration is
  unaccented; the accents stay in `text`. ꣳ (U+A8F3) -> ṃ; ऽ -> '; । -> |; ॥ -> ||;
  Devanāgarī digits -> 0-9; Weber's line-break hyphen is kept.
aufrecht_to_iast(): Aufrecht 1863 romanization -> IAST with the accents kept:
  ṅ before a sibilant or h -> ṃ, ñ -> ṅ, ç -> ś, sh -> ṣ, ṛi -> ṛ, jn -> jñ, circumflex long vowels -> macron (â -> ā,
  ấ -> ā́), acute and grave kept.
Usage: sanskrit_translit.py <book-dir> [--write]
"""
import json, sys, unicodedata, re, pathlib

V = {'अ':'a','आ':'ā','इ':'i','ई':'ī','उ':'u','ऊ':'ū','ऋ':'ṛ','ॠ':'ṝ','ऌ':'ḷ','ए':'e','ऐ':'ai','ओ':'o','औ':'au'}
M = {'ा':'ā','ि':'i','ी':'ī','ु':'u','ू':'ū','ृ':'ṛ','ॄ':'ṝ','ॢ':'ḷ','े':'e','ै':'ai','ो':'o','ौ':'au'}
C = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ',
  ['k','kh','g','gh','ṅ','c','ch','j','jh','ñ','ṭ','ṭh','ḍ','ḍh','ṇ','t','th','d','dh','n','p','ph','b','bh','m','y','r','l','v','ś','ṣ','s','h','ḷ']))
DROP = {'॑','॒','͇','᳟','॓','॔'}
OTHER = {'ं':'ṃ','ꣳ':'ṃ','ः':'ḥ','ँ':'m̐','ऽ':"'",'॥':'||','।':'|'}
DIG = {chr(0x966+i):str(i) for i in range(10)}

def devanagari_to_iast(s):
    s = unicodedata.normalize('NFC', s)
    out = []; i = 0; pend = False  # pend: a consonant whose inherent a is not yet emitted
    def flush():
        nonlocal pend
        if pend: out.append('a'); pend = False
    while i < len(s):
        ch = s[i]
        if ch in DROP: i += 1; continue
        if ch in C:
            flush(); out.append(C[ch]); pend = True
        elif ch in M:
            pend = False; out.append(M[ch])
        elif ch == '्':
            pend = False
        elif ch in V:
            flush(); out.append(V[ch])
        elif ch in OTHER:
            flush(); out.append(OTHER[ch])
        elif ch in DIG:
            flush(); out.append(DIG[ch])
        elif ch == '़':
            pass
        else:
            flush(); out.append(ch)
        i += 1
    flush()
    return unicodedata.normalize('NFC', ''.join(out))

def aufrecht_to_iast(s):
    s = unicodedata.normalize('NFD', s)
    s = s.replace('̂', '̄')            # circumflex = long -> macron
    s = unicodedata.normalize('NFC', s)
    s = re.sub('ṅ(?=ç|sh|s|h)', 'ṃ', s)          # Aufrecht's ṅ before sibilant/h = anusvāra
    s = s.replace('ñ', 'ṅ')                      # Aufrecht's ñ (before g, word-final) = ṅ
    s = s.replace('ç', 'ś').replace('Ç', 'Ś')
    s = s.replace('sh', 'ṣ').replace('Sh', 'Ṣ')
    s = unicodedata.normalize('NFD', s)
    s = re.sub('ṛi', 'ṛ', s)          # ṛi -> ṛ (keeps a following accent)
    s = re.sub('Ṛi', 'Ṛ', s)
    s = unicodedata.normalize('NFC', s)
    s = s.replace('jn', 'jñ')
    return s

def main():
    book = pathlib.Path(sys.argv[1]); write = '--write' in sys.argv
    for f in sorted(book.glob('chapter-*.json')):
        if not re.fullmatch(r'chapter-\d+\.json', f.name): continue
        d = json.load(open(f)); n = 0
        for p in d['paragraphs']:
            t = p['text']
            if re.search('[ऀ-ॿ]', t):
                tr = devanagari_to_iast(t)
            else:
                tr = aufrecht_to_iast(t)
            if len(t.split()) != len(tr.split()):
                print('WORD COUNT MISMATCH', f.name, p['refId']); continue
            p['translit'] = tr; n += 1
        print(f.name, n, d['paragraphs'][0]['translit'][:110])
        if write: open(f, 'w').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

if __name__ == '__main__':
    main()
