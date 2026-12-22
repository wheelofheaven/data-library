"""Build source-hit-1..2.json for song-of-silver-woh (CTH 364) from parse_any.py output.

Usage: python3 -I build_h1.py <parsed dir> <kolon.json> <out dir>

Founder rulings 2026-12-22: the six pieces of the edition, in its order, in two chapters
(1 = proem and birth, 2 = the other pieces); KBo 52.262 named, two lines paired by wording.
Copy text per passage = the oldest copy, among copies of one date the fullest; other copies
are in duplicates[], paired by the edition's clause numbers (kolon.json: numbers and line
labels only, read from the edition's exemplar pages).
"""
import json
import re
import sys

d, kfile, outdir = sys.argv[1:4]
KOL = json.load(open(kfile, encoding="utf-8"))
# piece + copy: (file, [column labels of parse_all.py output], publication)
F = {"1A": ("HFAC 12", ["Vs-"], "HFAC 12"),
     "2A": ("KUB 33.115", ["Vs-I", "Vs-II", "Rs-III", "Rs-IV"], "KUB 33.115"), "2B": ("KUB 36.18", ["Vs-II", "Rs-III"], "KUB 36.18 (+ KBo 26.113)"),
     "2C": ("KUB 36.18a", ["x"], "KUB 36.18a"), "2D": ("KBo 22.80", ["re-Kol-", "li-Kol-"], "KBo 22.80 (+ KBo 26.107)"),
     "3A": ("KBo 26.107", ["lk-Kol-", "re-Kol-"], "KBo 26.107 (+ KBo 22.80)"),
     "4A": ("KUB 17.4", ["x"], "KUB 17.4"), "4B": ("KBo 22.82", ["x"], "KBo 22.82"), "4C": ("KBo 26.146", ["x"], "KBo 26.146"),
     "5A": ("KUB 36.19", ["x"], "KUB 36.19"), "5B": ("KUB 33.91", ["x"], "KUB 33.91"),
     "6A": ("Bo 5019", ["x"], "Bo 5019"), "1X": ("KBo 52.262", ["x"], "KBo 52.262 (+ Bo 7726)")}
COLS = {"Vs-": "", "x": "", "Vs-I": "I", "Vs-II": "II", "Rs-III": "III", "Rs-IV": "IV", "re-Kol-": "r", "li-Kol-": "l", "lk-Kol-": "l"}
COLD = {"": "", "I": "i ", "II": "ii ", "III": "iii ", "IV": "iv ", "r": "r. col. ", "l": "l. col. "}
# KBo 52.262 is not in the edition (published later; Konkordanz: par. HFAC 12 4'-8'): paired by wording only where the words agree
MANUAL = {"1X": {"5′": "7", "6′": "8"}}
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
            x["k"], x["col"], x["pub"] = k, COLS[c], pub
            out.append(x)
    if k == "1X":
        kol = None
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
                if re.sub(r"\D", "", lab) == re.sub(r"\D", "", x["line"]) and re.sub(r"\d.*", "", lab.replace("Vs. ", "").replace("Rs. ", "")).strip() == x["col"]:
                    x["cl"] = cl
                    pool.pop(i)
                    break
        print("matched by label:", k, len(kol), len(out), [x["line"] for x in out if not x["cl"]])
    else:
        for x in out:
            x["cl"] = []
    for x in out:
        x["t"] = tidy(x["translit"], k in MANUAL)
        if k == "2A" and x["col"] == "II" and x["line"] == "12′":  # the edition's page prints this line twice, once per clause
            x["cl"] = [48, 49]
    return out


ALL = {k: load(k) for k in F}
piece = lambda k: k[:-1]


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    return f"SILV-WOH-{ch}.{x['k']}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    return f"{piece(x['k'])} {x['k'][-1]} {COLD[x['col']]}{x['line']} ({x['pub']})"


def pick(k, col=None, a=0, b=999):
    L = [x for x in ALL[k] if (col is None or x["col"] == col)]
    return L[a:b]


