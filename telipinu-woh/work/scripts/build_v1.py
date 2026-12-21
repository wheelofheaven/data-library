"""Build source-hit-3..6.json for telipinu-woh (CTH 324.2-.4, .7, .8) from parse_any.py output.

Usage: python3 -I build_v1.py <parsed dir> <kolon.json> <out dir>

Founder rulings 2026-12-21: versions 2-4 plus the fragment groups .7 and .8, as chapters 3-6
of the published book; .5, .6 and .9 (single words) are not translated. Per version the oldest
copy where it is preserved, another copy of the SAME version where it is lost; the other copies
are in duplicates[], paired by the edition's clause numbers (kolon.json: numbers and line labels
only, read from the edition's exemplar pages). No version is filled from another.
"""
import json
import re
import sys

d, kfile, outdir = sys.argv[1:4]
KOL = json.load(open(kfile, encoding="utf-8"))
# piece + copy: (file, [(column label in TLHdig, roman)], publication)
F = {"2A": ("KUB 33.4", ["x"], "KUB 33.4"), "2B": ("IBoT 3.141", ["Vs-I", "Rs-IV"], "IBoT 3.141"),
     "2C": ("KUB 33.6+", ["Vs-II", "Vs-", "Rs-III", "Rs-III-2"], "KUB 33.6 (+) KUB 33.7"), "2D": ("KUB 33.5", ["Vs-II", "Rs-III"], "KUB 33.5"),
     "3A": ("KUB 33.9", ["Vs-II", "Rs-III"], "KUB 33.9"), "3B": ("KUB 33.10", ["Vs-II"], "KUB 33.10"), "3C": ("KUB 33.12", ["Rs-IV"], "KUB 33.12"),
     "3E": ("KBo 34.28+", ["x", "Rs-III", "Vs-II"], "KBo 34.26 + KBo 34.28"), "4A": ("KUB 33.11", ["Vs-II", "Rs-III"], "KUB 33.11"),
     "7A": ("KUB 33.8", ["Vs-II", "Rs-III"], "KUB 33.8"), "8A": ("KBo 32.7", ["Vs-"], "KBo 32.7"), "8B": ("KUB 54.85", ["Vs-", "Rs-"], "KUB 54.85")}
# copies TLHdig files outside the edition: paired by wording with piece 20 A (line of the copy -> line of A)
MANUAL = {}
FIX = {("4A", "II", "13′"): ("[...] [wišuri]ianza=ma [...] [ú-i-šu-ri]-ia-an-za-ma", "[... ú-i-šu-ri]-ia-an-za-ma", "TLHdig Beta 0.4 enters this word twice, once as a bound transcription ([wišuri]ianza=ma); its own cuneiform line has it once. Printed once."),
       ("4A", "II", "25′"): ("[... aš-šu-li] ⸢na-a-iš-hu-ut⸣", "[... aš-šu-li] ⸢na-a-iš-ḫu-ut⸣", "TLHdig has a plain h (hu) by a typing slip; ḫu as in A ii 21′.")}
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
    out, pool = [], [[re.sub(r"\s+", " ", a), b, False] for a, b in KOL[k]]
    for c in cols:
        for x in json.load(open(f"{d}/{f}__{c}.json", encoding="utf-8")):
            lab = re.sub(r"^\{€[\d+]+\}\s*", "", x["lnr"].replace("\xa0", " ").strip())
            if k == "3E" and "/" in lab:  # the edition's page counts the joined column through (Rs. III 8'-12')
                lab = "Rs. III " + lab.split("/")[1].strip()
            elif k == "3E" and c == "x":
                lab = "Rs. III " + lab
            elif "/" in lab:
                a, b = lab.split("/")
                lab = a if re.search(r"II", a) else b
            m = re.match(r"(?:(Vs|Rs)\.\??)?\s*(I{1,3}V?|IV)?\s*(\d+[′″‴]*)?$", lab.strip())
            assert m, (k, x["lnr"], lab)
            if not m[3]:
                continue
            x["k"], x["pub"], x["line"] = k, pub, m[3]
            x["col"] = m[2] or {"Vs": "Vs", "Rs": "Rs", None: ""}[m[1]]
            x["cl"] = []
            for p in pool:
                if not p[2] and re.sub(r"\D", "", p[0]) == re.sub(r"\D", "", x["line"]) and (not x["col"] or re.search(rf"\b{x['col']}\b", p[0])):
                    x["cl"], p[2] = p[1], True
                    break
            else:
                print("no clause numbers:", k, x["lnr"])
            x["t"] = tidy(x["translit"])
            if (k, x["col"], x["line"]) in FIX:
                a, b, note = FIX[k, x["col"], x["line"]]
                assert x["t"] == a, x["t"]
                x["t"], x["fixed"] = b, note
            out.append(x)
    return out


