"""Build source-hit-1.json and source-hit-2.json for telipinu-woh (CTH 324.1, first version)
from parse_any.py output.

Usage: python3 -I build_t1.py <parsed dir> <out dir>

Rules carried over from the Song of Ullikummi and Illuyanka (founder rulings
2026-12-19 / 2026-12-21): copy text = exemplar A (KUB 17.10 + KBo 55.8, Middle
Hittite script), TLHdig Beta 0.4, edition-dependent; a line of copy B is its own
line only where A is lost; elsewhere the copies are in duplicates[] and fills.
The other versions (CTH 324.2-.9) are never used. Pairing by TLHdig clause id.
Chapter 1 = columns I-II, chapter 2 = columns III-IV (founder, 2026-12-21).
"""
import json
import re
import sys

d, outdir = sys.argv[1], sys.argv[2]


def load(n, col, own=False):
    """own=True: number the lines by the first half of a double label (Vs. I 1′/Rs.? lk. Kol. 12′)"""
    L = [x for x in json.load(open(f"{d}/{n}.json", encoding="utf-8")) if x["words"]]  # entries without words hold a gap note or no signs
    for x in L:
        x["col"], x["n"] = col, x["line"]
        if own:
            x["n"] = re.search(r"(\d+[′″]*)$", x["ownLine"]).group(1)
    return L


# A: KBo 55.8 (€2) keeps its own numbering where it stands alone (columns "Ia", "IIa");
# joined lines carry the number of KUB 17.10 (€1).
a1 = load("A1a", "Ia")
for x in a1[11:]:
    x["col"], x["n"] = "I", re.search(r"(\d+[′″]*)$", x["ownLine"]).group(1)
A = a1 + load("A1", "I") + load("A2a", "IIa") + load("A2", "II") + load("A3", "III") + load("A4", "IV")
b0 = load("B0", "?")
B = load("B1", "I") + b0
for x in b0:  # KBo 34.24+ gives no column for €1-€3; columns as on the edition's page for exemplar B
    x["col"] = {"€2": "II", "€3": "III", "€1": "IV"}[x["frag"]]
b4 = load("B4", "IV")
for x in b4:  # "2′/lk. Kol. 1′" (€1+4) runs on from €1 1′; €4 alone runs on as 11′-14′
    x["n"] = re.search(r"(\d+[′″]*)$", x["ownLine"]).group(1) if "/" in x["lnr"] else x["line"]
B += load("B3", "III") + b4
C = load("C0", "0")
assert (len(A), len(B), len(C)) == (175 + 1, 59, 9), (len(A), len(B), len(C))
FILES = {"A": "KUB 17.10+", "B": "KBo 34.24+", "C": "KBo 48.246"}
PIECE = {"A": {"1": "KUB 17.10", "2": "KBo 55.8"}, "B": {"1": "KBo 34.24", "2": "KUB 33.3", "3": "KBo 38.162", "4": "KUB 33.1", "5": "KUB 33.2"}}
COLNAME = {"Ia": "i (KBo 55.8)", "IIa": "ii (KBo 55.8)", "I": "i", "II": "ii", "III": "iii", "IV": "iv", "0": ""}


def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


def pid(label):
    return label.replace("″", "pp").replace("′", "p")


def refid(sig, L):
    ch = "2" if L["col"] in ("III", "IV") else "1"
    return f"TELI-WOH-{ch}{'' if sig == 'A' else sig}.{L['col']}:{pid(L['n'])}"


def witness(sig, L):
    s = " ".join(x for x in (sig, COLNAME[L["col"]].split(" (")[0], L["n"]) if x)
    fr = L["frag"].replace("€", "")
    return s + " (" + (" + ".join(PIECE[sig][x] for x in fr.split("+")) if fr else FILES[sig]) + ")"


def num(L):
    return int(re.match(r"\d+", L["n"]).group())


# the edition's paragraphs: first line of each
START = {"A": {"Ia": [(1, "§ 1′"), (6, "§ 2′"), (10, "§ 3′")], "I": [(1, "§ 3′"), (5, "§ 4′"), (10, "§ 5′"), (16, "§ 6′"), (21, "§ 7′"), (26, "§ 8′"), (32, "§ 9′"), (36, "§ 10′")],
               "IIa": [(1, "§ 11″"), (4, "§ 12″"), (9, "§ 13″"), (16, "§ 14″")],
               "II": [(1, "§ 15″"), (2, "§ 16″"), (3, "§ 17″"), (9, "§ 18″"), (12, "§ 19″"), (15, "§ 20″"), (19, "§ 21″"), (22, "§ 22″"), (28, "§ 23″"), (33, "§ 24″")],
               "III": [(1, "§ 25″"), (3, "§ 26″"), (8, "§ 27″"), (13, "§ 28″"), (21, "§ 29″"), (24, "§ 30″"), (28, "§ 31″"), (35, "§ 32″")],
               "IV": [(1, "§ 34‴"), (4, "§ 35‴"), (8, "§ 36‴"), (14, "§ 37‴"), (20, "§ 38‴"), (27, "§ 39‴"), (32, "§ 40‴")]},
         "B": {"III": [(1, "§ 30″"), (2, "§ 31″"), (9, "§ 32″"), (13, "§ 33″")]}}


