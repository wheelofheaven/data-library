"""Build source-hit-2.json for song-of-ullikummi-woh, Tablet II (CTH 345.I.2),
from parse_any.py output.

Usage: python3 -I build_u2.py <r2 dir> <paras2.json> <out file>

Founder rulings 2026-12-19 (plan-ullikummi.md), as for Tablet I:
- copy text = exemplar A (KBo 26.64+), TLHdig Beta 0.4, edition-dependent;
- a duplicate line is its own line only where A is lost at that point
  (here: clause ids 1-9, the opening, on B i 1'-8');
- where A and a duplicate both survive, the duplicate goes in duplicates[];
- clauses A does not have although its text runs on (edition: 'Kolon fehlt
  in A', 'Die Kola 45-54 sind in A nicht vorhanden') are variants, given in
  duplicates[] of the A line where they would stand, not as lines;
- fills where a duplicate preserves signs TLHdig restores on A (sign by sign).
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
B = load(["B1"])
C = load(["C4"])
assert (len(A), len(B), len(C)) == (121, 8, 23), (len(A), len(B), len(C))

def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


FRAG = {
    "A": {"1": "KBo 26.64", "2": "KUB 33.87", "3": "KUB 36.12", "4": "KUB 33.113", "5": "KUB 36.14"},
}
SIGLUM_FILE = {"A": "KBo 26.64+", "B": "KUB 36.13", "C": "KUB 33.92"}
COLS = {"Vs. I": "i", "Vs. II": "ii", "Rs. III": "iii", "Rs. IV": "iv", "lk. Rd.": "l.e."}
REFCOL = {"Vs. I": "I", "Vs. II": "II", "Rs. III": "III", "Rs. IV": "IV", "lk. Rd.": "LE"}


def colname(L):
    lab = L["lnr"].split("}")[-1].strip()
    if "/" in lab:
        parts = lab.split("/")
        lab = [p for p in parts if re.match(r"\D", p.strip())][0]
    m = re.match(r"(.*?)\s*(\d+[a-z]?[′″]*)$", lab.strip())
    return m.group(1).strip() if m else lab.strip()  # "lk. Rd." (KBo 26.64+) has no line number


def pid(label):
    return label.replace("′", "p").replace("″", "pp")


def refid(sig, L):
    c = colname(L)
    pre = "ULLI-WOH-2" + ("" if sig == "A" else sig)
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
    return re.sub(r"[\s.′']", "", x).lower()


def primes(p):
    m = re.match(r"(§ \d+)('*)$", p)
    n = len(m.group(2))
    return m.group(1) + ({0: "", 1: "′", 2: "″", 3: "‴"}.get(n) or "′" * n)


PARA = {sig: {norm_lab(l): primes(p) for p, l in paras[sig]} for sig in "ABC"}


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


DUPS = {"B": B, "C": C}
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
    (1, 9, "B"),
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
         "editionLines": ([L["continues_clause"]] if L.get("continues_clause") else []) + L["clauses"],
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


Amap = {(colname(L), int(re.match(r"\d+", L["line"]).group())): L for L in A}
assert len(Amap) == len(A)

# ---------- segments (the edition's paragraphs; primes count its unknown gaps)
SEGS = [  # id, kind, spec, structural label
    ("b-p1", "run", [(1, 1, "B")], "§ 1′, B i 1′ (the opening of the tablet is lost; A is lost here)"),
    ("b-p2", "run", [(2, 9, "B")], "§ 2′, B i 2′–8′ (A is lost here; B breaks off)"),
    ("i-p3", "A", ("Vs. I", 1, 1), "§ 3″, A i 1′"),
    ("i-p4", "A", ("Vs. I", 2, 13), "§ 4″, A i 2′–13′"),
    ("i-p5", "A", ("Vs. I", 14, 28), "§ 5″, A i 14′–28′"),
    ("i-p6", "A", ("Vs. I", 29, 42), "§ 6″, A i 29′–42′ (column I of A breaks off)"),
    ("ii-p7", "A", ("Vs. II", 1, 4), "§ 7‴, A ii 1′–4′"),
    ("ii-p8", "A", ("Vs. II", 5, 12), "§ 8‴, A ii 5′–12′"),
    ("ii-p9", "A", ("Vs. II", 13, 25), "§ 9‴, A ii 13′–25′"),
    ("ii-p10", "A", ("Vs. II", 26, 31), "§ 10‴, A ii 26′–31′ (column II of A breaks off)"),
    ("iii-p11", "A", ("Rs. III", 1, 14), "§ 11′′′′, A iii 1′–14′"),
    ("iii-p12", "A", ("Rs. III", 15, 25), "§ 12′′′′, A iii 15′–25′ (column III of A breaks off)"),
    ("iv-p13", "A", ("Rs. IV", 1, 14), "§ 13′′′′′, A iv 1′–14′"),
    ("iv-p14", "A", ("Rs. IV", 15, 22), "§ 14′′′′′, A iv 15′–22′ (column IV of A breaks off)"),
    ("le-p15", "A", ("lk. Rd.", 1, 1), "§ 15′′′′′′, A left edge (the colophon)"),
]

LACUNA = {
    "b-p1": "The opening of the tablet is lost: B's first column begins partway down (B i 1′), and A's first column is lost above its line 1′.",
    "i-p3": "A gap of unknown length: B breaks off after i 8′, and A's first column resumes at the paragraph the edition numbers § 3″.",
    "ii-p7": "A gap of unknown length: the end of A's column I and the top of column II are lost.",
    "iii-p11": "A gap of unknown length: the end of A's column II and the top of column III are lost.",
    "iv-p13": "A gap of unknown length: the end of A's column III and the top of column IV are lost.",
    "le-p15": "The end of A's column IV is lost; the colophon on the left edge follows.",
}

# clauses A does not have although its text runs on: variants, given on the A line where they would stand
VARIANTS = {
    ("Vs. I", 13): ([31, 32, 33], "Clauses 31–33 are not in A: the edition notes 'Kolon fehlt in A?' (with a question mark) three times at this line (A i 13′ runs from clause 30 to clause 34 on i 14′). C iv 1–3 have them, almost wholly lost; a variant of A, not a break, so given in duplicates[], not as lines."),
    ("Vs. I", 20): ([42], "Clause 42 is not in A: the edition marks it 'Kolon fehlt in A.' at this line (A i 19′–20′ run from clause 41 to clause 43). C iv 10 has it ('[nu-wa-ra-aš p]a-a-i-mi u-uḫ-ḫi'); a variant of A, not a break, so given in duplicates[], not as a line."),
    ("Vs. I", 22): (list(range(45, 55)), "Clauses 45–54 are not in A: the edition notes 'Die Kola 45-54 sind in A nicht vorhanden' at this line (A i 22′ runs straight from clause 44 to clause 55). C iv 12–18 have them: a longer wording in which Ishtar speaks to the Storm-god and the Sun-god answers. A variant of A, not a break, so given in duplicates[], not as lines."),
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
            L = Amap[(col, n)]
            fills = fills_for(L)
            r = row(L, "A", "primary-with-fills" if fills else "primary")
            add_parallels(r, L, "A")
            if fills:
                r["fills"] = fills
            if (col, n) in VARIANTS:
                vids, why = VARIANTS[(col, n)]
                r.setdefault("flags", []).append(why)
                for sig, DL in [(sg, Ld) for sg, Ls in DUPS.items() for Ld in Ls if set(ids_of(Ld)) & set(vids)]:
                    if not any(dp["refId"] == refid(sig, DL) for dp in r["duplicates"]):
                        r["duplicates"].append({"witness": witness(sig, DL), "refId": refid(sig, DL), "translit": DL["translit"],
                                                "pairing": "TLHdig clause id", "sharedClauseIds": sorted(set(ids_of(DL)) & set(vids)),
                                                "note": "carries clause(s) A does not have (a variant)"})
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
                               "basis": "A is lost here (its first column begins with clause 10); B alone preserves clauses 1–9"}
                add_parallels(r, L, sig)
                seg["lines"].append(r)
        ps = {r["editionParagraph"] for r in seg["lines"]}
        seg["editionParagraph"] = ps.pop() if len(ps) == 1 else None
    segs.append(seg)

# checks
Aout = [r for s in segs for r in s["lines"] if r["refId"].startswith("ULLI-WOH-2.")]
assert len(Aout) == 121 and len({r["refId"] for r in Aout}) == 121
rows = [r for s in segs for r in s["lines"]]
assert len({r["refId"] for r in rows}) == len(rows)
for r in rows:
    if r["refId"].startswith("ULLI-WOH-2.") and r["editionParagraph"]:
        pass
seg_para_mismatch = [(s["id"], r["refId"], r["editionParagraph"]) for s in segs if s.get("editionParagraph")
                     for r in s["lines"] if r["editionParagraph"] != s["editionParagraph"]]
assert not seg_para_mismatch, seg_para_mismatch[:5]

src = {
    "type": "hittite-oldest-witness-edition-dependent",
    "composition": "Song of Ullikummi (CTH 345.I.2), Tablet II, exemplar A, with the lines of B where A is lost",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness): all Hittite copies of Tablet II are New Hittite; exemplar A (KBo 26.64+), the fullest, is the copy text. By founder ruling 2026-12-19 a duplicate's line is given as its own line only where A is lost: here the opening (clause ids 1–9), preserved only on B i 1′–8′. Where A and a duplicate both survive, the duplicate is in duplicates[]; clauses A does not have although its text runs on (31–33, 42, 45–54) are variants, given in duplicates[] of the A line where they would stand; fills mark signs TLHdig restores on A that a duplicate preserves.",
    "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 345.I.2, TX 2012-06-08). Sign values, break marks, damage marks and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_u2.py). Photo check against the Mainz Fotoarchiv PENDING.",
    "witnesses": {
        "A": "CTH 345.I.2.A = KBo 26.64+: KBo 26.64 (€1) + KUB 33.87 (€2) + KUB 36.12 (€3) + KUB 33.113 (€4) + KUB 36.14 (€5). Ḫattuša; New Hittite script. Colophon on the left edge: 'Tablet 2, not finished, of the song of Ullikummi'. The left-edge line has no line number in TLHdig ('{€4} lk. Rd.'); it is numbered 1 here.",
        "B": "CTH 345.I.2.B = KUB 36.13, column I, 8 lines (clause ids 1–9): the only witness for the opening of the tablet.",
        "C": "CTH 345.I.2.C = KUB 33.92, column IV, 23 lines (clause ids 31–60), parallel to A i 12′–28′ with a longer wording in places (clauses 31–33, 42, 45–54, which A does not have).",
    },
    "readingAids": [
        "cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged; a reading aid back-rendered from the transliteration, not a facsimile.",
        "E. Rieken et al., hethiter.net/: CTH 345.I.2 (exemplar pages A, B, C): paragraph numbers and the notes 'Kolon fehlt in A(?)' and 'Die Kola 45-54 sind in A nicht vorhanden' only (read 2026-12-19); text and translation not copied.",
        "H.G. Güterbock, JCS 5 (1951) 135–161, JCS 6 (1952) 8–42: US public domain by non-renewal (checked 2026-12-19); not yet in hand; collation aid only.",
    ],
    "numbering": "refId ULLI-WOH-2.{col}:{n} = exemplar A, column (I, II, III, IV, LE = left edge), line n as numbered in TLHdig Beta 0.4 (frozen; p = ′). ULLI-WOH-2B.{col}:{n} / ULLI-WOH-2C.{col}:{n} = lines of B / C. editionLines = the edition's line numbers (TLHdig clb nr), where TLHdig gives them. tlhdigClauseIds = TLHdig's clause ids (clb id), one series for every copy of Tablet II; all pairing is by these ids. editionParagraph = the edition's §, with its primes (each prime: one more gap of unknown length before it). Segment labels are structural; sense labels are written by the Editor.",
    "notation": "As Tablet I: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … TLHdig lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; <<x>> superfluous or erased; *x* written over an erasure (TLH Rasur brackets); (space) TLHdig <space/>; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
    "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 345.I.2. Changes made: markup converted; segments, gap lines, parallels, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.",
    "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
    "fetchedAt": "2026-12-19 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
    "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 345_XML_MYTH/{f}.xml" for f in ["KBo 26.64+", "KUB 36.13", "KUB 33.92"]],
}
doc = {"schemaVersion": 1, "bookSlug": "song-of-ullikummi-woh", "chapter": 2,
       "composition": src["composition"], "source": src, "segments": segs}
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"segments {len(segs)} lines {len(rows)} (A {len(Aout)}, gap lines {len(rows) - len(Aout)}) restored {sum(r['restored'] for r in rows)} "
      f"with fills {sum(1 for r in rows if r.get('fills'))} fills {sum(len(r.get('fills', [])) for r in rows)} "
      f"flags {sum(1 for r in rows if r.get('flags'))} parallels {sum(len(r['duplicates']) for r in rows)}")
for s in segs:
    print(s["id"], len(s["lines"]), s["lines"][0]["refId"], "..", s["lines"][-1]["refId"], s.get("editionParagraph"))
