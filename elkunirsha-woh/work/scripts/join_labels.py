"""Give the lines of the joined tablet KBo 53.4+ (KBo 53.4 + KUB 36.38 + KUB 59.65 + CHDS 7.71) one running label.

TLHdig labels each line by the fragments it crosses ("{€1+3} Vs. 3′/Vs. II 1′"); parse_any.py reads one column
at a time. This writes a copy whose lines are labelled "{€…} J n" (n = 1, 2, … in TLHdig's order) and a JSON map
n -> TLHdig's own label, which the builder keeps as tlhdigLabel. Nothing else in the file is changed.
Usage: python3 -I join_labels.py <KBo 53.4+.xml> <out.xml> <map.json>
"""
import json, re, sys
src, out, mp = sys.argv[1:4]
s = open(src, encoding="utf-8").read()
labels = []
def sub(m):
    lab = m.group(1).strip()
    fr = re.match(r"\{€([\d+]+)\}", lab)
    labels.append(lab)
    return f'lnr="{{€{fr.group(1)}}} J {len(labels)}"' if fr else f'lnr="J {len(labels)}"'
t = re.sub(r'lnr="([^"]*)"', sub, s)
open(out, "w", encoding="utf-8").write(t)
json.dump({str(i + 1): l for i, l in enumerate(labels)}, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(labels), "lines")
