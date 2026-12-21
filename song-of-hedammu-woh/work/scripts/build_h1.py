"""Build source-hit-1..4.json for song-of-hedammu-woh (CTH 348.I) from parse_any.py output.

Usage: python3 -I build_h1.py <parsed dir> <kolon.json> <out dir>

Founder rulings 2026-12-21: story pieces only, in story order, each keeping the
edition's number; 1 G and 8 A (absent from TLHdig Beta 0.4) are marked gaps until
the TLHdig team answers. Copy text per passage = the fullest copy; other copies
are in duplicates[], paired by the edition's clause numbers (kolon.json: numbers
and line labels only, read from the edition's exemplar pages).
"""
import json
import re
import sys

d, kfile, outdir = sys.argv[1:4]
KOL = json.load(open(kfile, encoding="utf-8"))
# piece + copy: (file, [(column label in TLHdig, roman)], publication)
F = {"1A": ("KBo 26.72", ["Vs-I", "Vs-II"], "KBo 26.72"), "1B": ("KBo 56.6", ["Vs-I", "Vs-II"], "KBo 56.6 + KUB 8.65"),
     "1C": ("KUB 36.16", ["x"], "KUB 36.16 + KUB 33.100"), "1D": ("KUB 33.103", ["Vs-II", "Rs-III"], "KUB 33.103"),
     "1E": ("KUB 33.116", ["Vs-II", "Rs-III"], "KUB 33.116"), "1F": ("KUB 33.122", ["Vs-II", "Rs-III"], "KUB 33.122"),
     "1H": ("KBo 26.73", ["x"], "KBo 26.73"), "2A": ("KUB 8.67", ["x"], "KUB 8.67"), "3A": ("KUB 8.64", ["x"], "KUB 8.64"),
     "4A": ("KBo 19.109a", ["Rs-III", "Rs-IV"], "KBo 19.109a + KBo 19.109 + KUB 33.84 + CHDS 4.228"), "4B": ("KBo 19.111", ["x"], "KBo 19.111"),
     "5A": ("KBo 19.112", ["x"], "KBo 19.112"), "5B": ("KBo 19.112A", ["x"], "KBo 19.112A"), "5C": ("KBo 26.142", ["Rs-III", "Rs-IV"], "KBo 26.142"),
     "6A": ("KUB 43.65", ["x"], "KUB 43.65"), "6B": ("KBo 26.70", ["Vs-I", "Rs-IV"], "KBo 26.70 + KUB 33.109 + KUB 33.94"),
     "7A": ("KUB 33.110", ["x"], "KUB 33.110"), "8B": ("KUB 36.56", ["Vs-II", "Rs-III"], "KUB 36.56"),
     "9A": ("KUB 33.88", ["x"], "KUB 33.88"), "9B": ("IBoT 2.135", ["x"], "IBoT 2.135"), "9C": ("KBo 22.51", ["x"], "KBo 22.51"),
     "11A": ("KBo 26.74", ["Vs-II", "Rs-III"], "KBo 26.74"), "12A": ("KUB 36.57", ["Vs-II", "Rs-III"], "KUB 36.57"), "16A": ("KBo 26.75", ["x"], "KBo 26.75"),
     "20A": ("KBo 26.79", ["x"], "KBo 26.79"), "20B": ("KBo 26.109", ["x"], "KBo 26.109"),
     "20C": ("ABoT 2.17", ["x"], "ABoT 2.17"), "20D": ("KBo 53.74", ["x"], "KBo 53.74"),
     "25A": ("KBo 26.81", ["x"], "KBo 26.81"), "26A": ("KBo 26.94", ["Vs-II", "Rs-III"], "KBo 26.94"), "27A": ("KBo 26.83", ["x"], "KBo 26.83")}
# copies TLHdig files outside the edition: paired by wording with piece 20 A (line of the copy -> line of A)
MANUAL = {"20C": {"6′": "5′", "7′": "7′", "8′": "8′", "9′": "10′"}, "20D": {"2′": "15′", "3′": "16′", "4′": "17′"}}
SIGN = re.compile(r"[A-Za-zÀ-žḪḫ₀-₉0-9]")
flat = lambda s: re.sub(r"[^0-9a-zIV'′]", "", s.replace("″", "''").replace("′", "'").replace("‴", "'''")).replace("sI", "I")


def tidy(s, tlh=False):
    if tlh:  # "(space) (space) G]E₆-i": the line's start is lost
        s = re.sub(r"\(space\)", " ", s)
        s = re.sub(r"\s+", " ", s).strip()
        if "]" in s and (s.find("[") < 0 or s.find("[") > s.find("]")):
            s = "[" + s
        s = re.sub(r"\s+(⸣|-(?=\w))", r"\1", s)
    s = re.sub(r"(?:\[\.\.\.\]\s*)+(?=\[\.\.\.)", "", s)  # neighbouring losses of two clauses are one stretch of lost text
    s = re.sub(r"(\.\.\.\])(?:\s*\[\.\.\.\])+", r"\1", s)
    return s.strip()