def para_of(sig, L):
    if "″" in L["n"]:
        return "§ 33″"
    st = [p for k, p in START.get(sig, {}).get(L["col"], []) if k <= num(L)]
    return st[-1] if st else None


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
    elif re.search(r"<\S", t):
        f.append("<x> = TLHdig 〈x〉, a sign the scribe omitted, supplied by the edition.")
    if "*" in t:
        f.append("*x* = TLHdig Rasur brackets (ras_in/ras_fin): signs written over an erasure; kept as given.")
    if "˽" in t:
        f.append("˽ = TLHdig's joining mark between two logograms written as one unit; kept as given.")
    if "[ ]" in t:
        f.append("[ ] = an empty bracket in TLHdig: the edge is damaged, and the edition marks no text as lost.")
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
    r = {"n": L["n"], "refId": refid(sig, L), "translit": L["translit"], "cuneiform": L["cu"].replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),  # "?°?" = TLHdig's stand-in for (_) or for a superfluous sign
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
def rng(sig, X, col, x, y, mark="′"):
    return [(sig, L) for L in X if L["col"] == col and x <= num(L) <= y and ("″" in L["n"]) == (mark == "″")]


CH = {
    1: [("The beginning of the tablet is lost.", None, "[The beginning of the tablet is lost.]", rng("A", A, "Ia", 1, 11) + rng("A", A, "I", 1, 39)),
        ("Lost lines at the head of column II, number unknown.", None, "[An unknown number of lines is lost.]", rng("A", A, "IIa", 1, 19)),
        ("Lücke von etwa drei Zeilen (TLHdig)", 3, "[About 3 lines are lost.]", rng("A", A, "II", 1, 36))],
    2: [(None, None, None, rng("A", A, "III", 1, 35) + rng("B", B, "III", 9, 13)),
        ("Lücke unbekannter Größe (TLHdig)", None, "[An unknown number of lines is lost.]", rng("B", B, "III", 1, 9, "″")),
        ("Column III breaks off here (TLHdig); its remaining lines are lost.", None, "[The rest of column III is lost.]", rng("A", A, "IV", 1, 35))],
}
SEG_IDS = {1: ["telipinu-named", "the-pillar", "telipinu-angry", "mist-and-smoke", "telipinu-leaves", "the-famine", "the-search", "the-eagle", "the-storm-god-searches", "another-searcher", "the-cities", "the-destruction", "the-gods-act", "the-burning", "traces", "evil", "malt-and-soothing", "the-water", "the-soothing", "the-fig", "the-olive", "malt-honey-fat", "the-sprinkled-roads", "telipinu-returns"],
           2: ["the-anger-stopped", "kamrushepa-speaks", "the-evil-taken", "firewood-and-what-is-dry", "the-fire", "the-anger-let-go", "assembly-under-the-hawthorn", "the-evil-taken-again", "a-name", "traces-copy-b", "the-wool", "the-storm-god-comes", "out-of-the-house", "the-vats-below", "telipinu-comes-home", "the-tree", "what-lies-in-it"]}
