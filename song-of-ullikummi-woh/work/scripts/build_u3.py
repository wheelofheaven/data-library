"""Build source-hit-3.json for song-of-ullikummi-woh, Tablet III (CTH 345.I.3.1,
with the unplaced fragment CTH 345.I.3.2 at the end), from parse_any.py output.

Usage: python3 -I build_u3.py <r3 dir> <paras3.json> <out file>

Founder rulings 2026-12-19/20 (plan-ullikummi.md), as for Tablets I-II:
- copy text = exemplar A (KBo 26.65+), TLHdig Beta 0.4, edition-dependent;
- a duplicate line is its own line only where A is lost at that point
  (here: clause ids 150-160 on F i 1'-11', 237-238 on B 7'-8');
- where A and a duplicate both survive, the duplicate goes in duplicates[];
- a clause A does not have although its text runs on (86, edition 'Kolon
  fehlt in A') is a variant, given in duplicates[] of the A line;
- fills where a duplicate preserves signs TLHdig restores on A (sign by sign).
CTH 345.I.3.2 (KBo 26.69 + KUB 33.101) has its own clause series and is not
paired with I.3.1; it is given as unplaced segments at the end (refId 3FR).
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


A = load(["A1", "A2", "A3", "A4"])
B = load(["B0"])
C = load(["C0"])
D = load(["D0"])
E = load(["E0"])
F = load(["F1"])
G = load(["G1", "G2", "G3"])  # CTH 345.I.3.2, separate clause series
assert (len(A), len(B), len(C), len(D), len(E), len(F), len(G)) == (205, 8, 6, 4, 13, 11, 17)

def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


FRAG = {
    "A": {"1": "KBo 26.65", "2": "KBo 26.96", "3": "KUB 33.106", "4": "KBo 57.49", "5": "KBo 26.66", "6": "KBo 26.118", "7": "KBo 54.3"},
}
SIGLUM_FILE = {"A": "KBo 26.65+", "B": "KBo 26.67", "C": "KBo 26.68", "D": "KBo 58.4", "E": "KUB 36.15", "F": "KUB 33.107", "FR": "KBo 26.69 + KUB 33.101"}
COLS = {"Vs. I": "i", "Vs. II": "ii", "Rs. III": "iii", "Rs. IV": "iv", "lk. Rd.": "l.e.", "Rs.": "rev.", "": ""}
REFCOL = {"Vs. I": "I", "Vs. II": "II", "Rs. III": "III", "Rs. IV": "IV", "lk. Rd.": "LE", "Rs.": "R", "": "X"}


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
    pre = "ULLI-WOH-3" + ("" if sig == "A" else sig)
    return f"{pre}.{REFCOL.get(c, 'X')}:{pid(L['line'])}"


def witness(sig, L):
    c = COLS.get(colname(L), "")
    m = re.match(r"\{€([\d+]+)\}", L["lnr"].strip())
    # TLHdig's per-line piece numbers (€n) are kept as given and NOT mapped to publication numbers:
    # the file header's piece list and the edition's A1-An order disagree (corrected 2026-12-20).
    s = f"{sig} {c} {L['line']}".replace("  ", " ")
    s += f" ({SIGLUM_FILE[sig]}"
    if m:
        s += f", TLHdig piece €{m.group(1).replace('+', '+€')}"
        if L["ownLine"] != L["line"] and "/" in L["lnr"]:
            s += f"; the piece's own line {L['ownLine']}"
    return s + ")"


# ---------- paragraphs from the edition pages (numbers only)
paras = json.load(open(paras_f, encoding="utf-8"))


def norm_lab(x):
    return re.sub(r"[\s.′']", "", x).lower()


def primes(p):
    m = re.match(r"(§ \d+)('*)$", p)
    n = len(m.group(2))
    return m.group(1) + ({0: "", 1: "′", 2: "″", 3: "‴"}.get(n) or "′" * n)


PARA = {sig: {norm_lab(l): primes(p) for p, l in paras[k]} for sig, k in
        [("A", "A"), ("B", "B"), ("C", "C"), ("D", "D"), ("E", "E"), ("F", "F"), ("FR", "G")]}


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


DUPS = {"B": B, "C": C, "D": D, "E": E, "F": F}  # not G: its clause ids are another series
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
    (150, 160, "F"), (237, 238, "B"),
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


Aidx = {(colname(L), L["line"]): k for k, L in enumerate(A)}
assert len(Aidx) == len(A)


def a_range(col, x, y):
    """A's lines of one column from label x to label y inclusive (labels as TLHdig gives them, e.g. '1′', '55a′')"""
    i, j = Aidx[(col, x)], Aidx[(col, y)]
    return A[i:j + 1]

