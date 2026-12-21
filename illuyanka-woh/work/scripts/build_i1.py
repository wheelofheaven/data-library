"""Build source-hit-1.json and source-hit-2.json for illuyanka-woh (CTH 321)
from parse_any.py output.

Usage: python3 -I build_i1.py <parsed dir> <out dir>

Rules carried over from the Song of Ullikummi (founder rulings 2026-12-19):
copy text = exemplar A (KBo 3.7), TLHdig Beta 0.4, edition-dependent; a line of
another copy is its own line only where A is lost; where both survive, the
other copy's line is in duplicates[]; fills where a copy preserves signs
TLHdig restores on A. Pairing by TLHdig clause id (one series, all copies).
Chapter 1 = columns I-II, chapter 2 = columns III-IV (founder, 2026-12-21).
Segments follow the tablet's paragraph rulings; labels are structural.
"""
import json
import re
import sys

d, outdir = sys.argv[1], sys.argv[2]


def load(names):
    L = []
    for n in names:
        L += json.load(open(f"{d}/{n}.json", encoding="utf-8"))
    return L


A = load(["A1", "A2", "A3", "A4"])
B, C, D, E, F, G, H = (load(x) for x in (["B1"], ["C1", "C4"], ["D0", "D1", "D3", "D4"], ["E1"], ["F1"], ["G0"], ["H0"]))
D = [L for L in D if L["words"]]  # TLHdig's bare "Rs. IV" entry holds a ruling only
assert [len(x) for x in (A, B, C, D, E, F, G, H)] == [123, 25, 51, 45, 6, 7, 9, 12]


def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


FILES = {"A": "KBo 3.7", "B": "KUB 17.5", "C": "KUB 17.6", "D": "KBo 34.33+", "E": "KUB 36.54", "F": "KBo 12.83", "G": "KBo 12.84", "H": "KBo 22.99"}
DPIECE = {"1": "KBo 34.33", "2": "KUB 12.66"}
COLS = {"Vs. I": "i", "Vs. II": "ii", "Rs. III": "iii", "Rs. IV": "iv", "": ""}
REFCOL = {"Vs. I": "I", "Vs. II": "II", "Rs. III": "III", "Rs. IV": "IV", "": "0"}


def colname(L):
    lab = re.sub(r"^\{€[\d+]+\}\s*", "", L["lnr"].strip())
    if "/" in lab:
        lab = lab.split("/")[0]
    return re.match(r"(.*?)\s*(\d+[a-z]?[′″]*)$", lab.strip()).group(1).strip()


def pid(label):
    return label.replace("′", "p").replace("″", "pp")


def refid(sig, L):
    ch = "2" if colname(L).startswith("Rs.") else "1"
    piece = "a" if sig == "D" and colname(L) == "" else ""  # D's first four lines carry no column label
    return f"ILLU-WOH-{ch}{'' if sig == 'A' else sig}.{REFCOL[colname(L)]}{piece}:{pid(L['line'])}"


def witness(sig, L):
    s = " ".join(x for x in (sig, COLS[colname(L)], L["line"]) if x)
    m = re.match(r"\{€([\d+]+)\}", L["lnr"].strip())
    return s + " (" + (" + ".join(DPIECE[x] for x in m.group(1).split("+")) if m and sig == "D" else FILES[sig]) + ")"


paras = json.load(open(f"{d}/paras.json", encoding="utf-8"))
PARA = {s: {re.sub(r"[\s.'′]", "", l.split("/")[0]): p.replace("''", "″").replace("'", "′") for p, l in v} for s, v in paras.items()}


def para_of(sig, L):
    lab = re.sub(r"\{€[\d+]+\}", "", L["lnr"]).split("/")[0]
    return PARA.get(sig, {}).get(re.sub(r"[\s.'′]", "", lab))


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