A_IDS = {i for L in A for i in ids_of(L)}
textids = {i for c in CH.values() for p in c for _, L in p[3] for i in ids_of(L)}
print("clauses in no line of the text:", sorted({i for Ls in (A, B, C) for L in Ls for i in ids_of(L)} - textids))
LICENSE = "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 324.1. Changes made: markup converted; segments, gap lines, parallels, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain."
for ch, parts in CH.items():
    segs, cur, k = [], None, 0
    for lac, nl, en, seq in parts:
        cur = None if lac else cur
        for j, (sig, L) in enumerate(seq):
            if cur is None:
                k += 1
                cur = {"id": SEG_IDS[ch][k - 1], "label": "", "preceding_lacuna": None, "lines": []}
                if lac and j == 0:
                    cur["preceding_lacuna"] = {"type": "damage", "text": lac, "approx_lines_missing": nl, "i18n": {"en": en}}
                segs.append(cur)
            fills = fills_for(L) if sig == "A" else []
            r = row(L, sig, ("primary-with-fills" if fills else "primary") if sig == "A" else "duplicate-B-in-A-gap")
            add_parallels(r, L, sig)
            if fills:
                r["fills"] = fills
            if "\U00100009" in L["cu"]:
                r.setdefault("flags", []).append("cuneiform: TLHdig writes the sign EZEN₄ with a private-use character that ordinary fonts cannot show; the sign's name stands in its place.")
            if "< >" in L["translit"]:
                r.setdefault("flags", []).append("< > = TLHdig ‹ ›: the edition marks something omitted here (the clause has no verb) and supplies nothing.")
            if L["n"] == "10′" and L["col"] == "IV" and sig == "A":
                r.setdefault("flags", []).append("TLHdig numbers this line 10′, between 10 and 11; kept as given.")
            if sig == "B":
                r["inAGap"] = {"clauseIds": [i for i in ids_of(L) if i not in A_IDS] or ids_of(L), "basis": "A is lost here; the line is given from copy B"}
            cur["lines"].append(r)
            if L["ruling_after"] and not (sig == "A" and L["col"] == "III" and L["n"] == "35"):
                cur = None
    for s in segs:
        ps = [p for p in dict.fromkeys(r["editionParagraph"] for r in s["lines"]) if p]
        s["editionParagraph"] = ps[0] if len(ps) == 1 else None
        w = [re.sub(r"^A (ii?) (.*?) \(KBo 55\.8\)$", r"A (KBo 55.8) \1 \2", r["witness_primary"]).split(" (KUB")[0].split(" (KBo 3")[0] for r in s["lines"]]
        s["label"] = " / ".join(ps) + ", " + (w[0] if len(w) == 1 else f"{w[0]} – {w[-1]}")
        s["witness"] = "+".join(dict.fromkeys(x[0] for x in w))
    rows = [r for s in segs for r in s["lines"]]
    assert k == len(SEG_IDS[ch]), (k, [(s["label"]) for s in segs])
    assert len({r["refId"] for r in rows}) == len(rows)
    src = {
        "type": "hittite-oldest-witness-edition-dependent",
        "composition": f"Telipinu, first version (CTH 324.1), columns {'I–II' if ch == 1 else 'III–IV'} of exemplar A" + (", with lines of B where A is lost" if ch == 2 else ""),
        "copyTextRule": "Founder rule 2026-12-01 (oldest witness): exemplar A (KUB 17.10 + KBo 55.8) is the fullest copy and, like B, is dated by the Konkordanz to Middle Hittite script ('mh.'); C is not dated. A is the copy text. A line of B is its own line only where A is lost; otherwise the copies are in duplicates[]; fills mark signs TLHdig restores on A that another copy preserves. The other versions of the myth (CTH 324.2–.9) are separate texts and are not used.",
        "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 324.1, INTR 2012-05-10). Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_t1.py). Photo check PENDING.",
        "witnesses": {
            "A": "KUB 17.10 (Bo 2303, €1) + KBo 55.8 (445/z, €2): columns I–IV, 176 lines. Join by M. Dijkstra (Konkordanz, 17.1.2012). TLHdig labels the columns of KBo 55.8 'Rs.?'; the edition's page places them in columns I and II, and so does this file (refIds 1.Ia, 1.IIa where KBo 55.8 stands alone). The end of column IV is lost: no colophon.",
            "B": "KBo 34.24 (€1) + KUB 33.3 (€2) (+) KBo 38.162 (€3) (+) KUB 33.1 (€4) (+) KUB 33.2 (€5): 59 lines with signs, parts of columns I–IV.",
            "C": "KBo 48.246 (270/e): 9 lines, bought, find-spot unknown; no column label.",
            "445/z": "The edition lists this number both as KBo 55.8 (324.1 A) and as an unpublished copy D of the third version (324.3)."},
        "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged except that the private-use character for EZEN₄ is replaced by the sign's name and TLHdig's stand-in '?°?' by ▒; a reading aid back-rendered from the transliteration, not a facsimile.",
                        "E. Rieken et al., hethiter.net/: CTH 324.1 (exemplar pages A–C, read 2026-12-21 at hethport.net): paragraph numbers and columns only; text and translation not copied."],
        "numbering": "refId TELI-WOH-{chapter}.{col}:{n} = exemplar A, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″); Ia and IIa = the lines of KBo 55.8 in its own count; TELI-WOH-{chapter}{copy}.{col}:{n} = a line of another copy (0 = no column label). tlhdigClauseIds = TLHdig's clause ids, one series for every copy; all pairing is by these ids. editionParagraph = the edition's §. Segments follow the rulings on the tablet; their labels are structural, and the Editor writes the titles.",
        "notation": "As the Song of Ullikummi and Illuyanka: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) or _ possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; *x* written over an erasure; : a gloss wedge; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
        "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
        "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
        "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 324_XML_MYTH/{f}.xml" for f in ("KBo 55.8+", "KBo 34.24+", "KBo 48.246")]}
    json.dump({"schemaVersion": 1, "bookSlug": "telipinu-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} fills {sum(len(r.get('fills', [])) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))} parallels {sum(len(r['duplicates']) for r in rows)}")
    for s in segs:
        print(" ", s["id"], len(s["lines"]), s["label"])
