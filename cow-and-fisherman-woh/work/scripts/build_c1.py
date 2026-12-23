"""Build source-hit-1..2.json for cow-and-fisherman-woh (CTH 363) from parse_any.py output.

Usage: python3 -I build_c1.py <parsed dir> <kolon.json> <out dir>

Decided 2026-12-23 on the founder's delegation: the tale only (the Ishtar hymn CTH 717, cols. i-ii 27 of the same
tablet, is another text), two chapters: 1 = the Sun-god and the cow (cols. ii-iii), 2 = the fisherman (col. iv), with
the fragment KBo 34.266 at the end. One copy per passage, so there are no duplicates.
"""
import json
import re
import sys

d, kfile, outdir = sys.argv[1:4]
KOL = json.load(open(kfile, encoding="utf-8"))
# copy key: (parsed file, [column labels of parse_all.py output], publication, edition piece or None, script)
F = {"1A": ("KUB 24.7", ["Vs-II", "Rs-III", "Rs-IV"], "KUB 24.7", "1", "New Hittite"),
     "2A": ("KBo 34.266", ["x"], "KBo 34.266", "2", "New Hittite")}
COLS = {"x": "", "Vs-": "obv", "Rs-": "rev", "Vs-I": "I", "Vs-II": "II", "Vs-II_b": "II", "Rs-III": "III", "Rs-IV": "IV", "Rs-IV-": "", "li-Kol-": "l", "re-Kol-": "r"}
COLD = {"": "", "obv": "obv. ", "rev": "rev. ", "I": "i ", "II": "ii ", "III": "iii ", "IV": "iv ", "l": "left col. ", "r": "right col. "}
SIGN = re.compile(r"[A-Za-zÀ-žḪḫ₀-₉0-9]")
norm = lambda s: re.sub(r"\s+", " ", s.replace("′", "'").replace("″", "''")).strip()


