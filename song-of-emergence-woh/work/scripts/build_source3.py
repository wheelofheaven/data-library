"""Build source-hit-3.json (column III + tablet B right column) and
source-hit-4.json (column IV + colophon + tablet B left column) for
song-of-emergence-woh from the parse_any.py output.

Usage: python3 -I build_source3.py <dir with A3.json A4.json B3.json B4.json> <out dir>

Mechanical except for two orchestrator decisions, both labelled in the data:
- the text alignment of tablet B with tablet A (by shared words; the edition's
  clause numbers are per manuscript and do not align the two tablets), and
- the six fills: places where TLHdig restores a sign on A that B preserves.
Segment labels are structural; the Editor writes sense labels.
"""
import json
import sys

d, out = sys.argv[1], sys.argv[2]
A3 = json.load(open(f"{d}/A3.json", encoding="utf-8"))
A4 = json.load(open(f"{d}/A4.json", encoding="utf-8"))
B3 = json.load(open(f"{d}/B3.json", encoding="utf-8"))
B4 = json.load(open(f"{d}/B4.json", encoding="utf-8"))
assert (len(A3), len(A4), len(B3), len(B4)) == (51, 35, 16, 4)

FRAG = {"1": "KUB 33.120", "2": "KUB 33.119", "3": "KUB 48.97", "4": "KUB 36.31",
        "5": "KBo 52.10", "6": "CHDS 6.157"}


def pid(label):
    """1′ -> 1p, 62″ -> 62pp."""
    return label.replace("′", "p").replace("″", "pp")


def frags(code):
    return [FRAG[x] for x in code.lstrip("€").split("+")]


def witness_A(L, col, colline):
    fs = frags(L["frag"])
    if len(fs) == 1 and "/" not in L["lnr"]:
        if L["lnr"].strip() == "{€1} Rs. IV 26′":  # column line 35′, KUB 33.120's own iv 26′
            return f"A {col.lower()} {colline} = KUB 33.120 iv 26′"
        return f"{fs[0]} {col.lower()} {colline}"
    own = L["lnr"].split("}", 1)[1].split("/")[0].strip() if "/" in L["lnr"] else None
    s = f"A {col.lower()} {colline} (joined line: {' + '.join(fs)}"
    if own:
        s += f"; {fs[0] if fs[0] != 'KUB 33.120' or len(fs) == 1 else 'KUB 33.120'} own line {own}"
    return s + ")"


def flags_for(L):
    f = []
    t = L["translit"]
    if t.count("⸢") != t.count("⸣"):
        f.append("TLHdig damage markup is unbalanced on this line; kept exactly as TLHdig has it; for the Hittitologist and photo check.")
    if "<<" in t:
        f.append("<<x>> = TLHdig 〈〈x〉〉, a superfluous or erased sign; TLHdig gives no note here unless tlhdigNotes says so.")
    elif "<" in t:
        f.append("<x> = TLHdig 〈x〉, a sign the scribe omitted, supplied by the edition.")
    if "˽" in t:
        f.append("˽ = TLHdig's joining mark between two Akkadograms written as one unit; kept as given.")
    if "(_)" in t:
        f.append("(_) = TLHdig placeholder for a possible further lost word; kept as given.")
    if "(space)" in t:
        f.append("(space) = TLHdig <space/> inside a lost stretch: TLHdig's estimate of the width of the gap, "
                 "not uninscribed surface; it restores nothing. Kept as given.")
    if "(!?)" in t:
        f.append("(!?) = TLHdig corr c=\"!?\": a corrected sign that is itself doubtful; kept as given.")
    for g in L.get("gaps_after") or ([L["gap_after"]] if L["gap_after"] else []):
        n_w = len(L["words"])
        aw = g.get("after_word", n_w)
        if g.get("at_head"):
            where = "at the head of this line"
        elif g.get("t") == "line":
            where = "after this line"
        else:  # no t="line": a mark on the line itself, at the point given
            where = (f"on this line, after {L['words'][aw - 1]}" + (" (at the line's end)" if aw >= n_w else ""))
        f.append(f"TLHdig gap note {where}: '" + str(g.get("c")) + "'.")
    if "…(?)" in t:
        f.append("…(?) = TLHdig's lost-word placeholder with a '?' correction: a possible lost word; kept as given.")
    return f


