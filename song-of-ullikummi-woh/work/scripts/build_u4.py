"""Build source-hit-4.json for song-of-ullikummi-woh, chapter 4: the small fragments
of the Hittite Song of Ullikummi that the edition gives separately (CTH 345.I.4-I.10),
from parse_any.py output.

Usage: python3 -I build_u4.py <r4 dir> <out file>

Each fragment is one manuscript, unplaced, with its own clause series: no pairing,
no fills. TLHdig gives no column labels for them. Paragraphs follow TLHdig's
paragraph rulings (ruling_after); the edition's paragraph numbers are not in hand.
Segment labels are structural; the Editor writes sense labels.
"""
import json
import re
import sys

d, out = sys.argv[1], sys.argv[2]

FRAGS = [  # (key, CTH, publication, excavation no., lines, concordance remark or None)
    ("I4", "CTH 345.I.4", "KBo 26.62", "263/w", 9, None),
    ("I5", "CTH 345.I.5", "KBo 26.96", "531/v", 11,
     "The Konkordanz lists KBo 26.96 as an indirect join to KBo 26.65+, copy A of Tablet III; the edition gives it separately as CTH 345.I.5. Its text does not match the parts of A that TLHdig's header attributes to it."),
    ("I6", "CTH 345.I.6", "KBo 26.97", "1100/v", 11, None),
    ("I7", "CTH 345.I.7", "KBo 26.98", "1218/v", 8, None),
    ("I8", "CTH 345.I.8", "KBo 26.99", "1112/z", 9, None),
    ("I9", "CTH 345.I.9", "KBo 26.66", "252/w", 10,
     "The Konkordanz lists 252/w (KBo 26.66) among the pieces of KBo 26.65+, copy A of Tablet III, and notes that the edition gives it separately as CTH 345.I.9.A; no line of A in TLHdig carries it."),
    ("I10", "CTH 345.I.10", "KBo 26.63", "780/v", 7, None),
]


def ids_of(L):
    out = []
    for i in ([L["continues_clause_id"]] if L["continues_clause_id"] else []) + list(L["clause_ids"]):
        if i not in out:
            out.append(i)
    return out


def pid(label):
    return label.replace("′", "p").replace("″", "pp")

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




def refid(key, L):
    return f"ULLI-WOH-4.{key}:{pid(L['line'])}"


def witness(key, pub, L):
    return f"{key.replace('I', 'I.', 1)} {L['line']} ({pub})"


def para_of(*a):
    return None


segs = []
for key, cth, pub, exc, n, remark in FRAGS:
    Ls = json.load(open(f"{d}/{key}.json", encoding="utf-8"))
    assert len(Ls) == n, (key, len(Ls))
    groups, cur = [], []
    for L in Ls:
        cur.append(L)
        if L["ruling_after"] and L is not Ls[-1]:
            groups.append(cur); cur = []
    groups.append(cur)
    for gi, G in enumerate(groups, 1):
        sid = f"{key.lower()}-p{gi}"
        first, last = G[0]["line"], G[-1]["line"]
        rng = first if first == last else f"{first}–{last}"
        label = f"{cth} ({pub}), {rng}" + (f" (paragraph {gi} of the fragment)" if len(groups) > 1 else "")
        seg = {"id": sid, "label": label, "editionParagraph": None, "witness": key, "lines": []}
        if gi == 1:
            seg["preceding_lacuna"] = {"type": "placement",
                                       "text": f"{cth} ({pub}, excavation no. {exc}): a fragment of the Song of Ullikummi that the edition gives separately and does not place in the text of any tablet; its clause ids are its own series.",
                                       "approx_lines_missing": None,
                                       "i18n": {"en": f"[A separate fragment, {cth} ({pub}), follows; the edition does not place it.]"}}
        else:
            seg["preceding_lacuna"] = None
        for L in G:
            r = {"n": L["line"], "refId": refid(key, L), "translit": L["translit"], "cuneiform": L["cu"],
                 "witness_primary": witness(key, pub, L), "tlhdigLabel": L["lnr"], "attestation_line": "unplaced-fragment",
                 "editionParagraph": None, "duplicates": [], "broken": L["has_break"], "damaged": L["has_damage"],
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
            fl = flags_for(L, key)
            if fl:
                r["flags"] = fl
            r["placement"] = f"{cth}: unplaced; not paired with any tablet." + (" " + remark if remark else "")
            seg["lines"].append(r)
        segs.append(seg)

rows = [r for s in segs for r in s["lines"]]
assert len(rows) == sum(f[4] for f in FRAGS) == 65 and len({r["refId"] for r in rows}) == 65

src = {
    "type": "hittite-oldest-witness-edition-dependent",
    "composition": "Song of Ullikummi (CTH 345.I.4–I.10): seven small fragments the edition gives separately",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness): each fragment is its own witness (all New Hittite), given as TLHdig publishes it. The edition does not place them in the text of any tablet, so each is given as its own unplaced, unpaired passage, in the edition's order (I.4 to I.10).",
    "method": "Edition-dependent, labelled. Transliteration as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), from E. Rieken et al., Mythen der Hethiter (hethiter.net/: CTH 345.I.4–I.10, INTR 2009-08-20/31). Markup converted mechanically (work/scripts/parse_any.py, build_u4.py). TLHdig gives no column labels for these fragments; paragraphs follow TLHdig's paragraph rulings. Photo check PENDING.",
    "witnesses": {k: f"{c}.A = {p} (excavation no. {e}), {n} lines." + (" " + rm if rm else "") for k, c, p, e, n, rm in FRAGS},
    "readingAids": [
        "cuneiform: TLHdig's own Unicode rendering per line (cu attribute), CC BY 4.0, unchanged; a reading aid back-rendered from the transliteration, not a facsimile.",
        "S. Košak, Konkordanz der hethitischen Keilschrifttafeln (hethiter.net), CTH 345 entries: piece identities and join remarks only.",
    ],
    "numbering": "refId ULLI-WOH-4.{fragment}:{n} = fragment CTH 345.I.4–I.10 (I4 … I10), line n as numbered in TLHdig Beta 0.4 (frozen; p = ′). editionLines = the edition's line numbers (TLHdig clb nr); tlhdigClauseIds = TLHdig's clause ids, a separate series for each fragment. Segment labels are structural; sense labels are written by the Editor.",
    "notation": "As Tablets I–III: [ ] lost (text inside = the edition's restoration); ⸢ ⸣ damaged; [...] lost stretch; … TLHdig lost-word placeholder; (_) possible further lost word; ! corrected sign; (?) uncertain; <x> omitted sign supplied by the edition; <<x>> superfluous or erased; determinatives in {}; logograms in capitals.",
    "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), doi:10.5281/zenodo.24373727, CC BY 4.0; text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 345.I.4–I.10. Changes made: markup converted; segments and restoration/damage/logogram fields derived. tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's apparatus and all English built on this file are CC0 1.0. The ancient text is in the public domain.",
    "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
    "fetchedAt": "2026-12-19 (TLHdig zip from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969)",
    "copyTextFiles": [f"TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 345_XML_MYTH/{p}.xml" for _, _, p, *_ in FRAGS],
}
doc = {"schemaVersion": 1, "bookSlug": "song-of-ullikummi-woh", "chapter": 4,
       "composition": src["composition"], "source": src, "segments": segs}
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"segments {len(segs)} lines {len(rows)} restored {sum(r['restored'] for r in rows)} flags {sum(1 for r in rows if r.get('flags'))}")
for s in segs:
    print(s["id"], len(s["lines"]), s["lines"][0]["refId"], "..", s["lines"][-1]["refId"], "|", s["label"])
