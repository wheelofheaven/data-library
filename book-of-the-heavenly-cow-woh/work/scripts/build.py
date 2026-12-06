#!/usr/bin/env python3
"""Build source-egy-1..4.json for book-of-the-heavenly-cow-woh from the settled
referee readings (S1 cols 1-21, S1b cols 22-50, S2b cols 51-95 + V1-V19, T shrine).
Run with python3 -I. Writes only into dl/book-of-the-heavenly-cow-woh/."""
import json, os, sys, collections

SP = "/private/tmp/claude-501/s/135139483147/scratchpad"
R = SP + "/round/cow/referee"
OUT = SP + "/dl/book-of-the-heavenly-cow-woh"
BOOK = "book-of-the-heavenly-cow-woh"

# ---------------------------------------------------------------- inputs
s1 = json.load(open(R + "/S1/final.json"))["columns"]
s1b = json.load(open(R + "/S1b/final.json"))["columns"]
s2b = json.load(open(R + "/S2b/final.json"))
T = json.load(open(R + "/T/final.json"))["columns"]

SETI = collections.OrderedDict()
for src, recs in (("S1", [c for c in s1 if c["col"].isdigit() and int(c["col"]) <= 21]),
                  ("S1b", s1b), ("S2b", s2b)):
    for c in recs:
        wr = c["witness_reading"]
        SETI[c["col"]] = dict(c, referee=src,
                              wit="SETI-N" if wr.startswith("Naville") else "SETI-L")
assert [k for k in SETI if k.isdigit()] == [str(i) for i in range(1, 96)], "Seti cols"
assert [k for k in SETI if k.startswith("V")] == ["V%d" % i for i in range(1, 20)]
TUT = collections.OrderedDict((c["col"], c) for c in T)

# ---------------------------------------------------------------- cuts
# Seti: list of substrings where a new piece starts (searched in order).
# ("LAST", s) = last occurrence.
SCUT = {
    "1": ["wn.ꞽn rmṯ"], "2": ["wn.ꞽn [...]"], "3": ["ḏd.ꞽn ḥm=f"],
    "5": ["ꞽꞽ=⸢k⸣"], "6": ["ꞽn n=ꞽ n ꞽ‹?›"], "7": ["ḏd.ꞽn=sn"], "8": ["ḏd.ꞽn Rꜥ"],
    "10": ["ḏd.ꞽn ḥm n Nnw"], "11": ["ḏd.ꞽn ḥm n Rꜥ"], "12": ["ḏd.ꞽn=sn"],
    "13": ["ꞽw.ꞽn", "ḏd.ꞽn ḥm n nṯr pn"], "14": ["ḏd.ꞽn ḥm n Rꜥ"], "15": ["ḏd.ꞽn"],
    "17": ["ḏd.ꞽn ḥm n nṯr pn"], "18": ["ḥr nḏ"], "19": ["ꞽw.n r=f"],
    "21": ["‹?›.ꞽn ḥm n nswt-bꞽty"], "22": ["wn.ꞽn ꜣḥ.wt", "šmt ꞽn"],
    "24": ["ḏd.ꞽn ḥm n Rꜥ n nṯrt tn", "ḏd.ꞽn ḥm n Rꜥ"],
    "26": ["ḏd.ꞽn ḥm n Rꜥ n nṯrt tn"], "27": ["ḏd.ꞽn ḥm n Rꜥ"],
    "28": ["ḏd.t.n nṯrw", "ḏd.ꞽn ḥm n"], "29": ["ḏd.ꞽn ḥm n Nnw"], "30": ["ḏd.ꞽn Nwt"],
    "31": ["ḫpr Nwt"], "32": ["ḏd.n n=f nn"], "34": ["ḥḏ r=f tꜣ"],
    "35": ["ḏd.ꞽn ḥm n nṯr pn"], "36": ["ḏd.ꞽn nṯr pn n Nwt"], "37": ["ḥm n nṯr pn"],
    "38": ["wn.ꞽn ḥm n"], "39": ["ḏd.ꞽn ḥm=f"], "40": ["[...] ‹?› nꞽwt?", "wn.ꞽn st Nwt"],
    "41": ["ḏd.ꞽn ḥm n Rꜥ", "ḏd.ꞽn ḥm n Rꜥ"], "43": ["ḫpr r ꜥt?"],
    "44": ["ḏd.tw rꜣ pn", "Ḥḥw nt m ḥr"], "45": ["sbꜣw 9"], "47": ["wꞽꜣ m"],
    "51": ["n.tꞽ ḥꜣ=f r zš"], "52": ["n.tꞽ ẖr ꜣ"], "53": ["n.tꞽ ḥr ḏꜣḏꜣ=f"],
    "54": ["n.tꞽ ḥꜣ.t(?) twt.wy"], "55": ["n.tꞽ ḥr ḏꜣḏꜣ n pꜣ"],
    "56": ["ḏd.ꞽn ḥm n nṯr pn … ꜣ"], "57": ["ḏd=k n=f sꜣw"], "58": ["ḥ … ꜥb(?)"],
    "59": ["wbn=ꞽ n=sn", "sꜣw.tw"], "60": ["… wḏ(?) ꞽw"],
    "62": ["ḏd.ꞽn ḥm n nṯr pn nꞽs", "ḏd.ꞽn ḥm n"], "64": [("LAST", "…")],
    "67": ["… n tm(?)"], "91": ["ḥr=f … n=f Šw"],
}
# TUT: (translit cut, signs cut)
TCUT = {
    "S-05": [("[...] k? n", "(A40? M17?)")],
    "W-21": [(("LAST", "ḏd.ꞽn"), "(I10 D46 M17 N35)")],
    "S-37": [("nswt? <Nb-ḫprw-Rꜥ>", "([bird] M23) <N5")],
}


