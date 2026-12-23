"""Build source-hit-1..2.json for elkunirsha-woh (CTH 342) from parse_any.py output.

Usage: python3 -I build_e1.py <parsed dir> <kolon.json> <joinmap.json> <out dir>

Founder rulings 2026-12-23: two chapters, 1 = the story (edition 342.1.1, 342.1.2, and KBo 58.253, outside the
edition), 2 = the ritual (the edition's "second version", 342.2, with the joined tablet KBo 53.4+, which also carries
the edition's 342.1.3). The copy 342.1.2 B (KUB 36.37 (+) KUB 31.118) is not in the open TLHdig deposit; its place
is a gap. Copy text per passage = the oldest copy, among copies of one date the fullest; other copies are in
duplicates[], paired by the edition's clause numbers (kolon.json: numbers and line labels only, read from the
edition's exemplar pages).
"""
import json
import re
import sys

d, kfile, jfile, outdir = sys.argv[1:5]
KOL = json.load(open(kfile, encoding="utf-8"))
JMAP = json.load(open(jfile, encoding="utf-8"))
# copy key: (parsed file, [column labels of parse_all.py output], publication, edition piece or None, script)
F = {"1.1A": ("KUB 36.35", ["Vs-I", "Rs-IV"], "KUB 36.35", "1.1", "Late New Hittite"),
     "1.1B": ("KUB 36.34", ["Vs-I", "Vs-II", "Rs-III", "Rs-IV"], "KUB 36.34", "1.1", "New Hittite"),
     "1.2A": ("KUB 12.61", ["Vs-II", "Rs-III"], "KUB 12.61", "1.2", "Late New Hittite"),
     "XA": ("KBo 58.253", ["x"], "KBo 58.253", None, "New Hittite"),
     "2.1B": ("KUB 59.66", ["Vs-II", "Vs-III", "Rs-IV"], "KUB 59.66 (+ KBo 59.225)", "2.1", "New Hittite"),
     "2.1A": ("KUB 60.11", ["Vs-", "Rs-"], "KUB 60.11", "2.1", "Late New Hittite"),
     "XB": ("KBo 59.225", ["Vs-", "Rs-"], "KBo 59.225 (+ KUB 59.66)", None, "New Hittite"),
     "J": ("KBo 53.4+J", ["J"], "KBo 53.4 + KUB 36.38 + KUB 59.65 + CHDS 7.71", "2.2–2.4, 1.3", "New Hittite"),
     "2.5A": ("CHDS 7.159", ["x"], "CHDS 7.159", "2.5", "New Hittite")}
COLS = {"x": "", "J": "", "Vs-": "obv", "Rs-": "rev", "Vs-I": "I", "Vs-II": "II", "Vs-III": "III", "Rs-III": "III", "Rs-IV": "IV"}
COLD = {"": "", "obv": "obv. ", "rev": "rev. ", "I": "i ", "II": "ii ", "III": "iii ", "IV": "iv "}
# the fragments of the joined tablet (TLHdig's €n) and the edition piece each one is in the edition
JFRAG = {"1": ("2.3A", "KBo 53.4"), "2": ("1.3A", "KUB 36.38"), "3": ("2.2A", "KUB 59.65"), "4": ("2.4A", "CHDS 7.71 (Bo 3300)")}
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


def kol_lookup(k, col, line):
    """Clause numbers of line `line` of column `col` (I-IV, obv/rev, '') in edition copy k."""
    want = re.sub(r"\D", "", line)
    for lab, cl in KOL.get(k, []):
        m = re.match(r"(?:(Vs|Rs|lk)\.?\s*(?:Rd\.)?\s*)?([IV]+\s)?\s*(\d+)", lab)
        if not m or m.group(3) != want:
            continue
        c = (m.group(2) or "").strip()
        side = {"Vs": "obv", "Rs": "rev"}.get(m.group(1) or "", "")
        if c == col or (not c and side == col) or (not c and not m.group(1) and col == ""):
            return cl
    return None