# ---------- segments: the edition's paragraphs (primes count its unknown gaps)
SEGS = [  # id, kind, spec, structural label
    ("i-p1", "A", ("Vs. I", "1′", "1′"), "§ 1′, A i 1′ (the opening of the tablet is lost)"),
    ("i-p2", "A", ("Vs. I", "2′", "24′"), "§ 2′, A i 2′–24′"),
    ("i-p3", "A", ("Vs. I", "25′", "29′"), "§ 3′, A i 25′–29′"),
    ("i-p4", "A", ("Vs. I", "30′", "33′"), "§ 4′, A i 30′–33′"),
    ("i-p5", "A", ("Vs. I", "34′", "37′"), "§ 5′, A i 34′–37′"),
    ("i-p6", "A", ("Vs. I", "38′", "40′"), "§ 6′, A i 38′–40′ (column I of A breaks off)"),
    ("ii-p7", "A", ("Vs. II", "1", "26"), "§ 7″, A ii 1–26"),
    ("ii-p8", "A", ("Vs. II", "27", "32"), "§ 8″, A ii 27–32"),
    ("ii-p9a", "A", ("Vs. II", "33", "39"), "§ 9″, A ii 33–39 (about five lines are lost after ii 39)"),
    ("ii-p9b", "A", ("Vs. II", "44′", "45′"), "§ 9″, A ii 44′–45′ (continued after the gap)"),
    ("ii-p10", "A", ("Vs. II", "46′", "49′"), "§ 10‴, A ii 46′–49′"),
    ("ii-p11", "A", ("Vs. II", "50′", "55′"), "§ 11‴, A ii 50′–55′"),
    ("ii-p12", "A", ("Vs. II", "56′", "62′"), "§ 12‴, A ii 56′–62′"),
    ("ii-p13", "A", ("Vs. II", "63′", "67′"), "§ 13‴, A ii 63′–67′ (column II of A breaks off)"),
    ("f-p14", "run", [(150, 157, "F")], "§ 14′′′′, F i 1′–8′, where A is lost"),
    ("f-p15", "run", [(158, 160, "F")], "§ 15′′′′, F i 9′–11′, where A is lost (F breaks off)"),
] + [
    (f"iii-p{n}", "A", ("Rs. III", x, y), f"§ {n}′′′′′, A iii {x}–{y}" + (" (column III of A ends)" if y == "55a′" else ""))
    for n, x, y in [(16, "1′", "10′"), (17, "11′", "18′"), (18, "19′", "19′"), (19, "20′", "22′"), (20, "23′", "29′"),
                    (21, "30′", "39′"), (22, "40′", "44′"), (23, "45′", "47′"), (24, "48′", "55a′")]
] + [
    ("b-p24", "run", [(237, 238, "B")], "§ 24′′′′′ (end), B 7′–8′, where A is lost (B breaks off)"),
] + [
    (f"iv-p{n}", "A", ("Rs. IV", x, y), f"§ {n}′′′′′′, A iv {x}–{y}" + (" (column IV of A breaks off)" if y == "46′" else ""))
    for n, x, y in [(25, "1′", "3′"), (26, "4′", "8′"), (27, "9′", "12′"), (28, "13′", "20′"), (29, "21′", "22′"),
                    (30, "23′", "24′"), (31, "25′", "28′"), (32, "29′", "36′"), (33, "37′", "45′"), (34, "46′", "46′")]
] + [
    ("fr-p1", "FR", ["Vs. I"], "Fragment CTH 345.I.3.2 (KBo 26.69 + KUB 33.101), § 1′, column I (not placed in the tablet)"),
    ("fr-p2", "FR", ["Vs. II"], "Fragment CTH 345.I.3.2, § 2″, column II"),
    ("fr-p3", "FR", ["Rs. III", "1′", "5′"], "Fragment CTH 345.I.3.2, § 3‴, column III 1′–5′"),
    ("fr-p4", "FR", ["Rs. III", "6′", "13′"], "Fragment CTH 345.I.3.2, § 4‴, column III 6′–13′ (end of column III; column IV uninscribed as far as preserved)"),
]