def row(L, refid, witness, att="primary"):
    clauses = ([L["continues_clause"]] if L["continues_clause"] else []) + L["clauses"]
    r = {"n": L["line"], "refId": refid, "translit": L["translit"], "cuneiform": L["cu"],
         "witness_primary": witness, "tlhdigLabel": L["lnr"], "attestation_line": att,
         "duplicates": [], "restored": bool(L["restorations"]), "broken": L["has_break"],
         "damaged": L["has_damage"], "editionLines": clauses,
         "tlhdigClauseIds": ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + L["clause_ids"]}
    if L["restorations"]:
        r["restorations"] = L["restorations"]
    # a TLHdig <space/> inside a break is a width estimate, not a restoration
    rest = [x for x in L["restorations"] if x.replace("(space)", "").strip(" -.…x")]
    r["restored"] = bool(rest)
    if rest:
        r["restorations"] = rest
    else:
        r.pop("restorations", None)
    if L["logograms"]:
        r["logograms"] = L["logograms"]
    if L["notes"]:
        r["tlhdigNotes"] = [{"n": nt.get("n"), "afterText": nt["after"], "text_de": nt["text"]} for nt in L["notes"]]
    if L["ruling_after"]:
        r["ruling_after"] = L["ruling_after"]
    fl = flags_for(L)
    if fl:
        r["flags"] = fl
    return r


# ---- tablet B right column against A column III (orchestrator alignment, by shared words)
ALIGN = {  # A iii line -> B r. col. lines
    "27′": ["3′"], "28′": ["4′"], "30′": ["7′"], "31′": ["8′"], "32′": ["9′"], "33′": ["10′"],
    "34′": ["11′"], "35′": ["12′"], "36′": ["13′", "14′"], "37′": ["15′"],
}
ALIGN_ID = {  # B lines sharing no word with A, placed by TLHdig's clause ids (approximate)
    "26′": ["1′"], "27′": ["2′"], "28′": ["5′"], "29′": ["5′"], "30′": ["6′"], "38′": ["16′"],
}
B_ONLY = []
FILLS = {  # A iii line -> (B line, B signs, what it closes)
    "28′": ("4′", "a[r-", "the first sign of [a]r-nu-nu-un, restored on A, is preserved on B"),
    "31′": ("8′", "DINGIR{MEŠ}-iš", "[DINGIR{MEŠ}-i]š, restored on A, is preserved on B"),
    "32′": ("9′", "{d}EN.⸢KI⸣-an-na", "the {d}E of [{d}E]N.KI, restored on A, is preserved on B"),
    "33′": ("10′", "⸢iš-ta⸣-ma-aš-ke!-et-ta", "[iš-t]a-, restored on A, is preserved (damaged) on B"),
    "34′": ("11′", "na-ia-an-ni-it", "[na-ia]-an-ni-it, restored on A, is preserved on B"),
    "35′": ("12′", "[ku-i]t-ki šal-⸢li⸣ ma-a-⸢al⸣",
            "t-ki šal-li ma-a-al of A's restored [… ku-it-ki šal-li ma-a-a]l is preserved on B; ku-i is restored on B as well"),
}
Bmap = {b["line"]: b for b in B3}
Amap = {a["line"]: a for a in A3}

SEG3 = [  # id, paragraph, A lines (TLHdig column labels)
    ("iii-p18", "§ 18″", ["1′"]),
    ("iii-p19", "§ 19″", [f"{i}′" for i in range(2, 22)]),
    ("iii-p20", "§ 20″", [f"{i}′" for i in range(22, 30)]),
    ("iii-p21", "§ 21″", [f"{i}′" for i in range(30, 40)]),
    ("iii-B", None, None),
    ("iii-p22", "§ 22″", ["40′"]),
    ("iii-p23", "§ 23‴", ["62″", "63″"]),
    ("iii-p24", "§ 24‴", ["64″", "65″", "66″"]),
    ("iii-p25", "§ 25‴", [f"{i}″" for i in range(67, 73)]),
]
assert [a["line"] for a in A3] == [x for s in SEG3 if s[2] for x in s[2]]
rul3 = [a["line"] for a in A3 if a["ruling_after"]]
assert rul3 == ["1′", "21′", "29′", "39′", "63″", "66″", "72″"], rul3

