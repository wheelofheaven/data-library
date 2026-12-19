"""Build source-hit-1.json for song-of-ullikummi-woh, Tablet I (CTH 345.I.1),
from parse_any.py output.

Usage: python3 -I build_u1.py <r1 dir> <paras1.json> <out file>

Founder rulings 2026-12-19 (plan-ullikummi.md):
- copy text = exemplar A (KBo 26.58+), TLHdig Beta 0.4, edition-dependent;
- a duplicate line is its own line only where A is lost at that point
  (here: the clause ids A lacks, 20-33, 60-87, 145-164); where two duplicates
  cover the stretch, the fuller one (more preserved signs over the stretch)
  carries the text and the other is a parallel;
- where A and a duplicate both survive, the duplicate goes in duplicates[];
- fills where a duplicate preserves signs TLHdig restores on A (mechanical
  word match, same clause id, same signs once marks are removed).
Pairing is by TLHdig clause id (one series for all copies of the tablet).
Segment labels are structural; the Editor writes sense labels.
"""
import json
import re
import sys

d, paras_f, out = sys.argv[1], sys.argv[2], sys.argv[3]


def load(names):
    L = []
    for n in names:
        L += json.load(open(f"{d}/{n}.json", encoding="utf-8"))
    return L


A = load(["A1", "A2", "A3", "A4", "AL"])
B = load(["Bj1", "Bj2", "Bj3"])
C = load(["C1", "C2", "C3", "C4"])
D = load(["D3"])
E = load(["E0"])
assert (len(A), len(B), len(C), len(D), len(E)) == (153, 72, 92, 56, 7), (len(A), len(B), len(C), len(D), len(E))

# B: clause ids from the unjoined file KUB 33.98.xml (the joined file carries none)
bids = json.load(open(f"{d}/Bids.json"))
assert len(bids) == len(B)
prev = None
for L, (lab, ids, cont) in zip(B, bids):
    assert re.sub(r"[′\s]", "", lab) == re.sub(r"[′\s]", "", L["lnr"].split("}")[-1]), (lab, L["lnr"])
    L["clause_ids"] = ids
    L["continues_clause_id"] = prev if (cont and prev is not None) else None
    if ids:
        prev = ids[-1]


def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


FRAG = {
    "A": {"1": "KBo 26.58", "2": "KUB 33.96", "3": "KUB 17.7", "4": "KUB 33.93", "5": "KUB 36.7a", "6": "KUB 33.95", "7": "KUB 36.7b"},
    "B": {"1": "KUB 33.98", "2": "KUB 36.8", "3": "DBH 54.41"},
    "C": {"4": "KBo 26.61", "1": "KUB 33.102", "2": "KBo 65.129", "3": "KBo 57.228", "5": "KUB 33.104", "6": "KUB 36.9"},
}
SIGLUM_FILE = {"A": "KBo 26.58+", "B": "KUB 33.98+", "C": "KBo 26.61+", "D": "KBo 26.59", "E": "KBo 26.60"}
COLS = {"Vs. I": "i", "Vs. II": "ii", "Rs. III": "iii", "Rs. IV": "iv", "lk. Rd.": "l.e."}
REFCOL = {"Vs. I": "I", "Vs. II": "II", "Rs. III": "III", "Rs. IV": "IV", "lk. Rd.": "LE"}


def colname(L):
    lab = L["lnr"].split("}")[-1].strip()
    if "/" in lab:
        parts = lab.split("/")
        lab = [p for p in parts if re.match(r"\D", p.strip())][0]
    m = re.match(r"(.*?)\s*(\d+[a-z]?[′″]*)$", lab.strip())
    return m.group(1).strip()


def pid(label):
    return label.replace("′", "p").replace("″", "pp")


def refid(sig, L):
    c = colname(L)
    pre = "ULLI-WOH-1" + ("" if sig == "A" else sig)
    return f"{pre}.{REFCOL.get(c, 'X')}:{pid(L['line'])}"