def load(k):
    f, cols, pub = F[k]
    out, kol = [], KOL.get(k)
    for c in cols:
        for x in json.load(open(f"{d}/{f}__{c}.json", encoding="utf-8")):
            x["k"], x["col"], x["pub"] = k, "" if c == "x" else c.split("-")[1], pub
            out.append(x)
    if kol and len(kol) == len(out):
        for x, (lab, cl) in zip(out, kol):
            n1, n2 = re.sub(r"\D", "", lab), re.sub(r"\D", "", x["line"])
            assert n1 == n2, (k, lab, x["lnr"])
            x["cl"] = cl
    elif kol:  # the page prints fewer rows (e.g. a line without signs): match by number and column
        pool = list(kol)
        for x in out:
            x["cl"] = []
            for i, (lab, cl) in enumerate(pool):
                if re.sub(r"\D", "", lab) == re.sub(r"\D", "", x["line"]) and (not x["col"] or re.search(rf"\b{x['col']}\b", lab)):
                    x["cl"] = cl
                    pool.pop(i)
                    break
        print("matched by label:", k, len(kol), len(out), [x["line"] for x in out if not x["cl"]])
    else:
        for x in out:
            x["cl"] = []
    for x in out:
        x["t"] = tidy(x["translit"], k in MANUAL)
        if k == "6B" and x["line"] == "14":  # the XML sets the ending -aš before I-N[A]; the edition's page has the order
            x["t"] = "na-aš-za-kán I-N[A ...]-aš {GIŠ}ŠÚ.A-ki SIG₅-an-ti e-⸢ša-at⸣"
            x["restorations"] = []
            x["fixed"] = "TLHdig's file has the words of this line out of order (the ending -aš before I-N[A); the order here is that of the edition's page."
    return out


ALL = {k: load(k) for k in F}
piece = lambda k: k[:-1]


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    return f"HEDA-WOH-{ch}.{x['k']}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    return f"{piece(x['k'])} {x['k'][-1]} {(x['col'].lower() + ' ') if x['col'] else ''}{x['line']} ({x['pub']})"


CHOF = {"26": 1, "27": 1, "6": 1, "2": 2, "1": None, "5": 2, "7": 3, "3": 3, "20": 3, "9": 4, "8": 4, "11": 4, "12": 4, "16": 4, "4": 4, "25": 4}


def pick(k, col=None, a=0, b=999):
    L = [x for x in ALL[k] if (col is None or x["col"] == col)]
    return L[a:b]