def split(text, cuts):
    pos, starts = 0, [0]
    for c in cuts:
        i = text.rfind(c[1]) if isinstance(c, tuple) else text.find(c, pos + 1)
        assert i > pos and i > 0, (text, c, i, pos)
        assert text[i - 1] == " ", (text, c)
        starts.append(i)
        pos = i
    starts.append(len(text))
    return [text[a:b].strip() for a, b in zip(starts, starts[1:])]


SPIECE = {}
for col, rec in SETI.items():
    SPIECE[col] = split(rec["egy"], SCUT.get(col, []))
    assert " ".join(SPIECE[col]) == rec["egy"].strip(), col
TPIECE, TSIGN = {}, {}
for col, rec in TUT.items():
    cuts = TCUT.get(col, [])
    TPIECE[col] = split(rec["translit"], [c[0] for c in cuts])
    TSIGN[col] = split(rec["signs"], [c[1] for c in cuts])
    assert len(TPIECE[col]) == len(TSIGN[col])

# ---------------------------------------------------------------- unit plan
# seti refs: "26" whole column, "26.1" piece 1.  tut refs likewise ("S-05.0").
def S(*refs):
    return list(refs)

CH1 = [  # all Seti
    (S("1.0"), "Opening: Re, the self-created god, king of men and gods. Top of col. 1 lost in both copies."),
    (S("1.1", "2.0"), ""),
    (S("2.1", "3.0"), "Top of col. 3 lost."),
    (S("3.1", "4"), "Col. 4: Naville 1876 draws Gb fully where Lefébure hatches; the copy text keeps the gap (see variants)."),
    (S("5.0"), "Col. 5 stands in the binding gutter of the Heidelberg Lefébure scan; it is read from Naville 1876 pl. A. ḥnꜥ=f opens the unit as the referee divided it."),
    (S("5.1", "6.0"), "Col. 6 is read from Naville 1876 only (lost in the Lefébure scan gutter)."),
    (S("6.1", "7.0"), "Col. 6 portion from Naville 1876 (gutter of the Lefébure scan), labelled as a fill."),
    (S("7.1", "8.0"), ""),
    (S("8.1", "9", "10.0"), ""),
    (S("10.1", "11.0"), ""),
    (S("11.1", "12.0"), "The 'sn' at the top of col. 12 completes the last word of col. 11, so it is kept in this unit."),
    (S("12.1", "13.0"), ""),
    (S("13.1"), ""),
    (S("13.2", "14.0"), ""),
    (S("14.1", "15.0"), ""),
    (S("15.1", "16", "17.0"), ""),
    (S("17.1", "18.0"), ""),
    (S("18.1", "19.0"), ""),
    (S("19.1", "20"), "The royal cartouche in col. 19 contains Rꜥ (referee S1)."),
    (S("21.0"), ""),
    (S("21.1", "22.0"), "Joins S1 unit 21 (col. 21, the cartouche of Rꜥ) to S1b unit 1 (col. 22, the night pouring of the sḏrt-beer); S1b supersedes S1 from col. 22."),
    (S("22.1"), ""),
    (S("22.2", "23", "24.0"), "The word sꞽꜣ is divided between cols. 23 ('sꞽ-') and 24 ('ꜣ.n=s')."),
    (S("24.1"), ""),
    (S("24.2", "25"), ""),
    (S("26.0"), "Closing formula; the destruction episode ends here (referees S1 and S1b)."),
]
CH2_SETI = [
    (S("26.1", "27.0"), "Opens the withdrawal: Re's weariness."),
    (S("27.1", "28.0"), ""),
    (S("28.1"), ""),
    (S("28.2", "29.0"), ""),
    (S("29.1", "30.0"), "Two hatched lacunae in col. 30."),
    (S("30.1", "31.0"), "The damaged signs at the top of col. 31 continue Nut's reply and stay in this unit."),
    (S("31.1", "32.0"), "Large lacunae: Nut becomes the cow; Re on her back."),
    (S("32.1", "33"), ""),
    (S("34.0"), ""),
    (S("34.1", "35.0"), "Col. 35 is partial in the Lefébure scan (gutter); its portion is read from Naville 1876 pl. B and labelled as a fill. '[rmṯ]' at its head is the referee's bracket, kept as settled."),
    (S("35.1", "36.0"), "Cols. 35-36 read from Naville 1876 pl. B (Lefébure gutter)."),
    (S("36.1", "37.0"), "Cols. 36-37 read from Naville 1876 pl. B (Lefébure gutter)."),
    (S("37.1", "38.0"), "Col. 37 portion from Naville 1876 (fill); the top of col. 38 ('wꞽ ḫpr …') continues the sentence and stays here."),
    (S("38.1", "39.0"), ""),
    (S("39.1", "40.0"), "Aetiology of the Field of Offerings and the Field of Reeds. The unit is cut at the lacuna in col. 40, after 'ḫpr sḫt'; the exact boundary falls in the gap."),
    (S("40.1"), "Aetiology of the stars."),
    (S("40.2", "41.0"), ""),
    (S("41.1"), "Aetiology of the Ḥḥw supports."),
    (S("41.2", "42", "43.0"), "S1b ends this unit at 'sꜣt Nwt' but begins the next at 'ḫpr r ꜥt?'; the cut is placed at the first 'ḫpr r ꜥt?' in col. 43."),
    (S("43.1", "44.0"), "Aetiologies of the nurse and of the father carrying his son on his head."),
    (S("44.1"), "Rubric: the spell to be said over the cow figure."),
    (S("44.2", "45.0"), ""),
    (S("45.1"), ""),
    (S("46", "47.0"), ""),
    (S("47.1"), "Ends 'ky ḏd' (variant reading follows)."),
    (S("48"), ""),
    (S("49", "50"), "Captions to be written on the figure; the text runs on past col. 50."),
    (S("51.0"), "Cols. 51-55 stand right of the cow on Lefébure pl. XVII and are numbered from the right."),
    (S("51.1", "52.0"), ""),
    (S("52.1", "53.0"), ""),
    (S("53.1", "54.0"), ""),
    (S("54.1", "55.0"), ""),
    (S("55.1"), "End of the description of the cow."),
]
# TUT units: (tut refs, seti refs, alignment, notes)
CH2_TUT_CAPTIONS = ([f"W-{i:02d}" for i in range(9, 19)], [], "positional",
                    "Deity captions with seated-god determinatives in the short columns W-09-W-18 over the cow on the shrine's west end. No Seti parallel was found (referee T); the unit stands by position over the vignette. Columns are given in reading order, left to right.")