def witness(sig, L):
    c = COLS.get(colname(L), "")
    m = re.match(r"\{€([\d+]+)\}", L["lnr"].strip())
    pieces = [FRAG[sig][x] for x in m.group(1).split("+")] if (m and sig in FRAG) else []
    s = f"{sig} {c} {L['line']}".replace("  ", " ")
    if pieces:
        s += f" ({' + '.join(pieces)}" + (f"; the piece's own line {L['ownLine']}" if L["ownLine"] != L["line"] and "/" in L["lnr"] else "") + ")"
    else:
        s += f" ({SIGLUM_FILE[sig]})"
    return s


# ---------- paragraphs from the edition pages (numbers only)
paras = json.load(open(paras_f, encoding="utf-8"))


def norm_lab(x):
    return re.sub(r"[\s.′']", "", x)


PARA = {sig: {norm_lab(l): p.replace("''", "″").replace("'", "′") for p, l in paras[sig]} for sig in "ABC"}


def para_of(sig, L):
    lab = L["lnr"].split("}")[-1].strip()
    lab = lab.split("/")[0] if "/" in lab and re.match(r"\D", lab) else lab
    return PARA.get(sig, {}).get(norm_lab(lab))


# ---------- word-level fills
SIGNCH = re.compile(r"[A-Za-zÀ-žḪḫŠšṢṣṬṭ₀-₉0-9]")


def sign_states(words):
    """per word: list of (sign, restored?) with signs split on - . and spaces; damage marks ignored"""
    out, inbr = [], False
    for w in words:
        signs, cur, r = [], "", False
        for ch in w + "-":
            if ch == "[":
                inbr = True
            elif ch == "]":
                inbr = False
            elif ch in "-. ":
                if cur:
                    signs.append((cur, r))
                cur, r = "", False
            elif SIGNCH.match(ch) or ch in "{}":
                cur += ch
                r = r or (inbr and SIGNCH.match(ch) is not None)
        out.append(signs)
    return out


def word_states(words):
    """for each word: (normalized form, restored sign-char count, preserved sign-char count)"""
    out, inbr, indm = [], False, False
    for w in words:
        opens_in_break, opens_in_dmg = inbr, indm
        rest = pres = 0
        for ch in w:
            if ch == "⸢":
                indm = True
            elif ch == "⸣":
                indm = False
            if ch == "[":
                inbr = True
            elif ch == "]":
                inbr = False
            elif SIGNCH.match(ch):
                rest += inbr
                pres += not inbr
        nf = re.sub(r"[\[\]⸢⸣*!?()]|<<|>>|[<>]", "", w)
        shown = ("⸢" if opens_in_dmg else "") + ("[" if opens_in_break else "") + w
        shown += ("]" if inbr else "") + ("⸣" if indm else "")  # a cut-out word shows its marks closed
        out.append((nf, rest, pres, shown))
    return out


DUPS = {"B": B, "C": C, "D": D, "E": E}
byid = {}
for sig, Ls in DUPS.items():
    for L in Ls:
        for i in ids_of(L):
            byid.setdefault(i, []).append((sig, L))


def sep(x):
    """compare signs only: word, sign and logogram separators removed"""
    return re.sub(r"[\s.\-]", "", x)