DUPS = {"B": B, "C": C, "D": D, "E": E, "F": F, "G": G, "H": H}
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
                if "!" in draw:  # the sign on the copy is itself corrected by the edition: not preserved there
                    continue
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
    r = {"n": L["line"], "refId": refid(sig, L), "translit": L["translit"], "cuneiform": L["cu"].replace("\U00100009", "(EZEN₄)").replace("?°??°?", "(IŠKUR)(aš)" if "«-aš»" in L["translit"] else "?°??°?").replace("?°?", "(nu)" if "«nu»" in L["translit"] else "▒"),  # "?°?" = TLHdig's stand-in for (_) or for a superfluous sign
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
        r["logograms"] = [x for x in L["logograms"] if SIGNCH.search(x["form"])]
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


# ---------- order of the text
def at(L):
    return (colname(L), int(re.match(r"\d+", L["line"]).group()))


Amap = {at(L): L for L in A}
assert len(Amap) == 123
Cmap, Bmap, Dmap = ({at(L): L for L in X} for X in (C, B, D))


def rng(sig, M, col, x, y):
    return [(sig, M[(col, n)]) for n in range(x, y + 1)]


GAP = "A is lost here"
CH = {
    1: [(None, rng("A", Amap, "Vs. I", 1, 28) + rng("B", Bmap, "Vs. I", 4, 4) + rng("A", Amap, "Vs. I", 29, 29)),
        (None, rng("B", Bmap, "Vs. I", 5, 18) + rng("C", Cmap, "Vs. I", 14, 24)),
        # A ii 5′ resumes inside the text C carries (clause 50): no gap in the text.
        # Clause 52 stood in the lost half of A ii 7′; only C i 26′ has it.
        (None, rng("A", Amap, "Vs. II", 5, 6) + rng("C", Cmap, "Vs. I", 25, 25) + rng("A", Amap, "Vs. II", 7, 7) + rng("C", Cmap, "Vs. I", 26, 26) + rng("A", Amap, "Vs. II", 8, 8) + rng("C", Cmap, "Vs. I", 27, 27) + rng("A", Amap, "Vs. II", 9, 30))],
    2: [("About 40 lines are lost in every copy between column II of A and column III of D (TLHdig).", rng("D", Dmap, "Rs. III", 1, 3)),
        (None, rng("A", Amap, "Rs. III", 1, 1) + rng("D", Dmap, "Rs. III", 4, 4) + rng("A", Amap, "Rs. III", 2, 2) + rng("D", Dmap, "Rs. III", 5, 5) + rng("A", Amap, "Rs. III", 3, 35)),
        ("About 15 lines are lost in every copy between column III of A and column IV of D (TLHdig).", rng("D", Dmap, "Rs. IV", 1, 7)),
        (None, rng("A", Amap, "Rs. IV", 1, 3) + rng("D", Dmap, "Rs. IV", 8, 8) + rng("A", Amap, "Rs. IV", 4, 4) + rng("D", Dmap, "Rs. IV", 9, 9) + rng("A", Amap, "Rs. IV", 5, 20) + rng("D", Dmap, "Rs. IV", 22, 22) + rng("A", Amap, "Rs. IV", 21, 33))],
}
OVERLAP = {  # A's line has lost words that this copy preserves; it stands beside A's line (before it if A's beginning is lost, after it otherwise)
    "ILLU-WOH-1B.I:4p": "Given as its own line for the subject of clause 27, 'Inara', lost at the end of A i 28; its first half repeats clause 26, which A i 28 also has.",
    "ILLU-WOH-1C.I:25p": "Given as its own line for clause 51, of which A ii 6′ keeps only the first word.",
    "ILLU-WOH-1C.I:27p": "Given as its own line for clause 53, of which A ii 8′ keeps only the first word group.",
    "ILLU-WOH-2D.III:4p": "Given as its own line for the verb of clause 75, lost at the end of A iii 1′; its last word begins clause 76, which A iii 2′ also has.",
    "ILLU-WOH-2D.III:5p": "Given as its own line for the verb of clause 76, lost at the end of A iii 2′; its last word begins clause 77, which A iii 3′ also has.",
    "ILLU-WOH-2D.IV:8p": "Given as its own line for the beginning of clause 108, lost on A iv 4′.",
    "ILLU-WOH-2D.IV:9p": "Given as its own line for the beginning of clause 109, lost on A iv 5′. D's wording differs from A: 'to Nerik', A 'to the Storm-god of Nerik'.",
    "ILLU-WOH-2D.IV:22p": "Given as its own line for clause 121, whose middle is lost on A iv 20′. Copy C iv 16 has only 'ke-e' before its own break.",
    "ILLU-WOH-1C.I:26p": "Given as its own line for clause 52, which stood in the broken end of A ii 7′ and survives only here. Its first word ends clause 51, which A ii 7′ also has.",
    "ILLU-WOH-2D.IV:7p": "Given as its own line for the end of clause 107, lost on A. A iv 1′–3′ are the remains of the same clause (A iv 2′ keeps '[n]e-ri-ik').",
}
SEG_IDS = {1: ["kella-purulli", "festival-prayer", "serpent-defeats-storm-god", "inara-feast", "the-cauldrons", "hupashiya-found", "inara-asks", "hupashiya-condition", "calling-the-serpent", "the-drinking", "the-binding", "the-killing", "house-on-the-rock", "the-window", "his-wife", "going-home", "inara-answer", "hand-of-the-king", "mount-zaliyanu", "rain-request"], 2: ["second-telling-start", "the-heart-taken", "marriage-and-son", "storm-god-instructs", "heart-and-eyes", "battle-at-the-sea", "father-kills-son", "kella-resumes", "first-and-last-gods", "zaliyanu-zashhapuna", "zaliyanu-zashhapuna-copy-a", "gods-ask-for-seats", "the-lot-and-the-chair", "gods-come-in", "tanipiya", "kings-field", "kellas-end", "colophon"]}
LOST_LINES = {"About 40": 40, "About 15": 15}
A_IDS = {i for L in A for i in ids_of(L)}
print("clauses in no line of the text:", sorted({i for Ls in DUPS.values() for L in Ls for i in ids_of(L)} - {i for c in CH.values() for _, p in c for _, L in p for i in ids_of(L)}))

LICENSE = "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 321. Changes made: markup converted; segments, gap lines, parallels, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain."
for ch, parts in CH.items():
    segs, cur, k = [], None, 0
    for lac, seq in parts:
        if lac:
            cur = None
        for j, (sig, L) in enumerate(seq):
            if cur is None:
                k += 1
                cur = {"id": SEG_IDS[ch][k - 1], "label": "", "preceding_lacuna": None, "lines": []}
                if lac and j == 0:
                    n = next((v for s, v in LOST_LINES.items() if lac.startswith(s)), None)
                    cur["preceding_lacuna"] = {"type": "damage", "text": lac, "approx_lines_missing": n,
                                               "i18n": {"en": f"[About {n} lines are lost.]"}}
                segs.append(cur)
            fills = fills_for(L) if sig == "A" else []
            r = row(L, sig, ("primary-with-fills" if fills else "primary") if sig == "A" else f"duplicate-{sig}-in-A-gap")
            add_parallels(r, L, sig)
            if fills:
                r["fills"] = fills
            if "\U00100009" in L["cu"]:
                r.setdefault("flags", []).append("cuneiform: TLHdig writes the sign EZEN₄ with a private-use character that ordinary fonts cannot show; the sign's name stands in its place.")
            if r["refId"] == "ILLU-WOH-1C.I:21p":
                r.setdefault("flags", []).append("The bracket opened in a-ut-t[i is not closed in TLHdig; kept as given.")
            if L["line"] == "35′" and sig == "A":
                r.setdefault("flags", []).append("TLHdig closes the final bracket as a separate empty word: more text may be lost after DINGIR.MEŠ.")
                r.setdefault("flags", []).append("TLHdig has a clause break without an id on this line (before the third word). Its note says that KUB 36.53, if it belongs to CTH 321, might be placed here; not included.")
            if sig != "A":
                if r["refId"] in OVERLAP:
                    r.setdefault("flags", []).append(OVERLAP[r["refId"]])
                r["inAGap"] = {"clauseIds": [i for i in ids_of(L) if i not in A_IDS] or ids_of(L), "basis": GAP + f"; the line is given from copy {sig}"}
            cur["lines"].append(r)
            nxt = seq[j + 1] if j + 1 < len(seq) else None
            same = nxt and para_of(*nxt) == para_of(sig, L) and (r["refId"] in OVERLAP or refid(*nxt) in OVERLAP)
            if L["ruling_after"] and not same:
                cur = None
    for s in segs:
        ps = [p for p in dict.fromkeys(r["editionParagraph"] for r in s["lines"]) if p]
        s["editionParagraph"] = ps[0] if len(ps) == 1 else None
        w = [r["witness_primary"] for r in s["lines"]]
        s["label"] = (" / ".join(ps) + ", " if ps else "") + (w[0] if len(w) == 1 else f"{w[0]} – {w[-1]}")
        s["witness"] = "+".join(dict.fromkeys(x[0] for x in w))
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows)
    src = {
        "type": "hittite-oldest-witness-edition-dependent",
        "composition": f"Illuyanka (CTH 321), columns {'I–II' if ch == 1 else 'III–IV'} of exemplar A, with lines of {'B and C' if ch == 1 else 'D'} where A is lost",
        "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the Konkordanz dates every copy to New Hittite script ('jh.'; F 'sjh.', late New Hittite) and lists no older one, so exemplar A (KBo 3.7), the only copy with all four columns and the colophon, is the copy text. A line of another copy is its own line only where A is lost, or where A's line has lost words that the copy preserves (flagged on the line); otherwise it is in duplicates[]; fills mark signs TLHdig restores on A that another copy preserves.",
        "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 321, INTR 2010-11-23). Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_i1.py). Photo check PENDING.",
        "witnesses": {
            "A": "KBo 3.7 (Bo 20): columns I–IV and the colophon, 123 lines.", "B": "KUB 17.5 (Bo 2909): column I, 25 lines.",
            "C": "KUB 17.6 (Bo 2378): columns I and IV, 51 lines.",
            "D": "KBo 34.33 (€1) + KUB 12.66 (€2): 45 lines, columns I, III, IV. The edition and TLHdig join the pieces; the Konkordanz records that J. L. Miller rejected the join (18.3.2010). The first four lines of €1 carry no column label in TLHdig (refId 1D.0a).",
            "E": "KUB 36.54 (Bo 8997): column I, 6 lines.", "F": "KBo 12.83 (577/t): column I, 7 lines; late New Hittite; writes the serpent as {MUŠ}il-li-un-ki-.",
            "G": "KBo 12.84 (+) KBo 13.84: 9 lines, no column label in TLHdig; writes the goddess Inara as {d}KAL.", "H": "KBo 22.99 + KBo 69.2: 12 lines, no column label in TLHdig.",
            "not in TLHdig": "Bo 5881 (Konkordanz '321.G?'), which the Konkordanz gives as a duplicate of A i 11′–20′ and ii 15′–23′."},
        "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged except that the private-use character for EZEN₄ is replaced by the sign's name and TLHdig's stand-in '?°?' by ▒ (a possible lost word) or by the sign's name (superfluous signs, A i 12, D iv 8′); a reading aid back-rendered from the transliteration, not a facsimile.",
                        "E. Rieken et al., hethiter.net/: CTH 321 (exemplar pages A–D, read 2026-12-21): paragraph numbers only; text and translation not copied."],
        "numbering": "refId ILLU-WOH-{chapter}.{col}:{n} = exemplar A, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′); ILLU-WOH-{chapter}{copy}.{col}:{n} = a line of another copy (0 = no column label). tlhdigClauseIds = TLHdig's clause ids, one series for every copy; all pairing is by these ids. editionParagraph = the edition's §. Segments follow the rulings on the tablet; their labels are structural, and the Editor writes the sense labels.",
        "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; «x» or <<x>> superfluous; *x* written over an erasure; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
        "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
        "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
        "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 321_XML_MYTH/{f}.xml" for f in FILES.values()]}
    json.dump({"schemaVersion": 1, "bookSlug": "illuyanka-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} fills {sum(len(r.get('fills', [])) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))} parallels {sum(len(r['duplicates']) for r in rows)}")
    for s in segs:
        print(" ", s["id"], len(s["lines"]), s["label"])