TOP, REST, GAP = "The lines before are lost; how many is unknown.", None, "Lost text of unknown length between the pieces."
# (segment id, piece label, lacuna text or None, English lacuna, lines)
G1 = "[The text between these pieces is lost.]"
COL = "[An unknown number of lines is lost.]"
CH = {
 1: [("the-sea-moves", "26", "The beginning of the song is lost.", "[The beginning of the song is lost.]", pick("26A", "II", 0, 6)),
     ("heaven-and-earth", "26", None, None, pick("26A", "II", 6, 14)),
     ("someone-seeks", "26", None, None, pick("26A", "II", 14)),
     ("kumarbis-orders", "26", COL, COL, pick("26A", "III", 0, 12)),
     ("mukishanu-goes", "26", None, None, pick("26A", "III", 12)),
     ("the-house-made-ready", "27", G1, G1, pick("27A", None, 0, 15)),
     ("mukishanu-reports", "27", None, None, pick("27A", None, 15, 19)),
     ("kumarbi-speaks-again", "27", None, None, pick("27A", None, 19)),
     ("they-ate-him", "6", G1, G1, pick("6A", None, 0, 5)),
     ("the-sea-promises", "6", None, None, pick("6B", "I", 0, 17)),
     ("kumarbi-and-his-vizier", "6", None, None, pick("6B", "I", 17)),
     ("traces-column-iv", "6", COL, COL, pick("6B", "IV", 0, 8)),
     ("colophon", "6", "Lücke von etwa 3 Zeilen (TLHdig)", "[About three lines are lost.]", pick("6B", "IV", 8))],
 2: [("hedammu-is-fed", "2", "Lost text of unknown length.", G1, pick("2A")),
     ("three-miles", "1", G1, G1, pick("1A", "I", 0, 6)),
     ("down-into-the-dark-earth", "1", None, None, pick("1A", "I", 6, 9) + pick("1B", "I", 2, 8)),
     ("up-to-ellil", "1", None, None, pick("1B", "I", 8, 14)),
     ("ishtar-sees-hedammu", "1", None, None, pick("1B", "I", 14)),
     ("traces-the-storm-god", "5", G1, G1, pick("5C", "III", 0, 5)),
     ("the-chair-and-the-table", "5", COL, COL, pick("5A", None, 0, 15)),
     ("tears-like-canals", "5", None, None, pick("5A", None, 15))],
 3: [("the-potters-wheel", "1", "Lost text of unknown length.", G1, pick("1C", None, 0, 7)),
     ("ea-before-the-gods", "1", None, None, pick("1D", "II", 0, 8)),
     ("ea-to-kumarbi", "1", None, None, pick("1D", "II", 8)),
     ("the-hidden-road", "1", COL, COL, pick("1F", "II", 0, 5)),
     ("mukishanu-goes-to-the-sea", "1", None, None, pick("1F", "II", 5)),
     ("mukishanu-and-the-sea", "1", None, None, pick("1F", "III")),
     ("kumarbi-and-the-sea-feast", "1", "The feast for the Sea stood here. Only copy 1 G (KBo 26.71 + KUB 12.65) preserves it in full, and it is not in the open source.", "[About seven lines, the Sea’s way to Kumarbi and the feast, are not given here: the tablet that has them is not in the open collection used here.]", pick("1A", "II", 0, 2)),
     ("the-bolted-door", "1", None, None, pick("1A", "II", 2, 7)),
     ("mukishanu-bolts-the-door", "1", None, None, pick("1A", "II", 7)),
     ("knees-tremble", "1", COL, COL, pick("1D", "III")),
     ("line-beginnings", "1", COL, COL, pick("1B", "II")),
     ("kumarbi-to-himself-end", "7", G1, G1, pick("7A", None, 0, 2)),
     ("kumarbi-to-himself", "7", None, None, pick("7A", None, 2, 9)),
     ("kumarbi-to-himself-again", "7", None, None, pick("7A", None, 9)),
     ("the-millstone", "3", G1, G1, pick("3A", None, 0, 1)),
     ("hedammu-in-the-lands", "3", None, None, pick("3A", None, 1, 3)),
     ("hunger", "3", None, None, pick("3A", None, 3)),
     ("the-storm-god-meets-kumarbi", "20", G1, G1, pick("20A", None, 0, 14)),
     ("the-serpent-named", "20", None, None, pick("20A", None, 14))],
 4: [("ishtars-plan", "9", "Lost text of unknown length.", G1, pick("9A", None, 0, 6)),
     ("ishtar-bathes", "9", None, None, pick("9A", None, 6, 11)),
     ("music-on-the-shore", "9", None, None, pick("9A", None, 11, 16)),
     ("ninatta-and-kulitta", "9", None, None, pick("9A", None, 16)),
     ("we-go", "8", G1, G1, pick("8B", "II")),
     ("hedammu-sees-ishtar", "8", "Lost text of unknown length; five broken lines of it stand only on copy 8 A (KUB 8.66 (+) KUB 33.86), which is not in the open source.", "[An unknown number of lines is lost; five broken lines are not given here: the tablet that has them is not in the open collection used here.]", pick("8B", "III", 0, 6)),
     ("who-are-you", "8", None, None, pick("8B", "III", 6)),
     ("i-will-eat-you", "11", "The rest of the meeting of Ishtar and Hedammu stood here. Only copy 8 A (KUB 8.66 (+) KUB 33.86) preserves it, and it is not in the open source.", "[The rest of the meeting of Ishtar and Hedammu, about 22 lines, is not given here: the tablet that has it is not in the open collection used here.]", pick("11A", "II", 1)),
     ("nineveh-named", "11", COL, COL, pick("11A", "III")),
     ("line-ends", "12", G1, G1, pick("12A", "II")),
     ("the-fate-goddesses", "12", COL, COL, pick("12A", "III", 0, 12)),
     ("someone-speaks", "12", None, None, pick("12A", "III", 12)),
     ("it-springs", "16", G1, G1, pick("16A", None, 0, 4)),
     ("the-border-guard", "16", None, None, pick("16A", None, 4)),
     ("traces-before-the-water", "4", G1, G1, pick("4A", "IV", 0, 2)),
     ("the-drugged-water", "4", None, None, pick("4A", "IV", 2, 10)),
     ("ishtar-calls-him-up", "4", None, None, pick("4A", "IV", 10, 19)),
     ("hedammu-leaves-the-sea", "4", None, None, pick("4A", "IV", 19, 25)),
     ("hedammu-and-love", "4", None, None, pick("4A", "IV", 25)),
     ("the-storm-god-and-ea", "25", "Lost text of unknown length. The place of this piece in the song is unknown.", "[The place of the next piece in the song is unknown.]", pick("25A", None, 0, 9)),
     ("the-asphalt", "25", None, None, pick("25A", None, 9, 17)),
     ("stone", "25", None, None, pick("25A", None, 17))]}