def fills_for(L, used_as_text=None):
    out, cands = [], {}
    ws = word_states(L["words"])
    wss = sign_states(L["words"])
    seen = set()
    for sig, DL in [x for i in ids_of(L) for x in byid.get(i, [])]:
        if id(DL) in seen:
            continue
        seen.add(id(DL))
        dws0 = word_states(DL["words"])
        dss0 = sign_states(DL["words"])
        # also a run of two words of the copy against one word of A (e.g. B writes "GIŠ {d}INANNA" apart)
        dws = [x + (ss,) for x, ss in zip(dws0, dss0)] + [(x[0] + " " + y[0], x[1] + y[1], x[2] + y[2], x[3] + " " + y[3], sx + sy)
                                                         for x, y, sx, sy in zip(dws0, dws0[1:], dss0, dss0[1:])]
        for k, ((nf, rest, pres, raw), ss) in enumerate(zip(ws, wss)):
            if rest == 0 or len(nf) < 2:
                continue
            for dnf, drest, dpres, draw, dss in dws:
                # a fill: same signs, and at least one sign restored on A is preserved on the copy
                if [x for x, _ in dss] == [x for x, _ in ss] and any(ra and not rd for (_, ra), (_, rd) in zip(ss, dss)):
                    cands.setdefault(k, []).append((drest, -dpres, sig, DL, draw, raw))
                    break
    # per word of A, the copy that preserves the most of it (fewest restored signs); ties: siglum order
    for k in sorted(cands):
        best = min(c[0] for c in cands[k])
        for drest, _, sig, DL, draw, raw in sorted(cands[k], key=lambda c: (c[0], c[1], c[2])):
            if drest == best:
                out.append({"witness": witness(sig, DL), "refId": refid(sig, DL), "translit": draw,
                            "closes": f"{raw} (A): signs TLHdig restores on A are preserved on {sig} as {draw}"})
    return out


# ---------- A's lost stretches and the duplicate that carries each
A_IDS = {i for L in A for i in ids_of(L)}
RUNS = [  # (first id, last id, siglum carrying the text) - fuller duplicate by preserved signs (clausemap.py)
    (20, 28, "B"), (29, 33, "C"), (60, 87, "C"), (145, 164, "C"),
]
for a, b, sig in RUNS:
    assert not any(i in A_IDS for i in range(a, b + 1))


def run_lines(a, b, sig):
    return [L for L in DUPS[sig] if any(a <= i <= b for i in ids_of(L))]


def flags_for(L, sig):
    f = []
    t = L["translit"]
    if t.count("⸢") != t.count("⸣"):
        f.append("TLHdig damage markup is unbalanced on this line; kept exactly as TLHdig has it; for the Hittitologist and photo check.")
    if "<<" in t:
        f.append("<<x>> = TLHdig 〈〈x〉〉 (or surpl), a superfluous or erased sign; kept as given.")
    elif "<" in t:
        f.append("<x> = TLHdig 〈x〉, a sign the scribe omitted, supplied by the edition.")
    if "*" in t:
        f.append("*x* = TLHdig Rasur brackets (ras_in/ras_fin): signs written over an erasure; kept as given.")
    if "˽" in t:
        f.append("˽ = TLHdig's joining mark between two Akkadograms written as one unit; kept as given.")
    if "(_)" in t:
        f.append("(_) = TLHdig placeholder for a possible further lost word; kept as given.")
    if "(space)" in t:
        f.append("(space) = TLHdig <space/> inside a lost stretch: TLHdig's estimate of the width of the gap, not uninscribed surface; it restores nothing.")
    if "(!?)" in t:
        f.append("(!?) = TLHdig corr c=\"!?\": a corrected sign that is itself doubtful; kept as given.")
    if "…(?)" in t:
        f.append("…(?) = TLHdig's lost-word placeholder with a '?' correction: a possible lost word; kept as given.")
    for g in L.get("gaps_after") or []:
        n_w = len(L["words"])
        aw = g.get("after_word", n_w)
        if g.get("at_head"):
            where = "at the head of this line"
        elif g.get("t") == "line":
            where = "after this line"
        else:
            where = f"on this line, after {L['words'][aw - 1]}" + (" (at the line's end)" if aw >= n_w else "")
        f.append(f"TLHdig gap note {where}: '{g.get('c')}'.")
    for p in L.get("paragraph_labels") or []:
        f.append(f"TLHdig paragraph label on this line: '{p}'.")
    return f