CAPTIONS = {
    "V1": (["W-vig-1"], ["V1"], "secure", "The caption nfr nfr nfr matches Seti V1."),
    "V2": (["W-vig-2"], ["V2"], "positional", "The shrine shows ḥḥ … n; Seti V2 keeps only '… n'. Referee T matches W-vig-2 and W-vig-3 to V2/V4 without settling which goes where; they are assigned in physical order."),
    "V4": (["W-vig-3"], ["V4"], "positional", "As V2: the shrine shows ḥḥ … n; Seti V4 keeps only '… n'. Pairing with V4 by physical order, not settled."),
}
CH3 = [
    ("TUT", ["S-01", "S-02"], S("56.0"), "secure", "Re has Thoth summon Geb, and Geb is brought. S-01 = Seti 56 to the first 'ḥm n Gb'; S-02 = 'r ḏd' to the second 'ḥm n Gb'."),
    ("TUT", ["S-03", "S-04", "S-05.0"], S("56.1", "57.0"), "secure", "Re addresses Geb: the serpents in him, the spells men know, Nun. Shrine column joins S-04 'rḫ.n=k' | S-05 'ꜣḫ?' and S-05 is cut after 'Nw', where Seti 57 has 'Nw ḏd=k n=f'."),
    ("TUT", ["S-05.1", "S-06", "S-07"], S("57.1", "58.0"), "secure", "Geb is to tell them to keep watch and to write down every injury of the serpents. S-06 | S-07 join 'r ꞽꜣ | nb.t' = Seti 58."),
    ("TUT", ["S-08"], S("58.1", "59.0"), "secure", "'… all things they know …'."),
    ("TUT", ["S-09"], S("59.1"), "secure", "Re rises for them; Geb is their father in this land."),
    ("TUT", ["S-10", "S-11"], S("59.2", "60.0"), "secure", "Guard against those whose mouths know spells."),
    ("TUT", ["S-12", "S-13"], S("60.1", "61", "62.0"), "secure", "The decree to Geb's son Osiris; their magic in their bodies. The shrine has no sign identifiable as Wsꞽr (S-13). The 'ḏd.ꞽn' that opens Seti 62's next sentence is expected at the unread foot of S-13; Seti's 'ḏd.ꞽn' is kept in the next unit's parallel."),
    ("TUT", ["W-21.0"], S("62.1"), "secure", "Re has Thoth summoned, and Thoth is brought at once. W-right reads right to left: W-21 > W-20 > W-19."),
    ("TUT", ["W-21.1", "W-20"], S("62.2", "63", "64.0"), "secure", "Re speaks to Thoth. The shrine omits 'ḥm n' before 'nṯr pn' (W-20 top preserved)."),
    ("TUT", ["W-19"], S("64.1", "65", "66", "67.0"), "secure", "Thoth aetiologies (ibis, star, nꞽwt). W-19 runs from the final determinative of Seti 64 to the opening of Seti 67 ('nb m ꞽ')."),
    ("TUT", ["S-25", "S-26", "S-27"], S("67.1", "68", "69", "70", "71", "72"), "positional",
     "Start of the S-right block (S-25-S-37), which lies between Seti 67 and 91 by position only; no run of three words is matched. Split of the block by the low-confidence anchors of referee T: S-27 foot '[ibis] pw' ~ Seti 71/72 '[ibis] pw n Ḏḥwtꞽ'. S-25 has nswt nb tꜣ.wy <Nb-ḫprw-Rꜥ> inside a speech opened by ḏd.ꞽn: the king's prenomen substituted in the Cow text, kept as text. The Seti text of the stretch is in parallel."),
    ("TUT", ["S-28", "S-29", "S-30", "S-31", "S-32"], S("73", "74", "75", "76", "77", "78", "79", "80", "81", "82", "83"), "positional",
     "S-right block, positional. Anchor: S-28 'ẖr … wnn=f' ~ Seti 74 'wnn=k ẖr r' (low). The end of this unit at S-32 / Seti 83 is set by proportion between the anchors S-28 (~74) and S-34 (~85-87); it is not verified. Seti 79-80 in parallel are read from Naville 1876."),
    ("TUT", ["S-scene-1", "S-scene-4"], [], "positional", "Caption of the male figure of the two-figure scene (Seti pl. XVIII, over cols. 75-83), given twice on the shrine (above and below the line). The male figure is not captioned nḥḥ here. No Seti caption was read for comparison."),
    ("TUT", ["S-scene-2", "S-scene-5"], [], "positional", "Caption of the female figure (ḏt), given twice on the shrine. No Seti caption was read for comparison."),
    ("TUT", ["S-scene-3"], [], "positional", "Line under the two figures; no Seti parallel read."),
]
CH4 = [
    ("TUT", ["S-33", "S-34"], S("84", "85", "86", "87"), "positional", "S-right block, positional. Anchor: S-34 two jars on stands + long-billed bird (bꜣ?) ~ the ba litany, Seti 85-87 (low). The rubric end and ba litany of Seti 84-87 are in parallel."),
    ("TUT", ["S-35", "S-36", "S-37.0"], S("88", "89", "90"), "positional", "End of the S-right block, positional (Heka, the invocation). S-37 closes with nswt? <Nb-ḫprw-Rꜥ>, recorded as royal framing, just before the Thoth invocation of Seti 91: the king stands where Seti 88-90 address the lord of eternity."),
    ("TUT", ["S-14", "S-15", "S-16"], S("91.0"), "secure", "S-14 is abraded and illegible; it stands before the Seti 91 opening and may hold the end of Seti 90. S-15 | S-16 join 'dd.w n=f Ḏḥwtꞽ | ꞽꜣw … pt' = Seti 91. The S-top strip is read after the S-right block."),
    ("TUT", ["S-17", "S-18", "S-19", "S-20", "S-21", "S-22"], S("91.1"), "secure", "Shu stretches his arms; 'save me from the two great gods … in the east of the sky'. Correspondence of the strip to Seti 91 is secure; column spans inside it are block-level only."),
    ("TUT", ["S-23", "S-24"], S("92"), "secure", "Cobra + N5 + D21, as in Seti 92; the strip ends at S-24. Column spans block-level."),
    ("SETI", S("93"), "Closing rubric on the entrance wall (left). Whether Seti 93-95 stand on the shrine is not established (not in the photographed panels)."),
    ("SETI", S("94"), "The balance (mḫꜣ.t) twice."),
    ("SETI", S("95"), "Last column; the lower three fifths are lost."),
]