def tidy(s):
    s = re.sub(r"\(space\)", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if "]" in s and (s.find("[") < 0 or s.find("[") > s.find("]")):
        s = "[" + s
    s = re.sub(r"\s+(⸣|-(?=\w))", r"\1", s)
    s = re.sub(r"(?:\[\.\.\.\]\s*)+(?=\[\.\.\.)", "", s)  # neighbouring losses of two clauses are one stretch of lost text
    s = re.sub(r"(\.\.\.\])(?:\s*\[\.\.\.\])+", r"\1", s)
    return s.strip()


def kol_lookup(k, lnr, nth):
    """Clause numbers of the nth line labelled `lnr` in edition copy k."""
    want = norm(re.sub(r"^\{€[\d+]+\}\s*", "", lnr))
    hit = [cl for lab, cl in KOL.get("363." + k, []) if norm(lab) == want]
    return hit[min(nth, len(hit) - 1)] if hit else None


def load(k):
    stray = None
    f, cols, pub, pc, script = F[k]
    out = []
    for c in cols:
        for x in json.load(open(f"{d}/{f}__{c}.json", encoding="utf-8")):
            x["k"], x["col"], x["pub"] = k, COLS[c], pub
            if c == "Rs-III" and x["line"] == "31″":  # TLHdig's slip: this line stands between iv 30″ and iv 31″
                stray = x; x["col"], x["line"] = "IV", "30″a"
                continue
            out.append(x)
    seen = {}
    for x in out:
        x["t"] = tidy(x["translit"])
        x["cl"] = (kol_lookup(k, x["lnr"], seen.get(x["lnr"], 0)) or []) if pc else []
        seen[x["lnr"]] = seen.get(x["lnr"], 0) + 1
    if stray:
        stray["t"] = tidy(stray["translit"]); stray["cl"] = kol_lookup(k, stray["lnr"], 0) or []
        out.insert(next(n for n, x in enumerate(out) if x["col"] == "IV" and x["line"] == "31″"), stray)
    return out


ALL = {k: load(k) for k in F}


def pid(n):
    return n.replace("‴", "ppp").replace("″′", "ppp").replace("″", "pp").replace("′", "p")


def refid(ch, x):
    return f"COWF-WOH-{ch}.{x['k']}{('.' + x['col']) if x['col'] else ''}:{pid(x['line'])}"


def wit(x):
    if x["k"].startswith("X"):
        return f"{x['line']} ({x['pub']}, outside the edition)"
    return f"{x['k'][:-1]} {x['k'][-1]} {COLD[x['col']]}{x['line']} ({x['pub']})"


def pick(k, col=None, a=0, b=999):
    L = [x for x in ALL[k] if (col is None or x["col"] == col)]
    return L[a:b]


def cl_range(k, col, lo, hi):
    return [x for x in ALL[k] if x["col"] == col and x["cl"] and lo <= min(x["cl"]) and max(x["cl"]) <= hi]


def byline(*refs):
    out = []
    for r in refs:
        k, ln = r.split()
        out.append(next(x for x in ALL[k] if x["line"] == ln and x["col"] in ("", "l") and SIGN.search(x["t"])))
    return out


COL = "[An unknown number of lines is lost.]"
UNPL = "[The place of this fragment in the text is not known.]"
# (segment id, edition piece label, lacuna text or None, English lacuna, lines)
TALE = [x for x in pick("1A", "II") if x["line"].endswith("′")]  # ii 1-27 = the Ishtar hymn, CTH 717
CH = {
 1: [("the-cow-in-the-meadow", "1", "[About nineteen lines are lost, with the beginning of the tale.]", "[About nineteen lines are lost, with the beginning of the tale.]", TALE),
     ("column-iii", "1", "[About four lines are lost.]", "[About four lines are lost.]", [x for x in pick("1A", "III") if x["line"].endswith("′")]),
     ("column-iii-lower", "1", "[About five lines are lost.]", "[About five lines are lost.]", [x for x in pick("1A", "III") if x["line"].endswith("″")])],
 2: [("at-the-rock", "1", "[About eight lines are lost.]", "[About eight lines are lost.]", [x for x in pick("1A", "IV") if x["line"] == "9′"]),
     ("at-the-rock-2", "1", "[About three lines are lost.]", "[About three lines are lost.]", [x for x in pick("1A", "IV") if x["line"] != "9′" and x["line"] != "59″"]),
     ("colophon", "1", None, None, [x for x in pick("1A", "IV") if x["line"] == "59″"]),
     ("fragment-2", "2", UNPL, UNPL, pick("2A"))]}


def split(segs):
    """Split at rulings. A line in which nothing is preserved is no text line: it becomes a stated gap, and its ruling still splits."""
    out = []
    for sid, pc, lac, en, L in segs:
        parts, cur, gap, lost = [], [], lac, 0
        for x in L:
            if not (x["words"] and SIGN.search(tidy(x["translit"]))):
                assert not cur or x["ruling_after"], ("empty line inside a segment", x["lnr"])
                lost += 1
                print("EMPTY LINE -> GAP", x["lnr"], "ruling", bool(x["ruling_after"]))
                if cur:
                    parts.append((gap, cur)); cur, gap = [], None
                continue
            if lost:
                assert lost == 1 and gap is None
                gap, lost = "[One line is lost.]", 0
            cur.append(x)
            if x["ruling_after"]:
                parts.append((gap, cur)); cur, gap = [], None
        if cur:
            parts.append((gap, cur))
        assert not lost
        for i, (g, P) in enumerate(parts):
            out.append((sid if i == 0 else f"{sid}-{i + 1}", pc, g, g, P))
    return out


CH = {ch: split(s) for ch, s in CH.items()}
chapter_of = {}
for ch, segs in CH.items():
    for s in segs:
        for x in s[4]:
            assert id(x) not in chapter_of, (s[0], x["lnr"])
            chapter_of[id(x)] = ch


def dups(ch, x):
    out = []
    pc = F[x["k"]][3]
    if not pc or not x["cl"]:
        return out
    for k, L in ALL.items():
        if F[k][3] != pc or k == x["k"]:
            continue
        for y in L:
            if not SIGN.search(y["t"]):
                continue
            sh = sorted(set(x["cl"]) & set(y["cl"]))
            if sh:
                out.append({"witness": wit(y), "refId": refid(chapter_of.get(id(y), ch), y), "translit": y["t"], "pairing": "the edition's clause numbers", "sharedClauses": sh})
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
    if x["k"] == "1A" and x["line"] == "64″":
        f.append("TLHdig's file puts A-NA after the break; its own word aid ('A-NA ša~') shows that it belongs before {d}ša-[...], 'to the god Sha…'. Kept as TLHdig has it.")
    if x["line"] == "30″a":
        f.append("TLHdig labels this line 'Rs. III 31″' by a slip; it stands in col. iv between 30″ and 31″.")
    for g in x.get("gaps_after") or []:
        f.append(f"TLHdig gap note {'at the head of this line' if g.get('at_head') else 'on or after this line'}: '{g.get('c')}'.")
    return f


LICENSE = ("Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, "
           "CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 363.1–.2. Changes made: markup converted; segments, order, gap lines, parallels and restoration/damage/logogram fields derived. tlhdigNotes "
           "(German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.")
total = 0
for ch, segdefs in CH.items():
    segs = []
    for sid, pc, lac, en, L in segdefs:
        L = [x for x in L if x["words"] and SIGN.search(x["t"])]  # a line without signs is no text line
        assert L, sid
        rows = []
        for i, x in enumerate(L):
            r = {"n": x["line"], "refId": refid(ch, x), "translit": x["t"], "cuneiform": (x["cu"] or "").replace("\U00100009", "(EZEN₄)").replace("?°?", "▒"),
                 "witness_primary": wit(x), "tlhdigLabel": x["lnr"], "attestation_line": "primary",
                 "editionPiece": (f"CTH 363.{pc}" if pc != "—" else "outside the edition (Konkordanz: CTH 363)"), "script": F[x["k"]][4],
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
        nm = lambda x: (f"{x['k'][-1] if not x['k'].startswith('X') else ''} {COLD[x['col']]}{x['line']}".strip())
        head = f"No. {pc}" if pc != "—" else F[L[0]["k"]][0]
        segs.append({"id": sid, "label": f"{head}, {nm(L[0])} – {nm(L[-1])}" if len(L) > 1 else f"{head}, {nm(L[0])}", "editionPiece": pc,
                     "witness": "+".join(F[k][0] for k in ks), "preceding_lacuna": {"type": "damage", "text": lac, "approx_lines_missing": None, "i18n": {"en": en}} if lac else None,
                     "lines": rows})
    rows = [r for s in segs for r in s["lines"]]
    assert len({r["refId"] for r in rows}) == len(rows) and len({s["id"] for s in segs}) == len(segs)
    used = sorted({F[k][0] for k in F if any(id(x) in chapter_of and chapter_of[id(x)] == ch for x in ALL[k])})
    src = {"type": "hittite-oldest-witness-edition-dependent",
           "composition": f"The Sun-god, the Cow and the Fisherman (CTH 363), chapter {ch} of 2: " + ("the Sun-god and the cow (cols. ii–iii)" if ch == 1 else "the fisherman (col. iv; a fragment)"),
           "order": "The order of the tablet. 363.2 (KBo 34.266) has no known place in the tale and stands at the end.",
           "copyTextRule": "Founder rule 2026-12-01 (oldest witness): the tale is known from one tablet, KUB 24.7, and one small fragment, KBo 34.266; no passage has a second copy, so there is no choice to make.",
           "missing": "Nothing: every line of the edition (130 + 8) is in the TLHdig Beta 0.4 deposit, KUB 24.7 under CTH 717 (checked 2026-12-23). Columns i–ii 27 of KUB 24.7 hold another text, a hymn to Ishtar (CTH 717), and are not part of this book. About nineteen lines between the two texts, with the beginning of the tale, are lost; so are the head of cols. iii and iv about five lines in the middle of col. iii, and col. iv 21″, a line in which nothing is preserved (a ruling follows it).",
           "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (CC BY 4.0), from E. Rieken et al., Mythen der Hethiter. Sign values, breaks, damage and restorations follow that edition and are not an independent reading. Markup converted mechanically (work/scripts/parse_any.py, build_c1.py). Photo check PENDING.",
           "witnesses": {F[k][0]: F[k][2] + f" ({F[k][4]} script)" for k in F if any(chapter_of.get(id(x)) == ch for x in ALL[k])},
           "readingAids": ["cuneiform: TLHdig's own Unicode rendering per line, a reading aid back-rendered from the transliteration, not a facsimile.",
                           "E. Rieken et al., hethiter.net/: CTH 363.1–.2 (exemplar pages, read 2026-12-23): piece, line and clause numbers only; text and translation not copied."],
           "numbering": "refId COWF-WOH-{chapter}.{piece}{copy}[.{column}]:{n}: the edition's piece number and copy letter, column II–IV, line n as numbered in TLHdig Beta 0.4 (frozen; p = ′, pp = ″). 1A.IV:30ppa is the line that TLHdig labels Rs. III 31″ by a slip; it stands between iv 30″ and iv 31″.",
           "notation": "As the Song of Ullikummi: [ ] lost (text inside = the edition's restoration); [...] lost stretch; ⸢ ⸣ damaged; … lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; : a gloss wedge; determinatives in {}; logograms in capitals.",
           "license": LICENSE, "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
           "fetchedAt": "2026-12-21 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
           "copyTextFiles": [f"{u}.xml" for u in used]}
    json.dump({"schemaVersion": 1, "bookSlug": "cow-and-fisherman-woh", "chapter": ch, "composition": src["composition"], "source": src, "segments": segs},
              open(f"{outdir}/source-hit-{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total += len(rows)
    print(f"ch {ch}: segments {len(segs)} lines {len(rows)} parallels {sum(len(r['duplicates']) for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
print("total", total)
used = set(chapter_of)
paired = {dd["witness"] for ch in CH for s in CH[ch] for x in s[4] for dd in dups(ch, x)}
print("read but neither text nor parallel:", [wit(x) for L in ALL.values() for x in L if id(x) not in used and wit(x) not in paired and SIGN.search(x["t"])])
print("no clause numbers:", [wit(x) for k in F if F[k][3] for x in ALL[k] if not x["cl"] and SIGN.search(x["t"])])