segs3 = []
for sid, para, lines in SEG3:
    if sid == "iii-B":
        seg = {"id": sid, "editionParagraph": None, "witness": "B",
               "label": "Tablet B (KUB 36.1), right column 1′–16′: the duplicate of A iii 26′–38′, given as its own lines (founder ruling 2026-12-19)",
               "preceding_lacuna": None, "lines": []}
        for b in B3:
            par = [a for a, bs in ALIGN.items() if b["line"] in bs]
            pid_ = [a for a, bs in ALIGN_ID.items() if b["line"] in bs]
            r = row(b, f"EMRG-WOH-B:{pid(b['line'])}", f"KUB 36.1 (B) r. col. {b['line']}", "duplicate-B")
            r["editionLines"] = []  # KUB 36.1 carries TLHdig clause ids only, no edition line numbers
            r["parallelInA"] = [f"EMRG-WOH-III:{pid(a)}" for a in (par or pid_)]
            r["alignment"] = ("paired with A by shared words (orchestrator)" if par else
                              "shares no word with A; placed by TLHdig's clause ids, which are one series for A and B: at clause level the words A and B "
                              "share carry the same id (one exception: uezzi B 229 against uwaši A 230); a line pairing is approximate only "
                              "because the two tablets break their lines at different places")
            seg["lines"].append(r)
        segs3.append(seg)
        continue
    lab = f"{para}, A iii {lines[0]}–{lines[-1]}" if len(lines) > 1 else f"{para}, A iii {lines[0]}"
    if sid == "iii-p22":
        lab += " (the upper part of column III breaks off; iii 41′–61″ are lost)"
    if sid == "iii-p23":
        lab += " (on KUB 36.31 joined to KUB 33.120, after the gap)"
    if sid == "iii-p25":
        lab += " (column III ends)"
    seg = {"id": sid, "editionParagraph": para, "label": lab,
           "preceding_lacuna": {"type": "damage", "text": "A gap of about 20 lines (TLHdig: 'Lücke von ca. 20 Zeilen'); TLHdig resumes the numbering at iii 62″ on the piece KUB 36.31 joined to KUB 33.120.", "approx_lines_missing": 20, "i18n": {"en": "[About 20 lines are lost here.]"}} if sid == "iii-p23" else None,
           "lines": []}
    for ln in lines:
        a = Amap[ln]
        att = "primary-with-fills" if ln in FILLS else "primary"
        r = row(a, f"EMRG-WOH-III:{pid(ln)}", witness_A(a, "III", ln), att)
        dups = [(b, "shared words") for b in ALIGN.get(ln, [])] + [(b, "TLHdig clause id") for b in ALIGN_ID.get(ln, [])]
        if dups:
            r["duplicates"] = [{"witness": f"KUB 36.1 (B) r. col. {b}", "refId": f"EMRG-WOH-B:{pid(b)}",
                                "translit": Bmap[b]["translit"], "pairing": basis} for b, basis in dups]
        if ln == "67″":
            r.setdefault("flags", []).append("na-aš! : TLHdig's transliteration corrects the sign to aš, but its own mrp parse is n=an=šši=kan, "
                                             "which implies the sign as written (an); for the Hittitologist and photo check.")
        if ln in FILLS:
            b, signs, closes = FILLS[ln]
            r["fills"] = [{"witness": f"KUB 36.1 (B) r. col. {b}", "translit": signs, "closes": closes}]
        seg["lines"].append(r)
    segs3.append(seg)

# ---- column IV
SEG4 = [
    ("iv-p26", "§ 26⁗", 1, 5),
    ("iv-p27", "§ 27⁗", 6, 16),
    ("iv-p28", "§ 28⁗", 17, 27),
    ("iv-p29", "§ 29⁗", 28, 35),
]
rul4 = [i + 1 for i, a in enumerate(A4) if a["ruling_after"]]
assert rul4 == [5, 16, 27, 35], rul4
segs4 = []
for sid, para, x, y in SEG4:
    lab = f"{para}, A iv {x}′–{y}′"
    if sid == "iv-p29":
        lab += " (the colophon)"
    seg = {"id": sid, "editionParagraph": para, "label": lab, "preceding_lacuna": None, "lines": []}
    for i in range(x, y + 1):
        a = A4[i - 1]
        colline = f"{i}′"
        r = row(a, f"EMRG-WOH-IV:{i}p", witness_A(a, "IV", colline))
        r["n"] = colline
        if i == 35:
            assert a["lnr"].strip() == "{€1} Rs. IV 26′"
            r.setdefault("flags", []).append(
                "TLHdig labels this line only by KUB 33.120's own number (iv 26′); it follows A iv 34′ (= KUB 33.120 iv 25′), "
                "so its column number 35′ is derived by the orchestrator, not given by TLHdig.")
        seg["lines"].append(r)
    segs4.append(seg)
segB4 = {"id": "iv-B", "editionParagraph": None, "witness": "B",
         "label": "Tablet B (KUB 36.1), left column: four line remnants (TLHdig: not placeable in the text)",
         "preceding_lacuna": None, "lines": []}
for b in B4:
    r = row(b, f"EMRG-WOH-B:L{pid(b['line'])}", f"KUB 36.1 (B) l. col. {b['line']}", "duplicate-B")
    r["editionLines"] = []
    r["alignment"] = ("B's left column, which TLHdig says cannot be placed in the rest of the text ('die sich nicht in den restlichen Text einordnen lässt'); "
                      "its clause ids 293–296 follow A's last clause id (292) and coincide with the edition line numbers of A iv 31′–34′; "
                      "the remnants share no word with A iv 31′–35′")
    segB4["lines"].append(r)
segs4.append(segB4)

