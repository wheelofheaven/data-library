"""Build source-hit-1..2.json for appu-woh (CTH 360) from parse_any.py output.

Usage: python3 -I build_a1.py <parsed dir> <kolon.json> <out dir>

Founder rulings 2026-12-23: Appu alone (not CTH 363), two chapters: 1 = the childless man (cols. i-ii), 2 = the two
brothers (cols. iii-iv), with the fragments of unknown place at the end. Copy text: see copyTextRule below. The other
copies are in duplicates[], paired by the edition's clause numbers (kolon.json: numbers and line labels only, read
from the edition's exemplar pages).
"""
import json
import re
import sys

d, kfile, outdir = sys.argv[1:4]
KOL = json.load(open(kfile, encoding="utf-8"))
# copy key: (parsed file, [column labels of parse_all.py output], publication, edition piece or None, script)
F = {"1A": ("KUB 24.8", ["Vs-I", "Vs-II", "Vs-II_b", "Rs-III", "Rs-IV"], "KUB 24.8 + KUB 36.60", "1", "Late New Hittite"),
     "1B": ("KBo 7.18", ["Vs-I", "Vs-", "Vs-II"], "KBo 7.18 (+) KUB 36.59 (+) KBo 19.101", "1", "New Hittite"),
     "1C": ("KBo 26.84", ["x", "Vs-"], "KBo 26.84", "1", "New Hittite"),
     "1D": ("KBo 19.108", ["li-Kol-", "re-Kol-"], "KBo 19.108", "1", "New Hittite"),
     "1E": ("KBo 19.106", ["x"], "KBo 19.106", "1", "New Hittite"),
     "1F": ("KBo 19.107", ["Vs-", "Rs-"], "KBo 19.107 (+) KUB 43.70", "1", "New Hittite"),
     "1G": ("KBo 26.85", ["x"], "KBo 26.85 + KBo 19.102 (+) ABoT 1.48", "1", "New Hittite"),
     "1H": ("CHDS 7.198", ["Vs-I", "Rs-IV"], "CHDS 7.198 (Bo 3627)", "1", "New Hittite"),
     "2A": ("KBo 19.105", ["x"], "KBo 19.105 (+) KBo 19.104", "2", "New Hittite"),
     "3A": ("KBo 26.86", ["x"], "KBo 26.86", "3", "New Hittite"),
     "4A": ("KBo 19.100", ["x"], "KBo 19.100", "4", "date not given"),
     "XA": ("KBo 52.12", ["Rs-IV-"], "KBo 52.12", None, "New Hittite"),
     "XB": ("KBo 65.43", ["x"], "KBo 65.43", None, "New Hittite"),
     "XC": ("DBH 54.15", ["x"], "DBH 54.15", None, "date not given")}
COLS = {"x": "", "Vs-": "obv", "Rs-": "rev", "Vs-I": "I", "Vs-II": "II", "Vs-II_b": "II", "Rs-III": "III", "Rs-IV": "IV", "Rs-IV-": "", "li-Kol-": "l", "re-Kol-": "r"}
COLD = {"": "", "obv": "obv. ", "rev": "rev. ", "I": "i ", "II": "ii ", "III": "iii ", "IV": "iv ", "l": "left col. ", "r": "right col. "}
SIGN = re.compile(r"[A-Za-zÀ-žḪḫ₀-₉0-9]")
norm = lambda s: re.sub(r"\s+", " ", s.replace("′", "'").replace("″", "''")).strip()


