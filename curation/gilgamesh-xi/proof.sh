#!/bin/bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
cd "$src/../../../films/out/flood-witness"
python3 -B "$src/check.py" > signs.csv
python3 - "$src" <<'PY'
import hashlib,json,sys,subprocess
from pathlib import Path
from fontTools.ttLib import TTFont
doc=json.loads((Path(sys.argv[1])/'bm-35380.json').read_text())
meta=doc['copy']
if hashlib.sha256(Path('haupt2.pdf').read_bytes()).hexdigest()!=meta['sha256']:
    raise ValueError('Unexpected scan')
x,y,w,h=map(str,meta['cropXYWH'])
page=str(meta['page'])
subprocess.run(['pdftoppm','-f',page,'-l',page,'-scale-to',str(meta['scaleTo']),'-x',x,'-y',y,'-W',w,'-H',h,'-png','haupt2.pdf','detail'],check=True)
with TTFont('../../../bifrost/static/fonts/vendor/noto-sans-cuneiform/noto-sans-cuneiform-regular.woff2') as font:
    chars=set(''.join(row['cuneiform'] for row in doc['lines']))-{' '}
    missing=chars-set(map(chr,font.getBestCmap()))
    if missing:raise ValueError(missing)
    font.flavor=None
    font.save('NotoSansCuneiform.ttf')
PY
clang++ -std=c++17 -O2 "$src/proof.cpp" $(pkg-config --cflags --libs cairo freetype2) -o proof
./proof
pdftoppm -scale-to 1000 -png Tablet-XI.pdf proof