def row(L, sig, att):
    r = {"n": L["line"], "refId": refid(sig, L), "translit": L["translit"], "cuneiform": L["cu"],
         "witness_primary": witness(sig, L), "tlhdigLabel": L["lnr"], "attestation_line": att,
         "editionParagraph": para_of(sig, L), "duplicates": [],
         "broken": L["has_break"], "damaged": L["has_damage"],
         "editionLines": ([L["continues_clause"]] if L.get("continues_clause") else []) + L["clauses"] if sig in ("A", "C") else [],
         "tlhdigClauseIds": ids_of(L)}
    rest = [x for x in L["restorations"] if x.replace("(space)", "").strip(" -.…x")]
    r["restored"] = bool(rest)
    if rest:
        r["restorations"] = rest
    if L["logograms"]:
        r["logograms"] = L["logograms"]
    if L["notes"]:
        r["tlhdigNotes"] = [{"n": nt.get("n"), "afterText": nt["after"], "text_de": nt["text"]} for nt in L["notes"]]
    if L["ruling_after"]:
        r["ruling_after"] = L["ruling_after"]
    fl = flags_for(L, sig)
    if fl:
        r["flags"] = fl
    return r


def add_parallels(r, L, sig, exclude=()):
    seen = set()
    for i in ids_of(L):
        for dsig, DL in byid.get(i, []):
            if dsig == sig or id(DL) in seen or id(DL) in exclude:
                continue
            seen.add(id(DL))
            r["duplicates"].append({"witness": witness(dsig, DL), "refId": refid(dsig, DL), "translit": DL["translit"],
                                    "pairing": "TLHdig clause id", "sharedClauseIds": sorted(set(ids_of(DL)) & set(ids_of(L)))})


Amap = {(colname(L), L["line"]): L for L in A}

# ---------- segments
SEGS = [  # id, kind, spec, structural label
    ("i-p1", "A", ("Vs. I", 1, 8), "§ 1, A i 1–8 (the opening of the song)"),
    ("i-p2", "A", ("Vs. I", 9, 19), "§ 2, A i 9–19 (column I of A breaks off)"),
    ("i-gap", "run", [(20, 28, "B"), (29, 33, "C")], "§ 2 (end) and § 3, where A is lost: B i 15–22, then C i 24–29"),
    ("ii-p4", "A", ("Vs. II", 5, 8), "§ 4′, A ii 5–8 (A ii 1–4 are lost)"),
    ("ii-p5", "A", ("Vs. II", 9, 30), "§ 5′, A ii 9–30 (column II of A breaks off)"),
    ("ii-gap", "run", [(60, 87, "C")], "§ 5′ (end) and § 6′, where A is lost: C ii 18–37"),
    ("iii-p7", "A", ("Rs. III", 1, 9), "§ 7″, A iii 1–9"),
    ("iii-p8", "A", ("Rs. III", 10, 25), "§ 8″, A iii 10–25"),
    ("iii-p9", "A", ("Rs. III", 26, 36), "§ 9″, A iii 26–36"),
    ("iii-p10", "A", ("Rs. III", 37, 45), "§ 10″, A iii 37–45"),
    ("iii-p11", "A", ("Rs. III", 46, 48), "§ 11″, A iii 46–48 (column III of A ends)"),
    ("iii-gap", "run", [(145, 164, "C")], "§ 11″ (end), § 12″ and § 13″ (start), where A is lost: C iii 4–21"),
] + [
    (f"iv-p{n}", "A", ("Rs. IV", x, y), f"§ {n}″, A iv {x}–{y}" + (" (column IV ends)" if y == 58 else ""))
    for n, x, y in [(13, 1, 5), (14, 6, 12), (15, 13, 19), (16, 20, 21), (17, 22, 26), (18, 27, 32), (19, 33, 36),
                    (20, 37, 40), (21, 41, 50), (22, 51, 54), (23, 55, 58)]
] + [("le-p24", "A", ("lk. Rd.", 1, 2), "§ 24″, A left edge 1–2 (the colophon)")]

LACUNA = {
    "ii-p4": "A gap of unknown length: no copy preserves the text between § 3 and the paragraph the edition numbers § 4′.",
    "iii-p7": "A gap of unknown length: no copy preserves the text between § 6′ and the paragraph the edition numbers § 7″.",
}

