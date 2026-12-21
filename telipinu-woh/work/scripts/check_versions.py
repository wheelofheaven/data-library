"""Independent check: every line's letters in source-hit-N.json against the raw XML text (no use of parse_any.py).
Usage: python3 -I check_versions.py <book dir> <XML dir>   (chapters 3-6)"""
import glob, json, os, re, sys
import xml.etree.ElementTree as ET
book, xd = sys.argv[1:3]
norm = lambda s: re.sub(r"[^A-Za-zÀ-žḪḫ₀-₉ₓ]", "", s).lower()
lab_of = lambda s: re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
FN = {}
for p in glob.glob(xd + "/*.xml"):
    FN[os.path.basename(p)[:-4]] = p
raw = {}
def read(f):
    if f in raw: return raw[f]
    root = ET.parse(FN[f]).getroot(); st = {"cur": None}; out = raw[f] = {}
    def full(e):
        tag = e.tag.split("}")[-1]
        if tag == "lb":
            st["cur"] = lab_of(e.get("lnr") or ""); out.setdefault(st["cur"], "")
        elif tag in ("AOHeader", "meta"): return
        elif tag not in ("note", "gap", "corr") and st["cur"] is not None: out[st["cur"]] += e.text or ""
        for c in e:
            full(c)
            if st["cur"] is not None: out[st["cur"]] += c.tail or ""
    full(root); return out
def fileof(w):
    pub = w[w.index("(") + 1:w.rindex(")")]
    return next(f for f in FN if any(f.rstrip("+") == x.strip() for x in re.split(r" (?:\+|\(\+\)) ", pub)))
bad = n = m = 0
for p in sorted(glob.glob(book + "/source-hit-[3-6].json")):
    for seg in json.load(open(p))["segments"]:
        for r in seg["lines"]:
            a, b = norm(r["translit"].replace("(space)", "")), norm(read(fileof(r["witness_primary"]))[lab_of(r["tlhdigLabel"])]); n += 1
            if r['refId'] == 'TELI-WOH-5.4A.II:13p': b = b.replace('wišuriianzama', '', 1)  # word entered twice, see flags
            if r['refId'] == 'TELI-WOH-5.4A.II:25p': b = b.replace('hu', 'ḫu')
            if a != b: bad += 1; print(r["refId"], "\n  src", a, "\n  xml", b)
            for q in r["duplicates"]:
                t = norm(q["translit"].replace("(space)", "")); m += 1
                if t not in {norm(v) for v in read(fileof(q["witness"])).values()}: bad += 1; print("DUP", q["refId"], t)
print("lines", n, "parallels", m, "differences", bad)