chapter_of = {}
for ch, segs in CH.items():
    for s in segs:
        for x in s[4]:
            assert id(x) not in chapter_of, (s[0], x["lnr"])
            chapter_of[id(x)] = ch


def dups(ch, x):
    out = []
    for k, L in ALL.items():
        if piece(k) != piece(x["k"]) or k == x["k"]:
            continue
        for y in L:
            if not SIGN.search(y["t"]):
                continue
            if k in MANUAL:
                if x["k"] != "20A" or MANUAL[k].get(y["line"]) != x["line"]:
                    continue
                pair, sh = "by wording (TLHdig files this tablet outside the edition)", []
            else:
                sh = sorted(set(x["cl"]) & set(y["cl"]))
                if not sh:
                    continue
                pair = "the edition's clause numbers"
            out.append({"witness": wit(y), "refId": refid(chapter_of.get(id(y), ch), y), "translit": y["t"], "pairing": pair, "sharedClauses": sh})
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
    if x.get("fixed"):
        f.append(x["fixed"])
    for g in x.get("gaps_after") or []:
        f.append(f"TLHdig gap note {'at the head of this line' if g.get('at_head') else 'on or after this line'}: '{g.get('c')}'.")
    if x["k"] in ("6B",) and x["line"] in ("8′", "10′"):
        f.append(f"TLHdig numbers this line {x['line']}, beside a separate line {x['line'][:-1]}; kept as given.")
    return f


LICENSE = "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 348.I. Changes made: markup converted; segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain."
total = 0
for ch, segdefs in CH.items():
    segs = []
    for sid, pc, lac, en, L in segdefs:
        L = [x for x in L if x["words"]]
        assert L, sid
        rows = []
        for i, x in enumerate(L):
            r = {"n": x["line"], "refId": refid(ch, x), "translit": x["t"], "cuneiform": x["cu"].replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),
                 "witness_primary": wit(x), "tlhdigLabel": x["lnr"], "attestation_line": "primary", "editionPiece": f"CTH 348.I.{pc}",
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
        nm = lambda x: f"{x['k'][-1]} {(x['col'].lower() + ' ') if x['col'] else ''}{x['line']}"
        segs.append({"id": sid, "label": f"No. {pc}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"No. {pc}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(k[-1] for k in ks), "preceding_lacuna": {"type": "damage" if "open source" not in (lac or "") else "not-in-open-source", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None, "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({r["witness_primary"].split(" (")[0].split(" ")[0] + r["witness_primary"].split(" ")[1] for r in rows}, key=lambda z: (int(z[:-1]), z[-1]))
    src = {"type": "hittite-oldest-witness-edition-dependent",
           "composition": f"Song of Hedammu (CTH 348.I), chapter {ch} of 4: pieces " + ", ".join(dict.fromkeys(s["editionPiece"] for s in segs)),
           "order": "The order of the pieces is not preserved and is a reconstruction from their contents (founder ruling 2026-12-21). The numbers are the edition's (CTH 348.I.1–.29) and are not a story order. Piece 25 has no known place and stands last. Piece 5 follows the first part of piece 1 by its contents only: its copy C ends a tablet there, so the tablets divided the song differently.",
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the Konkordanz dates every copy to New Hittite script ('jh.'), 5 C and 8 B to Late New Hittite ('sjh.'); there is no older witness. For each passage the fullest copy in the open source is the copy text; the others are in duplicates[].",
           "missing": "Two tablets of the edition are not in TLHdig Beta 0.4 nor in the online TLHdig (checked 2026-12-21): 1 G (KBo 26.71 + KUB 12.65, joined since to KBo 26.112 and KBo 71.24) and 8 A (KUB 8.66 (+) KUB 33.86). Their places are marked and nothing is supplied. The other pieces (10, 13, 14, 15, 17, 18, 19, 21, 22, 23, 24, 28, 29) hold little more than single words and are not translated; the Hurrian pieces (CTH 348.II) are a separate text.",
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_h1.py). Photo check PENDING.",
           "witnesses": {k: F[k][2] for k in F if piece(k) in {s["editionPiece"] for s in segs}},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 348.I (exemplar pages, read 2026-12-21): piece, line and clause numbers only; text and translation not copied."],
           "numbering": "refId HEDA-WOH-{chapter}.{piece}{copy}[.{column}]:{n}: the edition's piece number and copy letter, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″, ppp = ″′). editionClauses = the edition's clause numbers inside the piece; copies are paired by them.",
           "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; : a gloss wedge; determinatives in {}; logograms in capitals.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{F[k][0]}.xml" for k in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "song-of-hedammu-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
shown = {refid(0, x)[11:] for L in ALL.values() for x in L if id(x) in used}
paired = {dd["witness"] for ch in CH for s in CH[ch] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