COMMON = {
    "type": "hittite-oldest-witness-edition-dependent",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness): tablet A (KBo 52.10+ = KUB 33.120+), a New Hittite copy, is the oldest and fullest witness; no Middle Hittite manuscript exists. Tablet B (KUB 36.1), also New Hittite, overlaps A iii 24′–38′ with different wording in places; by founder ruling 2026-12-19 B's lines are given as their own segment, each A line names its B parallel, and B fills A only where B preserves signs TLHdig restores on A (labelled fills). Gaps stay gaps.",
    "method": "Edition-dependent, labelled (founder ruling 2026-12-14). Transliteration as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), from the Mythen der Hethiter edition (Rieken et al.). Sign values, break marks, damage marks and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_source3.py). Photo check against the Mainz Fotoarchiv PENDING.",
    "witnesses": {
        "A": "CTH 344 A = KBo 52.10+: KUB 33.120 (Bo 2388, €1) + KUB 33.119 (Bo 3892, €2) + KUB 48.97 (Bo 4301, €3) + KUB 36.31 (Bo 6972, €4) + KBo 52.10 (1194/u, €5) + CHDS 6.157 (Bo 4627, €6). Ḫattuša; New Hittite script; copied by the scribe Ašḫapala (colophon, A iv 28′–35′).",
        "B": "CTH 344 B = KUB 36.1 (Bo 3120), New Hittite: right column 1′–16′ (TLHdig clause ids 216–234; parallel to A iii 26′–38′ by the pairing given), left column four remnants (ll. 293–296)."
    },
    "readingAids": [
        "cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged; a reading aid back-rendered from the transliteration, not a facsimile (▒ = lost sign; restored signs drawn like preserved ones).",
        "E. Rieken et al., hethiter.net/: CTH 344: paragraph numbers only (§ 18″–29⁗, read 2026-12-19); its text and translation are not copied.",
        "TLHdig mrp fields (lemma, German gloss, morphology; CC BY 4.0) in the copy-text file, as a lexical aid; not copied."
    ],
    "notation": "As source-hit-1/2.json: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … TLHdig lost-word placeholder; …(?) a possible lost word; (_) possible further lost word; ! corrected sign; (?) uncertain; (!?) doubtful correction; <x> omitted sign supplied by the edition; <<x>> superfluous or erased; (space) TLHdig <space/>, inside a break a width estimate of the gap; determinatives in {}; logograms in capitals, typed in each line's logograms list.",
    "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 344. Changes made: markup converted; segments, alignment, fills, restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.",
    "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
    "fetchedAt": "2026-12-19 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
    "copyTextFiles": ["TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 344_XML_MYTH/KBo 52.10+.xml", "TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 344_XML_MYTH/KUB 36.1.xml"],
}

for n, segs, comp, num in [
    (3, segs3, "CTH 344, tablet A, column III, with tablet B (KUB 36.1) right column",
     "refId EMRG-WOH-III:{n}p / {n}pp = A column III line n′ / n″ as numbered in TLHdig Beta 0.4 (frozen; the 2012 edition numbered differently). EMRG-WOH-B:{n}p = KUB 36.1 right column n′. editionLines = the edition's line numbers (TLHdig clb nr), on A lines only; KUB 36.1 has none. tlhdigClauseIds = TLHdig's clause ids (clb id), one series for A and B. The A–B pairing (duplicates, parallelInA) is by shared words where A and B share words (orchestrator), otherwise by TLHdig clause id; at clause level the ids of the words A and B share agree (one exception, uezzi B 229 / uwaši A 230), and a line pairing is approximate only because the tablets break lines differently; each pairing names its basis. editionParagraph = the edition's §. Segment labels are structural; sense labels are written by the Editor."),
    (4, segs4, "CTH 344, tablet A, column IV and colophon, with tablet B (KUB 36.1) left column",
     "refId EMRG-WOH-IV:{n}p = A column IV line n′ in TLHdig Beta 0.4's column numbering (lines on joined pieces carry two numbers in TLHdig, the piece's own and the column's; the column's is used, the piece's stays in tlhdigLabel). IV:35p is derived (see its flag). EMRG-WOH-B:L{n}p = KUB 36.1 left column n′. Segment labels are structural; sense labels are written by the Editor."),
]:
    src = dict(COMMON)
    src["composition"] = f"Song of Emergence (Kingship in Heaven), {comp}"
    src["numbering"] = num
    doc = {"schemaVersion": 1, "bookSlug": "song-of-emergence-woh", "chapter": n,
           "composition": comp, "source": src, "segments": segs}
    json.dump(doc, open(f"{out}/source-hit-{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [r for s in segs for r in s["lines"]]
    print(f"ch{n}: lines {len(L)} segments {len(segs)} restored {sum(r['restored'] for r in L)} "
          f"fills {sum(1 for r in L if r.get('fills'))} flags {[(r['refId'], len(r['flags'])) for r in L if r.get('flags')]}")