def load(k):
    f, cols, pub, pc, script = F[k]
    out = []
    for c in cols:
        for x in json.load(open(f"{d}/{f}__{c}.json", encoding="utf-8")):
            x["k"], x["col"], x["pub"] = k, COLS[c], pub
            out.append(x)
    for x in out:
        x["t"] = tidy(x["translit"])
        if k == "J":
            lab = JMAP[x["line"]]
            x["tlab"] = lab
            fr = re.match(r"\{€([\d+]+)\}\s*(.*)", lab)
            frs, parts = fr.group(1).split("+"), fr.group(2).split("/")
            assert len(frs) == len(parts), lab
            x["jparts"] = []
            for n, p in zip(frs, parts):
                ek, pubn = JFRAG[n]
                mm = re.match(r"(?:(Vs\.|Rs\.|lk\. Rd\.)\s*)?([IV]+\s)?\s*(\d+[′″]*)$", p.strip())
                side, col, ln = mm.group(1) or "", (mm.group(2) or "").strip(), mm.group(3)
                ecol = col or {"Vs.": "obv", "Rs.": "rev", "lk. Rd.": "left edge"}.get(side, "")
                cl = kol_lookup(ek, ecol if ecol != "left edge" else "", ln) if ecol != "left edge" else next((c for l, c in KOL.get(ek, []) if norm(l) == norm("lk. Rd. " + ln)), None)
                x["jparts"].append({"editionCopy": f"CTH 342.{ek[:-1]} {ek[-1]}", "fragment": pubn, "line": p.strip(), "editionClauses": cl or []})
            x["cl"] = []
        elif pc:
            x["cl"] = kol_lookup(k, x["col"], x["line"]) or []
        else:
            x["cl"] = []
    return out


ALL = {k: load(k) for k in F}


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    k = x["k"].replace(".", "-")
    return f"ELKU-WOH-{ch}.{k}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    if x["k"] == "J":
        return f"{x['pub']}, TLHdig line {x['line']} ({x['tlab']})"
    if x["k"].startswith("X"):
        return f"{COLD[x['col']]}{x['line']} ({x['pub']}, outside the edition)".strip()
    return f"{x['k'][:-1]} {x['k'][-1]} {COLD[x['col']]}{x['line']} ({x['pub']})"


def pick(k, col=None, a=0, b=999):
    L = [x for x in ALL[k] if (col is None or x["col"] == col)]
    return L[a:b]


def cl_range(k, col, lo, hi):
    return [x for x in ALL[k] if x["col"] == col and x["cl"] and lo <= min(x["cl"]) and max(x["cl"]) <= hi]


G1 = "[The text between these pieces is lost.]"
COL = "[An unknown number of lines is lost.]"
MISS = ("[Here the edition has a second copy, KUB 36.37 with KUB 31.118, which is not in the open TLHdig data; "
        "about 30 lines of the story are lost to this translation.]")