ALL = {k: load(k) for k in F}
piece = lambda k: k[:-1]


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    return f"TELI-WOH-{ch}.{x['k']}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    return f"{piece(x['k'])} {x['k'][-1]} {(x['col'].lower() + ' ') if x['col'] else ''}{x['line']} ({x['pub']})"


def col(k, c, a=None, b=None):
    """Lines a..b (numbers) of column c of copy k; lines without any sign are left out."""
    n = lambda x: int(re.sub(r"\D", "", x["line"]))
    return [x for x in ALL[k] if x["col"] == c and (a is None or n(x) >= a) and (b is None or n(x) <= b) and x["words"] and SIGN.search(x["t"])]


COL = "[An unknown number of lines is lost.]"
BEG = "[The beginning of the tablet is lost.]"
CH = {
 3: (["2"], [("The beginning of the tablet is lost.", BEG, col("2A", "", 1, 6) + col("2B", "I", 2, 10) + col("2D", "II", 4)),
             (COL, COL, col("2C", "II")),
             (COL, COL, col("2D", "III", 1, 15) + col("2C", "III", 14)),
             (COL, COL, col("2B", "IV"))]),
 4: (["3"], [("The beginning of the tablet is lost.", BEG, col("3A", "II", 1, 6) + col("3B", "II")),
             (COL, COL, col("3A", "III", 1, 5) + col("3E", "III", 3) + col("3A", "III", 12)),
             (COL, COL, col("3C", "IV")),
             ("The place of the next lines, the top of column II of copy E, is unknown; the edition gives them last.", "[The place of the next three lines in the text is unknown.]", col("3E", "II"))]),
 5: (["4"], [("The beginning of the tablet is lost.", BEG, col("4A", "II")), (COL, COL, col("4A", "III"))]),
 6: (["7", "8"], [("Column I is lost.", "[The beginning of the tablet is lost.]", col("7A", "II")), (COL, COL, col("7A", "III")),
                  ("Another text. The beginning of the tablet is lost.", "[Here begins another text, from two other tablets. Its beginning is lost.]", col("8B", "Vs") + col("8A", "", 15, 24) + col("8A", "Vs", 15, 24)),
                  (COL, COL, col("8B", "Rs"))])}


def split(parts):
    """One segment per ruling on the tablet; a new one also where the column breaks off."""
    out = []
    for lac, en, L in parts:
        cur = []
        for x in L:
            cur.append(x)
            if x["ruling_after"]:
                out.append((lac, en, cur)); lac = en = None; cur = []
        if cur:
            out.append((lac, en, cur))
    return out


chapter_of = {}
for ch in CH:
    CH[ch] = (CH[ch][0], [(f"{'v' if ch < 6 else 'fr'}{piece(s[2][0]['k'])}-p{i}", piece(s[2][0]["k"])) + s for i, s in enumerate(split(CH[ch][1]), 1)])
    for s in CH[ch][1]:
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
    if x["k"] == "3C" and x["line"] == "16′":
        f.append("TLHdig has no line 15′ in this column; its numbers are kept.")
    return f


