"""Validate the provisional hand-copy transcription and export a sign index."""
import csv
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from translit_to_cuneiform import OSL_PATH, parse_osl

def tokens(word):
    return re.findall(r'\{[^}]+\}|[^{}-]+', word)

def value(token):
    indices = str.maketrans({'á':'a2', 'é':'e2', 'ú':'u2', 'ì':'i3', 'ù':'u3', 'ḫ':'h'})
    return token.strip('{}').lower().translate(indices)

def check():
    doc = json.loads(Path(__file__).with_name('bm-35380.json').read_text())
    readings, names, _ = parse_osl(OSL_PATH)
    edition = json.loads((ROOT/'gilgamesh-woh/tablet-11.json').read_text())
    refs = {line['refId'] for line in edition['tablets'][0]['lines']}
    result = []
    for n, line in enumerate(doc['lines'], 19):
        ref = line['refId']
        if ref != f'GILG-WOH-11:{n}' or ref not in refs:
            raise ValueError(ref)
        vals = [tokens(word) for word in line['transliteration'].split()]
        groups = line['cuneiform'].split()
        if list(map(len, vals)) != list(map(len, groups)):
            raise ValueError(f'{ref}: word segmentation')
        signs = line['signs'].split()
        bounds = line['x']
        if not (len(signs) == len(bounds)-1 == sum(map(len, groups))
                and bounds == sorted(set(bounds)) and 0 <= bounds[0] < bounds[-1] <= doc['copy']['cropXYWH'][2]
                and 0 <= line['y'][0] < line['y'][1] <= doc['copy']['cropXYWH'][3]):
            raise ValueError(f'{ref}: geometry')
        i = 0
        for word, (syllables, letters) in enumerate(zip(vals,groups), 1):
            for token, glyph in zip(syllables,letters):
                # Explicit sign IDs determine the encoding. Readings only
                # cross-check values, never supply absent or ambiguous text.
                if names.get(signs[i]) != glyph or readings.get(value(token)) != glyph:
                    raise ValueError((ref,i+1,token,signs[i],glyph))
                result.append([ref,doc['witness'],doc['column'],line['row'],word,i+1,
                               token,signs[i],glyph,f'U+{ord(glyph):05X}',bounds[i],bounds[i+1],
                               *line['y'],doc['status']])
                i += 1
    if len(doc['lines']) != 6 or len(result) != 73:
        raise ValueError('Unexpected scope of the pilot')
    return result

if __name__ == '__main__':
    rows = check()
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('refId,witness,column,row,word,position,reading,osl,glyph,codepoint,x0,x1,y0,y1,status'.split(','))
    out.writerows(rows)