LACUNA = {
    "i-p1": "The opening of the tablet is lost: A's first column begins partway down (A i 1′).",
    "ii-p7": "A gap of unknown length: the end of A's column I is lost; column II begins at its top (A ii 1).",
    "ii-p9b": ("damage", "About five lines are lost in A's column II (TLHdig's note: 'Etwa 5 Zeilen fehlen'; its line numbers run from ii 39 to ii 44′).", 5),
    "f-p14": "A gap of unknown length: A's column II breaks off; copy F preserves the next stretch, where A is lost.",
    "iii-p16": "A gap of unknown length: copy F breaks off, and A's column III resumes at the paragraph the edition numbers § 16.",
    "iv-p25": "A gap of unknown length: copy B breaks off; the top of A's column IV is lost.",
    "fr-p1": "Unplaced fragment of Tablet III (CTH 345.I.3.2): the edition does not place it in the text of A; its numbering is its own.",
    "fr-p2": "A gap of unknown length within the fragment.",
    "fr-p3": "A gap of unknown length within the fragment.",
}

# clauses A does not have although its text runs on: variants, given on the A line where they would stand
VARIANTS = {
    ("Vs. II", 16): ([86], "Clause 86 is not in A: the edition marks it 'Kolon fehlt in A.' at this line (A ii 16 runs from clause 85 to clause 87 on ii 17). Copy E (KUB 36.15 rev. 7′) has it; a variant of A, not a break, so given in duplicates[], not as a line."),
}

segs = []
used = set()
for sid, kind, spec, label in SEGS:
    seg = {"id": sid, "label": label, "preceding_lacuna": None, "lines": []}
    if sid in LACUNA:
        lac = LACUNA[sid]
        if isinstance(lac, tuple):
            seg["preceding_lacuna"] = {"type": lac[0], "text": lac[1], "approx_lines_missing": lac[2],
                                       "i18n": {"en": f"[About {lac[2]} lines are lost.]"}}
        elif sid == "fr-p1":
            seg["preceding_lacuna"] = {"type": "placement", "text": lac, "approx_lines_missing": None,
                                       "i18n": {"en": "[An unplaced fragment of the third tablet follows.]"}}
        else:
            seg["preceding_lacuna"] = {"type": "damage", "text": lac, "approx_lines_missing": None,
                                       "i18n": {"en": "[A gap of unknown length.]" if sid != "i-p1" else "[The opening of the tablet is lost.]"}}
    if kind == "FR":
        col = spec[0]
        GL = [L for L in G if colname(L) == col]
        if len(spec) == 3:
            ks = [L["line"] for L in GL]
            GL = GL[ks.index(spec[1]):ks.index(spec[2]) + 1]
        seg["editionParagraph"] = label.split(",")[1].strip() if label.count(",") > 1 else None
        seg["witness"] = "FR"
        for L in GL:
            r = row(L, "FR", "unplaced-fragment")
            r["placement"] = "CTH 345.I.3.2: a fragment of Tablet III that the edition does not place in the text of A; its clause ids are a separate series and are not paired with A."
            seg["lines"].append(r)
        ps = {r["editionParagraph"] for r in seg["lines"]}
        seg["editionParagraph"] = ps.pop() if len(ps) == 1 else None
    elif kind == "A":
        col, x, y = spec
        seg["editionParagraph"] = label.split(",")[0]
        for L in a_range(col, x, y):
            n = int(re.match(r"\d+", L["line"]).group())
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
                               "basis": f"A is lost here (no line of A carries clause ids {a}–{b}); {sig} preserves them"}
                add_parallels(r, L, sig)
                seg["lines"].append(r)
        ps = {r["editionParagraph"] for r in seg["lines"]}
        seg["editionParagraph"] = ps.pop() if len(ps) == 1 else None
    segs.append(seg)

