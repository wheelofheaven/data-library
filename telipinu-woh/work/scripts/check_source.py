"""Independent check: every line's letters in source-hit-N.json against the raw XML text (no use of parse_any.py).
Usage: python3 -I check_source.py <book dir> <XML dir>"""
import glob, json, re, sys
import xml.etree.ElementTree as ET
book, xd = sys.argv[1:3]
F = {"A": "KBo 55.8+", "B": "KBo 34.24+", "C": "KBo 48.246"}
norm = lambda s: re.sub(r"[^A-Za-zÀ-žḪḫ₀-₉ₓ]", "", s).lower()  # case differs only in determinatives (d / D)
lab_of = lambda s: re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
raw = {}
for s, f in F.items():
    root = ET.parse(f"{xd}/{f}.xml").getroot(); cur = None; raw[s] = {}
    def full(e):
        global cur
        tag = e.tag.split("}")[-1]
        if tag == "lb":
            cur = lab_of(e.get("lnr") or ""); raw[s].setdefault(cur, "")
        elif tag in ("AOHeader", "meta"):
            return
        elif tag not in ("note", "gap", "corr") and cur is not None:
            raw[s][cur] += e.text or ""
        for c in e:
            full(c)
            if cur is not None:
                raw[s][cur] += c.tail or ""
    full(root)
bad = n = 0
for p in sorted(glob.glob(book + "/source-hit-*.json")):
    for seg in json.load(open(p))["segments"]:
        for r in seg["lines"]:
            s = r["witness_primary"][0]; lab = lab_of(r["tlhdigLabel"])
            a, b = norm(r["translit"].replace("(space)", "")), norm(raw[s][lab]); n += 1
            if a != b:
                bad += 1; print(r["refId"], "\n  src", a, "\n  xml", b)
print("lines", n, "differences", bad)