UNPL = "[The place of this fragment in the text is not known.]"
# (segment id, edition piece label, lacuna text or None, English lacuna, lines)
CH = {
 1: [("ashertu-sends", "1.1", None, None, cl_range("1.1A", "I", 1, 17)),
     ("the-storm-god-refuses", "1.1", None, None, pick("1.1B", "I")),
     ("at-elkunirshas-tent", "1.1", None, None, cl_range("1.1A", "I", 29, 43)),
     ("copy-b-column-ii", "1.1", COL, COL, pick("1.1B", "II")),
     ("copy-b-column-iii", "1.1", COL, COL, pick("1.1B", "III")),
     ("copy-b-column-iv", "1.1", COL, COL, pick("1.1B", "IV")),
     ("the-primeval-gods", "1.1", COL, COL, pick("1.1A", "IV")),
     ("husband-and-wife", "1.2", G1, G1, pick("1.2A", "II", 0, 8)),
     ("ishtar-hears", "1.2", None, None, pick("1.2A", "II", 8)),
     ("the-mother-goddess", "1.2", MISS, MISS, pick("1.2A", "III")),
     ("fragment-kbo-58-253", "—", UNPL, UNPL, pick("XA"))],
 2: [("ritual-column-ii", "2.1", None, None, pick("2.1B", "II")),
     ("the-stars-come", "2.1", COL, COL, pick("2.1B", "III")),
     ("sharrumma-and-hashshushara", "2.1", COL, COL, pick("2.1B", "IV")),
     ("only-in-copy-a", "2.1", None, None, [x for x in pick("2.1A", "rev") if x["cl"] and min(x["cl"]) > 40]),
     ("fragment-kbo-59-225", "—", UNPL, UNPL, pick("XB")),
     ("the-stars-are-washed", "2.2–2.4, 1.3", G1, G1, ALL["J"][:12]),
     ("the-old-woman", "2.2–2.4, 1.3", COL, COL, ALL["J"][12:32]),
     ("left-edge", "2.2–2.4, 1.3", None, None, ALL["J"][32:]),
     ("the-gods-stars", "2.5", G1, G1, pick("2.5A"))]}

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
    if not pc or x["k"] == "J" or not x["cl"]:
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
           "CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 342.1.1–342.2.5. Changes made: markup converted; line labels of the joined "
           "tablet KBo 53.4+ numbered (work/scripts/join_labels.py); segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes "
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
                 "witness_primary": wit(x), "tlhdigLabel": x.get("tlab", x["lnr"]), "attestation_line": "primary",
                 "editionPiece": (f"CTH 342.{pc}" if pc != "—" else "outside the edition (Konkordanz: CTH 342)"), "script": F[x["k"]][4],
                 "duplicates": dups(ch, x), "broken": x["has_break"], "damaged": x["has_damage"], "editionClauses": x["cl"]}
            if x["k"] == "J":
                r["joinParts"] = x["jparts"]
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
        nm = lambda x: (f"line {x['line']}" if x["k"] == "J" else f"{x['k'][-1] if not x['k'].startswith('X') else ''} {COLD[x['col']]}{x['line']}".strip())
        head = f"No. {pc}" if pc != "—" else F[L[0]["k"]][0]
        if L[0]["k"] == "J":
            head = "KBo 53.4+"
        segs.append({"id": sid, "label": f"{head}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"{head}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(F[k][0] for k in ks), "preceding_lacuna": {"type": "damage", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None,
                     "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({F[k][0] for k in F if any(id(x) in chapter_of and chapter_of[id(x)] == ch for x in ALL[k])})
    src = {"type": "hittite-oldest-witness-edition-dependent",
           "composition": f"Elkunirsha and Ashertu (CTH 342), chapter {ch} of 2: " + ("the story (342.1.1, 342.1.2; KBo 58.253)" if ch == 1 else "the ritual (the edition's second version, 342.2; the joined tablet KBo 53.4+ with 342.1.3)"),
           "order": ("The edition's order (342.1.1, then 342.1.2). Within 342.1.1 the copies are placed by the edition's clause numbers: A i, B i where A and B overlap, A i, B ii–iv, A iv. KBo 58.253, outside the edition, stands at the end; its place is not known."
                     if ch == 1 else
                     "The edition's order (342.2.1–342.2.5). The joins made after the edition (Dijkstra 2012, 2016) put 342.2.2 (KUB 59.65), 342.2.3 (KBo 53.4), 342.2.4 (CHDS 7.71 = Bo 3300) and the edition's 342.1.3 (KUB 36.38) on one tablet, read here as TLHdig joins it (KBo 53.4+), in TLHdig's line order. KBo 59.225, an indirect join to KUB 59.66 proposed after the edition, stands after 342.2.1; its place is not known."),
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the Konkordanz dates 342.1.1 B (KUB 36.34), KBo 58.253, 342.2.1 B (KUB 59.66, KBo 59.225), KBo 53.4+ and CHDS 7.159 to New Hittite script ('jh.'), and 342.1.1 A (KUB 36.35), 342.1.2 A (KUB 12.61) and 342.2.1 A (KUB 60.11) to Late New Hittite ('sjh.'). Where copies overlap the older copy is the copy text (1.1 B before 1.1 A; 2.1 B before 2.1 A). The others are in duplicates[].",
           "missing": ("342.1.2 B, KUB 36.37 (+) KUB 31.118 (sjh.), is neither in the TLHdig Beta 0.4 deposit nor elsewhere in it (searched 2026-12-23); its unique clauses (about 21–51 of 342.1.2) are a gap, marked before 1.2 A iii (founder ruling 2026-12-23). Joins after the edition (Konkordanz): KUB 36.35 (+) KUB 36.37 (+) KUB 31.118, so 342.1.1 and 342.1.2 are copies of one composition."
                       if ch == 1 else
                       "The separate files of KUB 36.38, KUB 59.65 and Bo 3300 in the deposit are the same fragments as in KBo 53.4+; they are not used as text."),
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, join_labels.py, build_e1.py). Photo check PENDING.",
           "witnesses": {F[k][0]: F[k][2] + f" ({F[k][4]} script)" for k in F if any(chapter_of.get(id(x)) == ch for x in ALL[k])},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 342.1.1–342.2.5 (exemplar pages, read 2026-12-23): piece, line and clause numbers only; text and translation not copied."],
           "numbering": "refId ELKU-WOH-{chapter}.{piece}{copy}[.{column}]:{n}: the edition's piece number (1.1 written 1-1) and copy letter, column I–IV or obv/rev, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″). XA = KBo 58.253, XB = KBo 59.225 (outside the edition). J = the joined tablet KBo 53.4+, n = TLHdig's line order; TLHdig's own label and the edition copy of each fragment are in tlhdigLabel and joinParts. editionClauses = the edition's clause numbers inside the piece; copies are paired by them.",
           "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; : a gloss wedge; determinatives in {}; logograms in capitals.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{u.replace('KBo 53.4+J', 'KBo 53.4+')}.xml" for u in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "elkunirsha-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
paired = {dd["witness"] for ch in CH for s in CH[ch] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
print("no clause numbers:", [wit(x) for k in F if F[k][3] and k != "J" for x in ALL[k] if not x["cl"] and SIGN.search(x["t"])])
print("join lines without clauses:", [x["tlab"] for x in ALL["J"] if not any(p["editionClauses"] for p in x["jparts"])])