segs = []
used = set()
for sid, kind, spec, label in SEGS:
    seg = {"id": sid, "label": label, "preceding_lacuna": None, "lines": []}
    if sid in LACUNA:
        seg["preceding_lacuna"] = {"type": "damage", "text": LACUNA[sid], "approx_lines_missing": None,
                                   "i18n": {"en": "[A gap of unknown length.]"}}
    if kind == "A":
        col, x, y = spec
        seg["editionParagraph"] = label.split(",")[0]
        for n in range(x, y + 1):
            L = Amap[(col, str(n))]
            fills = fills_for(L)
            r = row(L, "A", "primary-with-fills" if fills else "primary")
            add_parallels(r, L, "A")
            if fills:
                r["fills"] = fills
            if (col, n) == ("Vs. II", 18):
                r.setdefault("flags", []).append(
                    "Clause 47 is not in A: the edition marks it 'Kolon fehlt in A' at this line (A ii 18 runs from clause 46 to 48). "
                    "B ii 3 and C ii 5 have it ('Impaluri, …these words…'); it is a variant of A, not a break, so it is given in duplicates[], not as a line.")
                for sig, DL in [("B", B[bi]) for bi, Lb in enumerate(B) if 47 in ids_of(Lb)] + \
                               [("C", Lc) for Lc in C if 47 in ids_of(Lc)]:
                    if not any(dp["refId"] == refid(sig, DL) for dp in r["duplicates"]):
                        r["duplicates"].append({"witness": witness(sig, DL), "refId": refid(sig, DL), "translit": DL["translit"],
                                                "pairing": "TLHdig clause id", "sharedClauseIds": [47],
                                                "note": "carries clause 47, which A lacks"})
            seg["lines"].append(r)
    else:
        seg["editionParagraph"] = None
        seg["witness"] = "+".join(sorted({s for *_, s in spec}))
        for a, b, sig in spec:
            for L in run_lines(a, b, sig):
                if id(L) in used:
                    continue
                used.add(id(L))
                r = row(L, sig, f"duplicate-{sig}-in-A-gap")
                r["inAGap"] = {"clauseIds": [i for i in ids_of(L) if a <= i <= b],
                               "basis": f"A lacks clause ids {a}–{b}; {sig} carries them (fuller copy over the stretch, by preserved signs)"}
                add_parallels(r, L, sig)
                seg["lines"].append(r)
    segs.append(seg)

# checks
Aout = [r for s in segs for r in s["lines"] if r["refId"].startswith("ULLI-WOH-1.")]
assert len(Aout) == 153 and len({r["refId"] for r in Aout}) == 153
rows = [r for s in segs for r in s["lines"]]
assert len({r["refId"] for r in rows}) == len(rows)
for r in rows:
    if r["refId"].startswith("ULLI-WOH-1.") and r["editionParagraph"]:
        pass
seg_para_mismatch = [(s["id"], r["refId"], r["editionParagraph"]) for s in segs if s.get("editionParagraph")
                     for r in s["lines"] if r["editionParagraph"] != s["editionParagraph"]]
assert not seg_para_mismatch, seg_para_mismatch[:5]