CHAPTERS = {
    1: ("Revolt and destruction", "Seti cols. 1-26 to 'ḏr hrw tpꞽ'"),
    2: ("Withdrawal on the cow", "Seti col. 26 from 'ḏd.ꞽn ḥm n Rꜥ n nṯrt tn' to col. 55, with the vignette captions V1-V19"),
    3: ("The new order: Geb and Thoth", "Seti cols. 56-83"),
    4: ("Rubrics, the ba litany, Heka, invocation and closing", "Seti cols. 84-95"),
}

CONF = {"high": 3, "medium": 2, "low": 1}
INV = {v: k for k, v in CONF.items()}


def sref(ref):
    col, _, idx = ref.partition(".")
    pieces = SPIECE[col]
    if idx == "":
        assert len(pieces) == 1, ("partial column referenced whole", ref)
        return col, None, pieces[0]
    return col, int(idx), pieces[int(idx)]


def tref(ref):
    if ref.count(".") and ref.rsplit(".", 1)[1].isdigit():
        col, idx = ref.rsplit(".", 1)
        return col, int(idx), TPIECE[col][int(idx)], TSIGN[col][int(idx)]
    assert len(TPIECE[ref]) == 1, ref
    return ref, None, TPIECE[ref][0], TSIGN[ref][0]


def colkey(col):
    return int(col) if col.isdigit() else col


def setientry(col, idx, text):
    if idx is None:
        return colkey(col)
    return {"col": colkey(col), "span": text}


def tutentry(col, idx, text):
    return col if idx is None else {"col": col, "span": text}


def wit_label(w):
    w = w.lower()
    if w.startswith("naville"):
        return "SETI-N"
    if w.startswith("lefébure"):
        return "SETI-L"
    if w.startswith("budge"):
        return "Budge 1912 (aid, typeset from Lefébure)"
    return w


def seti_variants(cols):
    out = []
    for col in cols:
        for v in SETI[col].get("variants") or []:
            out.append({"setiCol": colkey(col), "witness": wit_label(v["witness"]),
                        "reading": v.get("reading"), "note": v.get("note")})
    return out