G1 = "[The text between these pieces is lost.]"
COL = "[An unknown number of lines is lost.]"
# (segment id, piece, lacuna text or None, English lacuna, lines)
CH = {
 1: [("the-singer-begins", "1", None, None, pick("1A", None, 0, 6)),
     ("silver-and-the-fatherless", "1", None, None, pick("1A", None, 6)),
     ("traces-column-i", "2", G1, G1, pick("2A", "I", 0, 2)),
     ("the-months", "2", None, None, pick("2A", "I", 2, 9)),
     ("column-i-ends", "2", None, None, pick("2A", "I", 9)),
     ("speaking-again", "2", COL, COL, pick("2B", "II", 0, 3)),
     ("his-fathers-city", "2", None, None, pick("2B", "II", 3, 11)),
     ("kings-of-the-lands", "2", None, None, pick("2A", "II", 0, 7)),
     ("kumarbi-is-not-found", "2", None, None, pick("2A", "II", 7)),
     ("the-storm-god-is-told", "2", COL, COL, pick("2A", "III", 0, 8)),
     ("the-storm-god-and-his-vizier", "2", None, None, pick("2A", "III", 8, 18)),
     ("the-storm-god-sees", "2", None, None, pick("2A", "III", 18)),
     ("the-old-men", "2", G1, G1, pick("2B", "III")),
     ("the-fetter", "2", COL, COL, pick("2A", "IV", 0, 5)),
     ("the-vizier-and-the-spear", "2", None, None, pick("2A", "IV", 5)),
     ("the-city-of-urkish", "2", G1, G1, pick("2C")),
     ("traces-left-column", "2", G1, G1, pick("2D", "l"))],
 2: [("kumarbi-bows", "3", "Lost text of unknown length; the place of this piece is a reconstruction.", G1, pick("3A", "r")),
     ("the-staff", "4", G1, G1, pick("4A", None, 0, 1)),
     ("you-too-are-fatherless", "4", None, None, pick("4A", None, 1, 10)),
     ("silver-tells-his-mother", "4", None, None, pick("4A", None, 10)),
     ("the-fetter-and-the-gods", "5", G1, G1, pick("5A", None, 0, 4)),
     ("sun-and-moon-brought-down", "5", None, None, pick("5A", None, 4, 12)),
     ("do-not-kill-us", "5", None, None, pick("5A", None, 12, 17) + pick("5B", None, 10)),
     ("ishtar", "6", G1, G1, pick("6A", None, 0, 5)),
     ("silver-and-ishtar", "6", None, None, pick("6A", None, 5, 13)),
     ("traces-end", "6", None, None, pick("6A", None, 13))]}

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
                if x["k"] != "1A" or MANUAL[k].get(y["line"]) != x["line"]:
                    continue
                pair, sh = "by wording (a later-published tablet outside the edition)", []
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
    if x["k"] == "5B" and x["line"] == "13′":
        f.append("TLHdig and the edition give line 14′ before line 13′ on this fragment; kept in their order.")
    return f


LICENSE = "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 364.1–.6. Changes made: markup converted; segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain."
total = 0
for ch, segdefs in CH.items():
    segs = []
    for sid, pc, lac, en, L in segdefs:
        L = [x for x in L if x["words"] and SIGN.search(x["t"])]  # a line the edition marks as without signs is no text line
        assert L, sid
        rows = []
        for i, x in enumerate(L):
            r = {"n": x["line"], "refId": refid(ch, x), "translit": x["t"], "cuneiform": x["cu"].replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),
                 "witness_primary": wit(x), "tlhdigLabel": x["lnr"], "attestation_line": "primary", "editionPiece": f"CTH 364.{pc}",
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
        nm = lambda x: f"{x['k'][-1]} {COLD[x['col']]}{x['line']}"
        segs.append({"id": sid, "label": f"No. {pc}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"No. {pc}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(k[-1] for k in ks), "preceding_lacuna": {"type": "damage", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None, "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({r["witness_primary"].split(" ")[0] + r["witness_primary"].split(" ")[1] for r in rows})
    src = {"type": "hittite-oldest-witness-edition-dependent",
           "composition": f"Song of Silver (CTH 364), chapter {ch} of 2: pieces " + ", ".join(dict.fromkeys(s["editionPiece"] for s in segs)),
           "order": "The edition's order (CTH 364.1–.6), after Hoffner's reconstruction (FsOtten² 1988); the order of the pieces is not preserved (founder ruling 2026-12-22). Within piece 2 the copies are placed by the edition's clause numbers; between blocks of different copies the length of the lost text is unknown, except where B ii 11′ and A ii 1′ share a clause.",
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the Konkordanz dates every copy to New Hittite script ('jh.'), and 2 B (KUB 36.18 + KBo 26.113) to Late New Hittite ('sjh.'). Where copies overlap the older copy is the copy text (2 A or 2 D before 2 B); among copies of the same date the fullest. The others are in duplicates[].",
           "missing": "KBo 52.262 (+ Bo 7726), published after the edition, repeats part of the proem (Konkordanz: par. HFAC 12, 4′–8′); two of its lines are paired with HFAC 12 by wording, the rest is named only (founder ruling 2026-12-22). Joins after the edition (Konkordanz): KUB 36.18 + KBo 26.113 (2 B), KBo 22.80 (2 D) + KBo 26.107 (3 A), so pieces 2 and 3 stand partly on one tablet.",
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_s1.py). Photo check PENDING.",
           "witnesses": {k: F[k][2] for k in F if piece(k) in {s["editionPiece"] for s in segs}},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 364.1–.6 (exemplar pages, read 2026-12-22): piece, line and clause numbers only; text and translation not copied."],
           "numbering": "refId SILV-WOH-{chapter}.{piece}{copy}[.{column}]:{n}: the edition's piece number and copy letter, column I–IV, or r/l for the right/left column of a fragment, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″). editionClauses = the edition's clause numbers inside the piece; copies are paired by them.",
           "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; : a gloss wedge; determinatives in {}; logograms in capitals. KÙ.BABBAR is the name Silver where it names the person, the metal otherwise.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{F[k][0]}.xml" for k in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "song-of-silver-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
paired = {dd["witness"] for ch in CH for s in CH[ch] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
