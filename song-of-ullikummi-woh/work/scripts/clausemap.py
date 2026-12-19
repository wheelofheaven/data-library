"""Clause-level map for Song of Ullikummi Tablet I: which TLHdig clause ids
A preserves, restores only, or lacks, and which duplicates preserve them.
Usage: python3 -I clausemap.py <r1 dir>"""
import json, re, sys, collections
d = sys.argv[1]
def load(names): 
    L = []
    for n in names: L += json.load(open(f"{d}/{n}.json", encoding="utf-8"))
    return L
MS = {"A": load(["A1", "A2", "A3", "A4", "AL"]), "B": load(["Bj1", "Bj2", "Bj3"]),
      "C": load(["C1", "C2", "C3", "C4"]), "D": load(["D3"]), "E": load(["E0"])}
# B ids from the unjoined file, line by line
for L, (lab, ids) in zip(MS["B"], json.load(open(f"{d}/Bids.json"))):
    L["clause_ids"] = ids; L["continues_clause_id"] = None
prev = None
for L in MS["B"]:
    if not L["clause_ids"] or (L["words"] and L["words"][0] and prev is not None):
        pass
    prev = L
SIGN = re.compile(r"[A-Za-zÀ-ž₀-₉šḫṣṭŠḪṢṬĝ0-9]")
def word_clauses(L, last):
    """clause id for each word of a line; needs word index positions -> rebuild from clause_ids list order"""
    return None
def analyse(ms):
    out = collections.defaultdict(lambda: {"pres": 0, "rest": 0, "lost": 0, "lines": []})
    inbr = False
    cur = None
    for L in ms:
        ids = L.get("_idpos")
        # parse_any keeps clause_ids without positions; recompute positions from translit is not possible,
        # so attribute the whole line to every id on it (continues + new)
        lineids = ([L["continues_clause_id"]] if L.get("continues_clause_id") else []) + list(L["clause_ids"])
        if not lineids and cur is not None:
            lineids = [cur]
        if L["clause_ids"]:
            cur = L["clause_ids"][-1]
        pres = rest = 0
        for ch in L["translit"]:
            if ch == "[": inbr = True
            elif ch == "]": inbr = False
            elif SIGN.match(ch):
                if inbr: rest += 1
                else: pres += 1
        for i in lineids:
            o = out[i]; o["lines"].append(L["lnr"].strip())
            o["pres"] += pres; o["rest"] += rest
    return out
res = {k: analyse(v) for k, v in MS.items()}
allids = sorted(set().union(*[set(r) for r in res.values()]))
A = res["A"]
rows = []
for i in allids:
    a = A.get(i)
    st = "absent" if not a else ("preserved" if a["pres"] else ("restored-only" if a["rest"] else "lost"))
    dups = {k: res[k][i] for k in "BCDE" if i in res[k]}
    rows.append((i, st, {k: (v["pres"], v["lines"][0], v["lines"][-1]) for k, v in dups.items()}))
json.dump(rows, open(f"{d}/clausemap.json", "w"), ensure_ascii=False)
c = collections.Counter(r[1] for r in rows); print(c)
# runs of A-absent ids with duplicate coverage
run = []
for i, st, dd in rows:
    if st != "preserved":
        print(i, st, {k: v for k, v in dd.items()})