def seti_unc(cols):
    out = []
    for col in cols:
        for u in SETI[col].get("uncertain") or []:
            out.append(f"[Seti {col}] {u}")
    return out


def seti_unit(ch, n, refs, note):
    parts = [sref(r) for r in refs]
    cols = list(dict.fromkeys(p[0] for p in parts))
    wits = {SETI[c]["wit"] for c in cols}
    primary = "SETI-N" if wits == {"SETI-N"} else "SETI-L"
    egy, fills, signs = [], [], []
    for col, idx, text in parts:
        if primary == "SETI-L" and SETI[col]["wit"] == "SETI-N":
            fills.append({"text": text, "witness": "SETI-N",
                          "setiCol": [setientry(col, idx, text)],
                          "reason": "Lefébure col. %s lies in the binding gutter of the Heidelberg scan (not visible / partial); Naville 1876 is the reading witness." % col})
            egy.append("⟦F%d⟧" % len(fills))
        else:
            egy.append(text)
    for col in cols:
        signs.append(f"[{col}] {SETI[col]['signs']}")
    partial = any(p[1] is not None for p in parts)
    u = collections.OrderedDict()
    u["n"] = n
    u["refId"] = f"BHC-WOH-{ch}:{n}"
    u["egy"] = " ".join(egy)
    u["signs"] = " ‖ ".join(signs)
    u["signsScope"] = "whole-columns" if partial else "unit"
    u["witness_primary"] = primary
    u["tutCol"] = None
    u["setiCol"] = [setientry(c, i, t) for c, i, t in parts]
    u["fills"] = fills
    u["variants"] = seti_variants(cols)
    u["parallel"] = []
    u["confidence"] = INV[min(CONF[SETI[c]["confidence"]] for c in cols)]
    u["uncertain"] = seti_unc(cols)
    u["alignment"] = None
    u["notes"] = note
    return u


def tut_unit(ch, n, trefs, srefs, alignment, note):
    tparts = [tref(r) for r in trefs]
    sparts = [sref(r) for r in srefs]
    tcols = list(dict.fromkeys(p[0] for p in tparts))
    scols = list(dict.fromkeys(p[0] for p in sparts))
    u = collections.OrderedDict()
    u["n"] = n
    u["refId"] = f"BHC-WOH-{ch}:{n}"
    u["egy"] = " ".join(p[2] for p in tparts)
    u["signs"] = " ‖ ".join(f"[{p[0]}] {p[3]}" for p in tparts)
    u["signsScope"] = "unit"
    u["witness_primary"] = "TUT"
    tc = [tutentry(c, i, t) for c, i, t, _ in tparts]
    u["tutCol"] = tc[0] if len(tc) == 1 else tc
    u["setiCol"] = [setientry(c, i, t) for c, i, t in sparts]
    u["fills"] = []
    var = []
    for c in tcols:
        for v in TUT[c].get("variants_vs_seti") or []:
            var.append({"tutCol": c, "witness": "SETI-L", "note": v})
    var += seti_variants(scols)
    u["variants"] = var
    u["parallel"] = [{"witness": SETI[c]["wit"], "setiCol": setientry(c, i, t), "text": t,
                      "confidence": SETI[c]["confidence"]} for c, i, t in sparts]
    u["confidence"] = INV[min(CONF[TUT[c]["confidence"]] for c in tcols)]
    unc = []
    for c in tcols:
        unc += [f"[{c}] {x}" for x in TUT[c].get("uncertain") or []]
    u["uncertain"] = unc
    u["alignment"] = alignment
    u["notes"] = note
    return u


FRAMING_NOTE = {
    "W-01": "Carries the prenomen <Nb-ḫprw-Rꜥ> after nb tꜣ.wy?.",
    "W-02": "Framing by position and context only (low).",
    "W-03": "Carries the nomen <ꞽmn twt ꜥnḫ ḥqꜣ ꞽwnw šmꜥ>.",
    "W-04": "Framing by position and context only (low).",
    "W-05": "Reads nswt nb tꜣ.wy and runs on into W-06.",
    "W-06": "Carries the prenomen <Nb-ḫprw-Rꜥ>.",
    "W-07": "Framing by position and context only (low).",
    "W-08": "Framing by position and context only (low).",
    "S-37": "Foot of S-37: nswt? <Nb-ḫprw-Rꜥ>, closing the S-right block just before the Thoth invocation (Seti 91); the rest of S-37 is Cow text (BHC-WOH-4:2).",
}


def framing_entry(col, piece=None):
    rec = TUT[col]
    if piece is None:
        tr, sg = rec["translit"], rec["signs"]
    else:
        tr, sg = TPIECE[col][piece], TSIGN[col][piece]
    return collections.OrderedDict([
        ("tutCol", col if piece is None else {"col": col, "span": tr}),
        ("egy", tr), ("signs", sg), ("confidence", rec["confidence"]),
        ("uncertain", [x for x in rec.get("uncertain") or [] if piece is None or x.startswith("foot")]),
        ("notes", "Royal framing of Tutankhamun on the shrine, not Cow text. " + FRAMING_NOTE[col]),
    ])


units = {1: [], 2: [], 3: [], 4: []}
for i, (refs, note) in enumerate(CH1, 1):
    units[1].append(seti_unit(1, i, refs, note))