LICENSE = "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 324.2–.8. Changes made: markup converted; segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain."
total = 0
for ch, (pieces, segdefs) in CH.items():
    segs = []
    for sid, pc, lac, en, L in segdefs:
        L = [x for x in L if x["words"]]
        assert L, sid
        rows = []
        for i, x in enumerate(L):
            r = {"n": x["line"], "refId": refid(ch, x), "translit": x["t"], "cuneiform": x["cu"].replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),
                 "witness_primary": wit(x), "tlhdigLabel": x["lnr"], "attestation_line": "primary", "editionPiece": f"CTH 324.{pc}",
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
        segs.append({"id": sid, "label": f"CTH 324.{pc}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"CTH 324.{pc}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(k[-1] for k in ks), "preceding_lacuna": {"type": "damage" if "open source" not in (lac or "") else "not-in-open-source", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None, "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({r["witness_primary"].split(" (")[0].split(" ")[0] + r["witness_primary"].split(" ")[1] for r in rows}, key=lambda z: (int(z[:-1]), z[-1]))
    NAME = {3: "Telipinu, second version (CTH 324.2)", 4: "Telipinu, third version (CTH 324.3)", 5: "Telipinu, fourth version (CTH 324.4)", 6: "Telipinu, fragments (CTH 324.7 and CTH 324.8)"}
    RULE = {3: "B (IBoT 3.141), C (KUB 33.6 (+) 33.7) and D (KUB 33.5) are in Middle Hittite script ('mh.'), A (KUB 33.4) in Late New Hittite ('sjh.'). A is therefore the text only for its first six lines, which no other copy has. Among B, C and D the fuller one is the text.",
            4: "B (KUB 33.10) and E (KBo 34.26 + 34.28) are in Middle Hittite script ('mh.'), A (KUB 33.9) and C (KUB 33.12) in New Hittite ('jh.'). A and C are the text only where B and E are lost; of the first two lines of E, which hold only traces, A has the words.",
            5: "One copy, in New Hittite script ('jh.'). The left part of both columns is lost, so no line is whole.",
            6: "324.7: one copy, New Hittite script ('jh.'). 324.8: B (KUB 54.85) is in Middle Hittite script ('mh.') and is the text; A (KBo 32.7, 'jh.') is the text only where B is lost. Some scholars treat 324.7 within the second version; the edition keeps it apart, and so does this book."}
    MISS = {3: None, 4: "The edition also lists a copy D (445/z, unpublished); the same number is now joined to the first version (KBo 55.8, chapter 1).", 5: "Column II line 3′ holds no sign and is left out.", 6: "Lines without any sign (324.7 II 8, 9) are left out. The fragments CTH 324.5 (KUB 33.14), .6 (KBo 51.8) and .9 (IBoT 4.8) hold single words and are not translated (founder ruling 2026-12-21). Bo 8280 (DBH 43/2 no. 12), three broken lines which the Konkordanz compares with 324.7 II 16–17, is not in the edition and is not used."}
    src = {"type": "hittite-oldest-witness-edition-dependent", "composition": NAME[ch],
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness), script dates from the Konkordanz (read 2026-12-21): " + RULE[ch] + " The other copies are in duplicates[]. No version is filled from another version.",
           "missing": MISS[ch],
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_v1.py). Photo check PENDING.",
           "witnesses": {k: F[k][2] for k in F if piece(k) in pieces},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 324.2–.8 (exemplar pages, read 2026-12-21): line and clause numbers only; text and translation not copied."],
           "numbering": "refId TELI-WOH-{chapter}.{group}{copy}[.{column}]:{n}: the edition's group number (2 = CTH 324.2) and copy letter, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′); joined pieces of 324.2 C and 324.3 E use the number of the whole column. editionClauses = the edition's clause numbers inside the group; copies are paired by them.",
           "notation": "As chapters 1 and 2: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; determinatives in {}; logograms in capitals.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{F[k][0]}.xml" for k in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "telipinu-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
paired = {dd["witness"] for ch in CH for s in CH[ch][1] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