src = {
    "type": "hittite-oldest-witness-edition-dependent",
    "composition": "Song of Ullikummi (CTH 345.I.1), Tablet I, exemplar A, with the lines of B and C where A is lost",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness): all Hittite copies of Tablet I are New Hittite; exemplar A (KBo 26.58+), the fullest, is the copy text. By founder ruling 2026-12-19 a duplicate's line is given as its own line only where A is lost (clause ids 20–33, 60–87, 145–164); where B and C both cover such a stretch the fuller copy carries the text and the other is a parallel; where A and a duplicate both survive, the duplicate is in duplicates[]; fills mark signs TLHdig restores on A that a duplicate preserves.",
    "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 345.I.1, 2009). Sign values, break marks, damage marks and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_u1.py). Photo check against the Mainz Fotoarchiv PENDING.",
    "witnesses": {
        "A": "CTH 345.I.1.A = KBo 26.58+: KBo 26.58 (€1) + KUB 33.96 (€2) + KUB 17.7 (€3) + KUB 33.93 (€4) + KUB 36.7a (€5) + KUB 33.95 (€6) + KUB 36.7b (€7). Ḫattuša; New Hittite script. Colophon on the left edge: 'Tablet 1 of the song of Ullikummi'.",
        "B": "CTH 345.I.1.B = KUB 33.98 (€1) + KUB 36.8 (€2) + DBH 54.41 (€3, a join newer than the 2009 edition). New Hittite. Text from TLHdig's joined file KUB 33.98+.xml; clause ids from its unjoined file KUB 33.98.xml (the joined file carries none; one corrupt attribute in the unjoined file was repaired in a scratch copy before reading; text not used from it).",
        "C": "CTH 345.I.1.C = KUB 33.102 (€1) + KBo 65.129 (€2) + KBo 57.228 (€3) (+) KBo 26.61 (€4) (+) KUB 33.104 (€5) + KUB 36.9 (€6). New Hittite. Colophon 'Tablet 1 of Ullikummi'.",
        "D": "CTH 345.I.1.D: in TLHdig only KBo 26.59 (column III, 56 lines, clause ids 182–238), all within A; parallels only. KUB 33.92 iv belongs to Tablet II (C).",
        "E": "CTH 345.I.1.E = KBo 26.60 (7 lines, clause ids 98–107), within A; parallels only.",
    },
    "readingAids": [
        "cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged; a reading aid back-rendered from the transliteration, not a facsimile.",
        "E. Rieken et al., hethiter.net/: CTH 345.I.1 (exemplar pages A, B, C): paragraph numbers and the note 'Kolon fehlt in A' only (read 2026-12-19); text and translation not copied.",
        "H.G. Güterbock, JCS 5 (1951) 135–161, JCS 6 (1952) 8–42: US public domain by non-renewal (checked 2026-12-19); not yet in hand; collation aid only.",
    ],
    "numbering": "refId ULLI-WOH-1.{col}:{n} = exemplar A, column (I, II, III, IV, LE = left edge), line n as numbered in TLHdig Beta 0.4 (frozen). ULLI-WOH-1B.{col}:{n} / ULLI-WOH-1C.{col}:{n} = lines of B / C (C's line numbers are TLHdig's column numbers; the piece's own number stays in tlhdigLabel and witness_primary). editionLines = the edition's line numbers (TLHdig clb nr), where TLHdig gives them (A, C). tlhdigClauseIds = TLHdig's clause ids (clb id), one series for every copy of Tablet I; all pairing is by these ids. editionParagraph = the edition's §. Segment labels are structural; sense labels are written by the Editor.",
    "notation": "As the Song of Emergence: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … TLHdig lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; <<x>> superfluous or erased; *x* written over an erasure (TLH Rasur brackets); (space) TLHdig <space/>; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
    "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 345.I.1. Changes made: markup converted; segments, gap lines, parallels, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.",
    "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
    "fetchedAt": "2026-12-19 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
    "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 345_XML_MYTH/{f}.xml" for f in ["KBo 26.58+", "KUB 33.98+", "KUB 33.98", "KBo 26.61+", "KBo 26.59", "KBo 26.60"]],
}
doc = {"schemaVersion": 1, "bookSlug": "song-of-ullikummi-woh", "chapter": 1,
       "composition": src["composition"], "source": src, "segments": segs}
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"segments {len(segs)} lines {len(rows)} (A {len(Aout)}, gap lines {len(rows) - len(Aout)}) restored {sum(r['restored'] for r in rows)} "
      f"with fills {sum(1 for r in rows if r.get('fills'))} fills {sum(len(r.get('fills', [])) for r in rows)} "
      f"flags {sum(1 for r in rows if r.get('flags'))} parallels {sum(len(r['duplicates']) for r in rows)}")
for s in segs:
    print(s["id"], len(s["lines"]), s["lines"][0]["refId"], "..", s["lines"][-1]["refId"], s.get("editionParagraph"))