n = 0
for refs, note in CH2_SETI:
    n += 1
    units[2].append(seti_unit(2, n, refs, note))
n += 1
units[2].append(tut_unit(2, n, *CH2_TUT_CAPTIONS))
for i in range(1, 20):
    v = f"V{i}"
    if v in CAPTIONS:
        tr, sr, al, note = CAPTIONS[v]
        u = tut_unit(2, v, tr, sr, al, note)
    else:
        u = seti_unit(2, v, [v], "Vignette caption (Seti pl. XVII); not identified on the shrine.")
    units[2].append(u)
for ch, plan in ((3, CH3), (4, CH4)):
    for i, item in enumerate(plan, 1):
        if item[0] == "TUT":
            units[ch].append(tut_unit(ch, i, *item[1:]))
        else:
            units[ch].append(seti_unit(ch, i, item[1], item[2]))

framing = {1: [], 2: [framing_entry(f"W-{i:02d}") for i in range(1, 9)], 3: [],
           4: [framing_entry("S-37", 1)]}

# ---------------------------------------------------------------- stats
def profile(us):
    c = collections.Counter(u["confidence"] for u in us)
    w = collections.Counter(u["witness_primary"] for u in us)
    a = collections.Counter(u["alignment"] for u in us if u["witness_primary"] == "TUT")
    return {"units": len(us), "witness_primary": dict(w), "confidence": dict(c),
            "tutAlignment": dict(a)}

PROFILE = {ch: profile(units[ch]) for ch in units}
ALL = profile([u for ch in units for u in units[ch]])

# ---------------------------------------------------------------- source block
WITNESSES = [
    {
        "siglum": "TUT",
        "role": "oldest witness; copy text wherever it has the passage",
        "object": "Tutankhamun, first (outermost) gilded shrine, KV 62, Carter no. 207, Cairo JE 60664 (now Grand Egyptian Museum); interior south side (S-01-S-37, two-figure scene) and interior west end (W-01-W-21, cow vignette)",
        "date": "late 18th Dynasty, c. 1325 BCE; about 40-50 years older than Seti I",
        "readFrom": "Harry Burton's photographs (Egyptian Museum, Cairo, winter 1932-33), Griffith Institute, Tutankhamun Archive TAA i.3.24.26-30 (west end) and i.3.24.32-37 (south side), full-size scans",
        "fetchedFrom": ["https://tutankhamun.griffith.ox.ac.uk/scientific-notes/sepulchral-shrine-first-outermost-taa-i324",
                        "TAA i.3.24.26, .27, .28, .29, .30 (west end, interior)",
                        "TAA i.3.24.32 (overview), .33, .34, .35, .36, .37 (south side, interior details)"],
        "licence": "The ancient text is in the public domain. Burton died in 1940, so the photographs' own copyright has expired (as the Institute states); the Griffith Institute holds reproduction rights in its digital scans, which are © Griffith Institute, University of Oxford, and not open source. The project uses the scans only as reading witnesses: no image, crop or mosaic is reproduced or distributed, and only the project's own transliteration is published. A courtesy notice describing this use was sent to the Griffith Institute.",
        "column_ids": "Project ids, physical order per panel: S-01-S-13 (S-left), S-14-S-24 (S-top strip), S-25-S-37 (S-right), S-scene-1-5; W-01-W-03 (W-left), W-04-W-18 (W-top), W-19-W-21 (W-right), W-vig-1-3. Reading order of the Cow text: S-01…S-13 > W-21 > W-20 > W-19 > S-25…S-37 > S-14…S-24 (S text retrograde: signs face right, columns read left to right).",
        "recension": "An abridged, different recension, not a damaged copy of the Seti I text: it carries Seti 56-67 (Geb and Thoth) securely, Seti c. 67/68-90 by position only, Seti 91-92 securely, the two-figure scene and the cow vignette with a few captions. It has no part of Seti 1-55 except the vignette.",
    },
    {
        "siglum": "SETI-L",
        "role": "filling witness (copy text where the shrine lacks the passage)",
        "object": "Seti I, KV 17, the cow chamber (Lefébure's columns 1-95 and vignette captions)",
        "edition": "E. Lefébure, Les hypogées royaux de Thèbes, 1re division: Le tombeau de Séti Ier (Paris: Leroux, 1886; Mémoires … Mission archéologique française au Caire II), 4e partie, pls. XV-XVIII, drawn by Ch. Chédiac",
        "fetchedFrom": ["https://doi.org/10.11588/diglit.6319",
                        "https://digi.ub.uni-heidelberg.de/diglit/iiif/lefebure1886bd1/manifest.json, canvases Planche_15d-18d (full IIIF resolution)"],
        "licence": "Public domain: Lefébure died 1908; published 1886 (PD in the US); line drawings of an ancient inscription; Heidelberg marks the scan Public Domain Mark 1.0. The project publishes its own transliteration, not the plates.",
        "limits": "Cols. 6, 36, 79 and 80 are lost in the binding gutter of the only available scan, and cols. 5, 35 and 37 are partial; Naville 1876 is the reading witness there.",
    },
    {
        "siglum": "SETI-N",
        "role": "second, independent copy of Seti I; reading witness for cols. 5, 6, 35, 36, 37, 79, 80 and captions V8, V13; collation elsewhere",
        "edition": "É. Naville, 'La destruction des hommes par les dieux, d'après une inscription mythologique du tombeau de Séti I, à Thèbes', Transactions of the Society of Biblical Archaeology 4 (1876), pp. 1-19, pls. A-E (from his 1869 squeezes; cols. 58-62 from Mills's squeezes)",
        "fetchedFrom": ["https://archive.org/details/transactions04soci (Getty Research Institute scan with the foldout plates; leaves n29, n31, n33, n35, n9)"],
        "licence": "Public domain: Naville died 1926; published 1876 (PD in the US); archive.org marks the scan NOT_IN_COPYRIGHT.",
    },
    {
        "siglum": "Budge",
        "role": "sign-identification aid only; never a reading witness",
        "edition": "E. A. W. Budge, Legends of the Gods (London 1912), pp. 14-41 (typeset hieroglyphs of Lefébure's text) and The Gods of the Egyptians I (London 1904), pp. 388-400 (interlinear transliteration, destruction episode)",
        "fetchedFrom": ["https://archive.org/details/egyptianliteratu0001eawa", "https://archive.org/details/godsofegyptianso00budg"],
        "licence": "Public domain (Budge died 1934; published 1904/1912).",
        "use": "Used to identify signs and word division on the Lefébure plates. Every sign was confirmed on the plate; where Budge differs, the plate decides and the difference is recorded in the referee files (aid_disagreements).",
    },
]