def tidy(s):
    s = re.sub(r"\(space\)", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if "]" in s and (s.find("[") < 0 or s.find("[") > s.find("]")):
        s = "[" + s
    s = re.sub(r"\s+(⸣|-(?=\w))", r"\1", s)
    s = re.sub(r"(?:\[\.\.\.\]\s*)+(?=\[\.\.\.)", "", s)  # neighbouring losses of two clauses are one stretch of lost text
    s = re.sub(r"(\.\.\.\])(?:\s*\[\.\.\.\])+", r"\1", s)
    return s.strip()


def kol_lookup(k, lnr, nth):
    """Clause numbers of the nth line labelled `lnr` in edition copy k."""
    want = norm(re.sub(r"^\{€[\d+]+\}\s*", "", lnr))
    hit = [cl for lab, cl in KOL.get("360." + k, []) if norm(lab) == want]
    return hit[min(nth, len(hit) - 1)] if hit else None


def load(k):
    f, cols, pub, pc, script = F[k]
    out = []
    for c in cols:
        for x in json.load(open(f"{d}/{f}__{c}.json", encoding="utf-8")):
            x["k"], x["col"], x["pub"] = k, COLS[c], pub
            if k == "1B" and COLS[c] == "obv":  # "Vs. 10″": TLHdig leaves out the column number
                x["col"] = "I"
            if k == "1C":
                x["col"] = ""
            if c == "Vs-II_b":  # "Vs.II 7", the second half of A ii 7 under its own label
                x["line"] = "7b"
            out.append(x)
    seen = {}
    for x in out:
        x["t"] = tidy(x["translit"])
        x["cl"] = (kol_lookup(k, x["lnr"], seen.get(x["lnr"], 0)) or []) if pc else []
        seen[x["lnr"]] = seen.get(x["lnr"], 0) + 1
        if k == "1D" and x["line"] == "5′":  # TLHdig runs the edition's lines 5′ and 6′ together under this label
            x["cl"] = [158, 159, 160]
    if k == "1B":  # i 10″ between i 9″ and i 10″ (TLHdig numbers two lines 10″)
        order = {"I": 0, "II": 1}
        i = next(n for n, x in enumerate(out) if x["lnr"].startswith("Vs. 10"))
        y = out.pop(i); y["line"] = "10″a"
        j = next(n for n, x in enumerate(out) if x["col"] == "I" and x["line"] == "10″")
        out.insert(j, y)
    return out


ALL = {k: load(k) for k in F}


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    return f"APPU-WOH-{ch}.{x['k']}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    if x["k"].startswith("X"):
        return f"{x['line']} ({x['pub']}, outside the edition)"
    return f"{x['k'][:-1]} {x['k'][-1]} {COLD[x['col']]}{x['line']} ({x['pub']})"


def pick(k, col=None, a=0, b=999):
    L = [x for x in ALL[k] if (col is None or x["col"] == col)]
    return L[a:b]


def cl_range(k, col, lo, hi):
    return [x for x in ALL[k] if x["col"] == col and x["cl"] and lo <= min(x["cl"]) and max(x["cl"]) <= hi]


def byline(*refs):
    out = []
    for r in refs:
        k, ln = r.split()
        out.append(next(x for x in ALL[k] if x["line"] == ln and x["col"] in ("", "l") and SIGN.search(x["t"])))
    return out


COL = "[An unknown number of lines is lost.]"
UNPL = "[The place of this fragment in the text is not known.]"
# (segment id, edition piece label, lacuna text or None, English lacuna, lines)
CH = {
 1: [("the-just-and-the-evil", "1", None, None, pick("1A", "I", 0, 6)),
     ("the-rich-man-of-shudul", "1", None, None, pick("1A", "I", 6)),
     ("the-sun-gods-advice", "1", None, None, pick("1B", "I", 7, 15)),
     ("the-sun-god-and-the-storm-god", "1", None, None, [x for x in pick("1A", "II") if not x["line"].endswith("b")][10:]),
     ("copy-e", "1", COL, COL, pick("1E", None, 0, 6))],
 2: [("the-birth-of-evil", "1", None, None, pick("1A", "III", 1, 11)),
     ("the-birth-of-just", "1", None, None, pick("1A", "III", 11, 15)),
     ("only-in-copy-b", "1", None, None, [x for x in pick("1B", "II") if x["line"] in ("10′", "11′", "12′")]),
     ("the-just-road", "1", None, None, pick("1A", "III", 15)),
     ("the-brothers", "1", None, None, pick("1A", "IV", 0, 33)),
     ("colophon", "1", None, None, pick("1A", "IV", 33)),
     ("before-the-sun-god", "1", COL, COL, byline("1D 1′", "1G 2″", "1G 3″", "1G 4″", "1D 3′", "1G 5″", "1G 6″", "1D 5′", "1G 8″", "1D 7′", "1G 9″", "1G 10″", "1D 9′", "1G 11″", "1D 10′", "1D 11′")),
     ("copy-d-right-column", "1", COL, COL, pick("1D", "r")),
     ("copy-f-end", "1", COL, COL, [x for x in ALL["1F"] if x["cl"] and min(x["cl"]) >= 170]),
     ("fragment-2", "2", UNPL, UNPL, pick("2A", None, 0, 13)),
     ("fragment-2-lower", "2", COL, COL, pick("2A", None, 13)),
     ("fragment-3", "3", UNPL, UNPL, pick("3A")),
     ("fragment-4", "4", UNPL, UNPL, pick("4A")),
     ("fragment-kbo-52-12", "—", UNPL, UNPL, pick("XA")),
     ("fragment-kbo-65-43", "—", UNPL, UNPL, pick("XB")),
     ("fragment-dbh-54-15", "—", UNPL, UNPL, pick("XC"))]}


def split(segs):
    out = []
    for sid, pc, lac, en, L in segs:
        L = [x for x in L if x["words"] and SIGN.search(tidy(x["translit"]))]
        parts, cur = [], []
        for x in L:
            cur.append(x)
            if x["ruling_after"]:
                parts.append(cur); cur = []
        if cur:
            parts.append(cur)
        for i, P in enumerate(parts):
            out.append((sid if i == 0 else f"{sid}-{i + 1}", pc, lac if i == 0 else None, en if i == 0 else None, P))
    return out


CH = {ch: split(s) for ch, s in CH.items()}
chapter_of = {}
for ch, segs in CH.items():
    for s in segs:
        for x in s[4]:
            assert id(x) not in chapter_of, (s[0], x["lnr"])
            chapter_of[id(x)] = ch


def dups(ch, x):
    out = []
    pc = F[x["k"]][3]
    if not pc or not x["cl"]:
        return out
    for k, L in ALL.items():
        if F[k][3] != pc or k == x["k"]:
            continue
        for y in L:
            if not SIGN.search(y["t"]):
                continue
            sh = sorted(set(x["cl"]) & set(y["cl"]))
            if sh:
                out.append({"witness": wit(y), "refId": refid(chapter_of.get(id(y), ch), y), "translit": y["t"], "pairing": "the edition's clause numbers", "sharedClauses": sh})
    return out


FLAG = [("<<", "<<x>> = a superfluous or erased sign; kept as given."), ("(!?)", "(!?) = a corrected sign that is itself doubtful; kept as given."),
        ("(_)", "(_) = TLHdig placeholder for a possible further lost word; kept as given."), ("…(?)", "…(?) = a possible lost word; kept as given."),
        ("[ ]", "[ ] = an empty bracket in TLHdig: the edge is damaged, and the edition marks no text as lost.")]


def flags(x):
    t, f = x["t"], []
    if t.count("[") != t.count("]") or re.search(r"\[[^\]]*\[", t):
        f.append("TLHdig bracket markup is unbalanced on this line; kept as TLHdig has it; for the Hittitologist and photo check.")
    if t.count("⸢") != t.count("⸣"):
        f.append("TLHdig damage markup is unbalanced on this line; kept as given.")
    f += [m for s, m in FLAG if s in t]
    if re.search(r"<[^<>]+>", t) and "<<" not in t:
        f.append("<x> = a sign the scribe omitted, supplied by the edition.")
    for g in x.get("gaps_after") or []:
        f.append(f"TLHdig gap note {'at the head of this line' if g.get('at_head') else 'on or after this line'}: '{g.get('c')}'.")
    return f


LICENSE = ("Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, "
           "CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 360.1–.4. Changes made: markup converted; segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes "
           "(German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.")
total = 0
for ch, segdefs in CH.items():
    segs = []
    for sid, pc, lac, en, L in segdefs:
        L = [x for x in L if x["words"] and SIGN.search(x["t"])]  # a line without signs is no text line
        assert L, sid
        rows = []
        for i, x in enumerate(L):
            r = {"n": x["line"], "refId": refid(ch, x), "translit": x["t"], "cuneiform": (x["cu"] or "").replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),
                 "witness_primary": wit(x), "tlhdigLabel": x["lnr"], "attestation_line": "primary",
                 "editionPiece": (f"CTH 360.{pc}" if pc != "—" else "outside the edition (Konkordanz: CTH 360)"), "script": F[x["k"]][4],
                 "duplicates": dups(ch, x), "broken": x["has_break"], "damaged": x["has_damage"], "editionClauses": x["cl"]}
            rest = [y for y in x["restorations"] if y.replace("(space)", "").strip(" -.…x")]
            r["restored"] = bool(rest)
            if rest:
                r["restorations"] = rest
            lg = [y for y in x["logograms"] if SIGN.search(y["form"])]
            if lg:
                r["logograms"] = lg
            if x["notes"]:
                r["tlhdigNotes"] = [{"n": y.get("n"), "afterText": y["after"], "text_de": y["text"]} for y in x["notes"]]
            if x["ruling_after"]:
                r["ruling_after"] = x["ruling_after"]
            if flags(x):
                r["flags"] = flags(x)
            rows.append(r)
            if x["ruling_after"] and i < len(L) - 1:
                print("RULING INSIDE", ch, sid, wit(x))
        ks = list(dict.fromkeys(x["k"] for x in L))
        nm = lambda x: (f"{x['k'][-1] if not x['k'].startswith('X') else ''} {COLD[x['col']]}{x['line']}".strip())
        head = f"No. {pc}" if pc != "—" else F[L[0]["k"]][0]
        segs.append({"id": sid, "label": f"{head}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"{head}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(F[k][0] for k in ks), "preceding_lacuna": {"type": "damage", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None,
                     "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({F[k][0] for k in F if any(id(x) in chapter_of and chapter_of[id(x)] == ch for x in ALL[k])})
    src = {"type": "hittite-oldest-witness-edition-dependent",
           "composition": f"Appu and His Two Sons (CTH 360), chapter {ch} of 2: " + ("the childless man (cols. i–ii)" if ch == 1 else "the two brothers (cols. iii–iv; fragments)"),
           "order": "The edition's clause order (360.1). The scene before the Sun-god and Ishtar (clauses 151–166) survives in three New Hittite copies, each with half-lines; one line per stretch of text is taken from D or G, whichever adds to the clause, and the rest is in duplicates[]. 360.2, 360.3 and 360.4 and the pieces outside the edition stand at the end; their place is not known.",
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the Konkordanz dates copies B–H, 360.2, 360.3, KBo 52.12 and KBo 65.43 to New Hittite script ('jh.') and copy A (KUB 24.8 + KUB 36.60) to Late New Hittite ('sjh.'); it gives no date for 360.4 and DBH 54.15. An older copy is the copy text where it has a connected stretch of text or is the only witness: B i 1″–8″ (clauses 47–61), E 1′–6′ (82–88), B ii 10′–12′ (105–108, where A leaves out 105–107; they belong between 'lifted' and the naming in A iii 14′), D and G (151–166), D and F (167–173). Elsewhere the older copies keep only scraps of a line; there A, the only copy with running text, is the copy text, and the older scraps are in duplicates[]; a different reading in them is named in the notes.",
           "missing": "Nothing: every line of every copy in the edition is in the TLHdig Beta 0.4 deposit (checked 2026-12-23). The text itself breaks off: A ii 32 ff., the end of col. iii of the older copies and the end of the story are lost. The first tablet of copy A is complete at its end: the colophon (A iv 34) follows A iv 33 directly after a double rule and says the text is not finished; the scene before the Sun-god and Ishtar is known only from D, G and H. No second tablet of copy A is known.",
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_a1.py). Photo check PENDING.",
           "witnesses": {F[k][0]: F[k][2] + f" ({F[k][4]} script)" for k in F if any(chapter_of.get(id(x)) == ch for x in ALL[k])},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 360.1–.4 (exemplar pages, read 2026-12-23): piece, line and clause numbers only; text and translation not copied."],
           "numbering": "refId APPU-WOH-{chapter}.{piece}{copy}[.{column}]:{n}: the edition's piece number and copy letter, column I–IV, obv/rev, or l/r (left/right column), line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″). XA = KBo 52.12, XB = KBo 65.43, XC = DBH 54.15 (outside the edition). TLHdig numbers two lines of B i 10″ (here 10″a, 10″), and splits A ii 7 (here 7, 7b). D 5′ holds the edition's lines 5′ and 6′. editionClauses = the edition's clause numbers; copies are paired by them.",
           "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; : a gloss wedge; determinatives in {}; logograms in capitals.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{u}.xml" for u in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "appu-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
paired = {dd["witness"] for ch in CH for s in CH[ch] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
print("no clause numbers:", [wit(x) for k in F if F[k][3] for x in ALL[k] if not x["cl"] and SIGN.search(x["t"])])