# checks
Aout = [r for s in segs for r in s["lines"] if r["refId"].startswith("ULLI-WOH-3.")]
assert len(Aout) == 205 and len({r["refId"] for r in Aout}) == 205
assert sum(1 for s in segs for r in s["lines"] if r["refId"].startswith("ULLI-WOH-3FR.")) == 17
rows = [r for s in segs for r in s["lines"]]
assert len({r["refId"] for r in rows}) == len(rows)
for r in rows:
    if r["refId"].startswith("ULLI-WOH-3.") and r["editionParagraph"]:
        pass
seg_para_mismatch = [(s["id"], r["refId"], r["editionParagraph"]) for s in segs if s.get("editionParagraph")
                     for r in s["lines"] if r["editionParagraph"] != s["editionParagraph"] and s.get("witness") != "FR"]
assert not seg_para_mismatch, seg_para_mismatch[:5]

src = {
    "type": "hittite-oldest-witness-edition-dependent",
    "composition": "Song of Ullikummi (CTH 345.I.3.1), Tablet III, exemplar A, with the lines of F and B where A is lost; and the unplaced Tablet III fragment CTH 345.I.3.2",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness): all Hittite copies of Tablet III are New Hittite; exemplar A (KBo 26.65+), the fullest, is the copy text. By founder ruling 2026-12-19 a duplicate's line is given as its own line only where A is lost: clause ids 150–160 (F i 1′–11′, between A's columns II and III) and 237–238 (B 7′–8′, between A's columns III and IV). Where A and a duplicate both survive, the duplicate is in duplicates[]; a clause A does not have although its text runs on (86, 'Kolon fehlt in A') is a variant, given in duplicates[] of the A line; fills mark signs TLHdig restores on A that a duplicate preserves. The fragment CTH 345.I.3.2 is not placed by the edition and is given last, unpaired.",
    "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 345.I.3.1, INTR 2009-08-31; CTH 345.I.3.2, INTR 2009-08-20). Sign values, break marks, damage marks and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_u3.py). Photo check against the Mainz Fotoarchiv PENDING.",
    "witnesses": {
        "A": "CTH 345.I.3.1.A = KBo 26.65+ (TLHdig numbers column II 1–39, then 44′–67′): TLHdig's file header lists the pieces as KBo 26.65 (€1) + KBo 26.96 (€2) + KUB 33.106 (€3) + KBo 57.49 (€4) + KBo 26.66 (€5) + KBo 26.118 (€6) + KBo 54.3 (€7), but that order cannot be right for €2 (it carries most of the tablet, while KBo 26.96 is an 11-line fragment with other text, edited separately as CTH 345.I.5), so each line gives TLHdig's own piece number (€n) and no publication number; which piece is which is an open check. Ḫattuša; New Hittite script. 205 lines (i 40′, ii 63, iii 56, iv 46′); no colophon preserved. About five lines are lost inside column II (after ii 39).",
        "B": "CTH 345.I.3.1.B = KBo 26.67, 8 lines (clause ids 228–238): 1′–6′ parallel to A iii 48′–55a′; 7′–8′ (ids 237–238) where A is lost.",
        "C": "CTH 345.I.3.1.C = KBo 26.68, 6 lines (ids 265–268), within A; parallels only.",
        "D": "CTH 345.I.3.1.D = KBo 58.4, 4 lines (ids 175–180), within A; parallels only.",
        "E": "CTH 345.I.3.1.E = KUB 36.15, reverse, 13 lines in TLHdig (ids 78–101), within A; carries clause 86, which A does not have.",
        "F": "CTH 345.I.3.1.F = KUB 33.107 (+ KUB 36.17, not in TLHdig's file), column I, 11 lines (ids 150–160): the only witness for the stretch between A's columns II and III.",
        "FR": "CTH 345.I.3.2.A = KBo 26.69 + KUB 33.101 (TLHdig file KBo 26.69.xml), 17 lines: a fragment of Tablet III that the edition gives separately and does not place in the text of A; its clause ids (1–15) are a separate series.",
    },
    "readingAids": [
        "cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged; a reading aid back-rendered from the transliteration, not a facsimile.",
        "E. Rieken et al., hethiter.net/: CTH 345.I.3.1 (exemplar pages A–F) and CTH 345.I.3.2 (exemplar A): paragraph numbers and the note 'Kolon fehlt in A' only (read 2026-12-20); text and translation not copied.",
        "H.G. Güterbock, JCS 5 (1951) 135–161, JCS 6 (1952) 8–42: US public domain by non-renewal (checked 2026-12-19); not yet in hand; collation aid only.",
    ],
    "numbering": "refId ULLI-WOH-3.{col}:{n} = exemplar A, column (I, II, III, IV), line n as numbered in TLHdig Beta 0.4 (frozen; p = ′; '55ap' = 55a′). ULLI-WOH-3{B–F}.{col}:{n} = lines of the other copies (X = no column given, R = reverse, column unknown). ULLI-WOH-3FR.{col}:{n} = the unplaced fragment CTH 345.I.3.2. editionLines = the edition's line numbers (TLHdig clb nr), where TLHdig gives them. tlhdigClauseIds = TLHdig's clause ids (clb id), one series for every copy of CTH 345.I.3.1 (another for I.3.2); all pairing is by these ids. editionParagraph = the edition's §, with its primes. Segment labels are structural; sense labels are written by the Editor.",
    "notation": "As Tablets I–II: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … TLHdig lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; <<x>> superfluous or erased; *x* written over an erasure (TLH Rasur brackets); (space) TLHdig <space/>; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
    "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 345.I.3.1 and CTH 345.I.3.2. Changes made: markup converted; segments, gap lines, parallels, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.",
    "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
    "fetchedAt": "2026-12-19 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
    "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 345_XML_MYTH/{f}.xml" for f in ["KBo 26.65+", "KBo 26.67", "KBo 26.68", "KBo 58.4", "KUB 36.15", "KUB 33.107", "KBo 26.69"]],
}
doc = {"schemaVersion": 1, "bookSlug": "song-of-ullikummi-woh", "chapter": 3,
       "composition": src["composition"], "source": src, "segments": segs}
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"segments {len(segs)} lines {len(rows)} (A {len(Aout)}, gap lines {len(rows) - len(Aout)}) restored {sum(r['restored'] for r in rows)} "
      f"with fills {sum(1 for r in rows if r.get('fills'))} fills {sum(len(r.get('fills', [])) for r in rows)} "
      f"flags {sum(1 for r in rows if r.get('flags'))} parallels {sum(len(r['duplicates']) for r in rows)}")
for s in segs:
    print(s["id"], len(s["lines"]), s["lines"][0]["refId"], "..", s["lines"][-1]["refId"], s.get("editionParagraph"))