CONVENTIONS = [
    "egy: Leiden Unified Transliteration (ꜣ ꞽ j ꜥ w b p f m n r h ḥ ḫ ẖ s š q k g t ṯ d ḏ; ꞽ for yod), exactly as the referee settled each column; words separated by spaces, = before suffix pronouns, . before endings. The scribe's spelling is kept; nothing is normalised or restored.",
    "[...] lost stretch; [x] one lost sign; ⸢ ⸣ damaged but readable; ‹?› signs visible but not read as a word; ? or (?) after a word = doubtful reading; … stretch the referee did not read as words; [A40], [ibis] etc. = a sign written as a determinative or logogram without a secured reading; <…> cartouche.",
    "⟦F1⟧, ⟦F2⟧ … in egy mark the place of fills[0], fills[1] …: the primary witness shows nothing there (a column in the binding gutter of the Lefébure scan), and the labelled fill supplies the other copy's reading. Shrine lacunae are not filled word by word: they stay gaps, and the Seti text of the same span is given in parallel.",
    "signs: Gardiner codes in reading order, quadrats in parentheses, each column prefixed [col]; ‖ separates columns. On the shrine's S panel the signs face right and the right-hand sign of a row is read first. signsScope 'whole-columns': the unit uses only part of a column, and since the referees did not align signs to words, the column's full sign string is given (it then also appears in the neighbouring unit). signsScope 'unit': the signs are exactly the unit's.",
    "setiCol: Lefébure (= Naville) column numbers; an integer for a whole column, {col, span} for the part of a column a unit uses, where the span is that part's settled transliteration. Captions are V1-V19. tutCol: the project's shrine column ids (e.g. 'S-12'), a string for one column, a list for several; {col, span} for part of a column.",
    "witness_primary: TUT = the shrine; SETI-L = Lefébure 1886; SETI-N = Naville 1876 (the unit's columns are all read from Naville because Lefébure's are in the scan gutter).",
    "parallel (TUT units only): the Seti text of the same stretch, column by column, so a reader can compare the recensions. variants: TUT units list the referee's recorded shrine-vs-Seti differences; Seti units list Naville-vs-Lefébure (or aid) differences.",
    "alignment (TUT units only): 'secure' = the referee matched the shrine columns to Seti at column level by text joins; 'positional' = the shrine passage is placed by its position between secure anchors, or has no Seti counterpart. The shrine is primary in both cases.",
    "confidence: the lowest referee confidence among the columns the unit reads from (primary and fills; parallel columns do not count). uncertain: the referee's sign-level doubts for every column the unit reads from, prefixed with the column; a split column's doubts appear in each unit that uses it.",
    "framing: royal framing columns on the shrine (Tutankhamun's titulary), recorded in the chapter where they stand; they are not units and not Cow text.",
]

METHOD = ("Each witness was read column by column from the images, blind: Seti I twice (reader L from Lefébure 1886 with Budge 1912/1904 as sign aids; reader N from Naville 1876 without Lefébure-derived aids), the shrine twice (readers A and B, B in reverse order, from the Burton scans). A referee settled every disagreement on the image (S1 for cols. 1-21, S1b for 22-50, S2b for 51-95 and the captions, T for the shrine, with the direction of writing and the alignment to Seti). The TLA, Piankoff, Hornung, Maystre, Lichtheim and any e-text of the Cow were not used. "
          "Units are the project's sense units (sentence or clause, in reading order) built on the referees' unit tables; where the shrine has the passage the unit is TUT-primary with the Seti span in parallel, otherwise it is Seti-primary. Unit decisions are explained in work/build-note.md.")


def source_block(ch):
    p = PROFILE[ch]
    vs = (f"Two blind readings per witness + referee (2026-12-05). Chapter {ch}: {p['units']} units; "
          f"primary witness {json.dumps(p['witness_primary'])}; unit confidence {json.dumps(p['confidence'])}"
          + (f"; shrine alignment {json.dumps(p['tutAlignment'])}" if p['tutAlignment'] else "") + ". "
          f"Whole book: {ALL['units']} units, confidence {json.dumps(ALL['confidence'])}. "
          "Honest profile: Seti cols. 1-29 are mostly high/medium; cols. 30-50 and 67-95 are mostly low, with many words left unread (‹?›, …) and the Seti text of 74-95 only fragmentarily read. The shrine is badly cracked and stained: of its 66 recorded columns (57 Cow text, 1 illegible, 8 framing) the referee rated 4 high, 25 medium and 37 low, and its S-right block (S-25-S-37) is aligned to Seti c. 67/68-90 by position only, split here by low-confidence anchors. "
          "Not yet done: sign-to-word alignment of the sign strings; a word-by-word check of S-25-S-37 against a fresh reading of Seti 67-90; Ramesses III (Naville 1885) for Seti lacunae; independent review. Status: refereed draft, not signed off.")
    return collections.OrderedDict([
        ("type", "egyptian-transliteration-from-pd-facsimile"),
        ("composition", "Book of the Heavenly Cow (the Destruction of Mankind)"),
        ("script", "Leiden Unified Transliteration of the hieroglyphic text, read from the Burton photographs of the Tutankhamun shrine and from the Lefébure 1886 / Naville 1876 facsimiles of Seti I"),
        ("copyTextRule", "Founder rule 2026-12-01 (oldest witness first, .claude/rules/library-sources.md): per unit, the Tutankhamun shrine (TUT) wherever it has the passage, including passages it carries only by position; Seti I (Lefébure 1886, with Naville 1876 for the columns lost in the Lefébure scan gutter) fills the passages the shrine lacks. Every fill is labelled with its witness; gaps stay gaps; no restorations."),
        ("witnesses", WITNESSES),
        ("transcriptionConventions", CONVENTIONS),
        ("method", METHOD),
        ("unitScheme", "Project sense units in reading order, refId BHC-WOH-{chapter}:{n}, n continuous within each chapter; vignette captions BHC-WOH-2:V1-V19. Each unit carries tutCol and setiCol concordances. Hornung's verse numbers are not used."),
        ("chapter", collections.OrderedDict([("n", ch), ("title", CHAPTERS[ch][0]), ("bounds", CHAPTERS[ch][1])])),
        ("license", "The ancient text is in the public domain; Lefébure 1886, Naville 1876 and Budge 1904/1912 are public domain; the Burton scans are used as reading witnesses only and not reproduced. The transliteration and apparatus are the project's own (CC0-1.0)."),
        ("verificationStatus", vs),
        ("confidenceProfile", collections.OrderedDict([("chapter", p), ("book", ALL)])),
        ("openChecks", [
            "Read S-25-S-37 sign by sign against a fresh, fuller reading of Seti 67-90; the block's split into units follows low-confidence anchors.",
            "Read the foot of S-13 for the 'ḏd.ꞽn' that opens Seti 62's Thoth sentence.",
            "Whether Seti 93-95 stand anywhere on the shrine (east/entrance side not photographed here).",
            "Pairing of the shrine's ḥḥ captions (W-vig-2/3) with Seti V2/V4.",
            "Unidentified tall hooked staff with knob and cross-bar in S-27, S-28, S-30, S-33.",
            "A better exposure of W-right (TAA i.3.24.30 underexposed).",
            "Another scan of Lefébure 1886 for the gutter columns 5, 6, 35-37, 79-80.",
            "Naville 1885 (Ramesses III, TSBA 8) as lacuna witness; its lines 1-66 need a concordance to Seti columns.",
            "Sign-to-word alignment of the sign strings for split columns.",
        ]),
        ("fetchedAt", "2026-12-05"),
    ])


COVERAGE = {
    1: "Not on the Tutankhamun shrine: every unit is Seti I.",
    2: "The shrine has only the cow vignette with caption V1 and probably the ḥḥ captions (V2/V4), plus its own deity captions W-09-W-18; the withdrawal narrative and the cow description (Seti 26-55) are Seti I only.",
    3: "Shrine-primary: Seti 56-67 securely (S-01-S-13, W-21, W-20, W-19); Seti 67/68-83 by position (S-25-S-32); the two-figure scene captions.",
    4: "Shrine-primary: Seti 84-90 by position (S-33-S-37), Seti 91-92 securely (S-14-S-24). Seti 93-95 are Seti I only.",
}

os.makedirs(OUT, exist_ok=True)
for ch in (1, 2, 3, 4):
    doc = collections.OrderedDict([
        ("schemaVersion", 1), ("bookSlug", BOOK), ("chapter", ch),
        ("composition", f"Book of the Heavenly Cow, chapter {ch}: {CHAPTERS[ch][0]}"),
        ("source", source_block(ch)),
        ("coverage", COVERAGE[ch]),
        ("framing", framing[ch]),
        ("units", units[ch]),
    ])
    with open(f"{OUT}/source-egy-{ch}.json", "w") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
print(json.dumps({ch: PROFILE[ch] for ch in PROFILE}, ensure_ascii=False))
print(json.dumps(ALL, ensure_ascii=False))
