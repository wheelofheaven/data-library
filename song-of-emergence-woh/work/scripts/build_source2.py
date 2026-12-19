"""Build source-hit-2.json from the parsed TLHdig column II lines.

Usage: python3 -I build_source.py <col1-lines.json> <out source-hit-1.json>
"""
import json
import sys

lines = json.load(open(sys.argv[1], encoding="utf-8"))
assert len(lines) == 87, len(lines)

# Segments = the edition's paragraphs (§1-§8), which coincide with the single
# paragraph rulings (parsep) TLHdig records after i 4, 11, 17, 24, 29, 36, 41.
# Labels are provisional sense labels for the Translator, not translation.
SEGMENTS = [
    ("ii-p9", "§ 9′", "§ 9′, ii 1–3 (column II opens after the lost end of column I)", 1, 3),
    ("ii-p10", "§ 10′", "§ 10′, ii 4–15", 4, 15),
    ("ii-p11", "§ 11′", "§ 11′, ii 16–22", 16, 22),
    ("ii-p12", "§ 12′", "§ 12′, ii 23–28", 23, 28),
    ("ii-p13", "§ 13′", "§ 13′, ii 29–38", 29, 38),
    ("ii-p14", "§ 14′", "§ 14′, ii 39–54", 39, 54),
    ("ii-p15", "§ 15′", "§ 15′, ii 55–70", 55, 70),
    ("ii-p16", "§ 16′", "§ 16′, ii 71–75", 71, 75),
    ("ii-p17", "§ 17′", "§ 17′, ii 76–87 (column II breaks off)", 76, 87),
]

rulings = [int(L["line"]) for L in lines if L["ruling_after"]]
assert rulings == [3, 15, 22, 28, 38, 54, 70, 75], rulings

WITNESS = "KUB 33.120"
segs = []
for sid, para, label, a, b in SEGMENTS:
    seg = {"id": sid, "editionParagraph": para, "label": label,
           "preceding_lacuna": None, "lines": []}
    for L in lines[a - 1:b]:
        n = int(L["line"])
        assert L["frag"] == "€1"  # every column II line is on KUB 33.120 (Bo 2388)
        clauses = ([L["continues_clause"]] if L["continues_clause"] else []) + L["clauses"]
        row = {
            "n": n,
            "refId": f"EMRG-WOH-II:{n}",
            "translit": L["translit"],
            "cuneiform": L["cu"],
            "witness_primary": f"{WITNESS} ii {n}",
            "tlhdigLabel": L["lnr"],
            "attestation_line": "primary",
            "duplicates": [],
            "restored": bool(L["restorations"]),
            "broken": L["has_break"],
            "damaged": L["has_damage"],
            "editionLines": clauses,
        }
        if L["restorations"]:
            row["restorations"] = L["restorations"]
        if L["logograms"]:
            row["logograms"] = L["logograms"]
        if L["notes"]:
            row["tlhdigNotes"] = [
                {"n": nt.get("n"), "afterText": nt["after"], "text_de": nt["text"]}
                for nt in L["notes"]
            ]
        flags = []
        if L["ruling_after"]:
            row["ruling_after"] = L["ruling_after"]
        if L["gap_after"]:
            flags.append("TLHdig: '" + L["gap_after"]["c"] + "' (column II breaks off after this line); "
                         "edition clause " + ",".join(map(str, L["trailing_clause_break"])) +
                         " begins after the break.")
        if L["translit"].count("⸢") != L["translit"].count("⸣"):
            flags.append("TLHdig damage markup is unbalanced on this line (a ⸢ opens without a matching ⸣); "
                         "kept exactly as TLHdig has it; for the Hittitologist and photo check.")
        if "<<" in L["translit"]:
            flags.append("<<x>> = TLHdig 〈〈x〉〉, a superfluous or erased sign; TLHdig gives no note here.")
        if "˽" in L["translit"]:
            flags.append("˽ = TLHdig's joining mark between two Akkadograms written as one unit (A-NA˽PA-NI); kept as given.")
        if "(_)" in L["translit"]:
            flags.append("(_) = TLHdig placeholder for a possible further lost word; kept as given.")
        if flags:
            row["flags"] = flags
        seg["lines"].append(row)
    segs.append(seg)

source = {
    "schemaVersion": 1,
    "bookSlug": "song-of-emergence-woh",
    "chapter": 2,
    "composition": "CTH 344, tablet A, column II",
    "source": {
        "type": "hittite-oldest-witness-edition-dependent",
        "composition": "Song of Emergence (Kingship in Heaven; Song of Kumarbi), CTH 344: tablet A, obverse column II",
        "copyTextRule": "Founder rule 2026-12-01 (oldest witness): tablet A (KBo 52.10+ = KUB 33.120+), a New Hittite copy, is the oldest and fullest witness; no Middle Hittite manuscript exists. Tablet B (KUB 36.1) duplicates only A iii 27'-39' (edition ll. 216-234) and has no counterpart for column II, so every column II line is primary. Gaps stay gaps; nothing is filled from a translation or from memory.",
        "method": "Edition-dependent, photo-checked, labelled (founder ruling 2026-12-14, option A). Transliteration of tablet A (KBo 52.10+ = KUB 33.120+) as published in TLHdig Beta 0.4 (Müller, Prechel, Rieken, Schwemer 2026, CC BY 4.0), which derives from the Mythen der Hethiter edition (Rieken et al.). Sign values, break marks, damage marks and restorations follow that edition and are not an independent reading. Only the markup was converted to house notation, mechanically (scripts/parse_col.py in the build folder). Line structure and paragraph division are to be checked against the Mainz Fotoarchiv photographs (BoFN02279 and others), which are not reproduced. Photo check PENDING.",
        "witnesses": {
            "A": "CTH 344 A = KBo 52.10+ (TLHdig docID): KUB 33.120 (Bo 2388, €1, main piece, cols. I-IV) + KUB 33.119 (Bo 3892) + KUB 48.97 (Bo 4301) + KUB 36.31 (Bo 6972) + KBo 52.10 (1194/u) + CHDS 6.157 (Bo 4627). Ḫattuša, Temple I; New Hittite script (Konkordanz: jh.); copied by the scribe Ašḫapala from a worn older tablet (colophon). Every column II line is on KUB 33.120 (TLHdig label {€1} Vs. II n).",
            "B": "CTH 344 B = KUB 36.1 (Bo 3120), New Hittite: no column II lines (its edition clauses start at 216)."
        },
        "copyTextFiles": [
            "TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 344_XML_MYTH/KBo 52.10+.xml (320,016 bytes; header: created 2005-11-07, joins by TS 2024-04-26, corrected by TS 2024-04-29)",
            "TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 344_XML_MYTH/KUB 36.1.xml (checked: no column II overlap)"
        ],
        "readingAids": [
            "cuneiform: TLHdig's own Unicode cuneiform rendering per line (the cu attribute of each lb element), CC BY 4.0, copied unchanged. It is a READING AID back-rendered from the transliteration by TLHdig, not a facsimile of the tablet: ▒ marks a sign lost and not restored; restored signs are rendered like preserved signs; damage marks are not shown.",
            "E. Rieken et al. (ed.), hethiter.net/: CTH 344 (TX 2012-06-08, TRde 2009-08-31): consulted for paragraph numbers only; its text and German translation are not copied.",
            "TLHdig mrp fields (lemma, German gloss, morphology; CC BY 4.0) are available in the copy-text file as a lexical aid; not copied into this file."
        ],
        "numbering": "refId EMRG-WOH-II:n = physical line n of column II (obverse) of KUB 33.120, as numbered in TLHdig Beta 0.4 ({€1} Vs. II n); numbering frozen to that version. editionLines gives the Rieken edition clause-lines (65-184) the physical line carries, a clause running in from the previous line first. editionParagraph per segment = the edition's § (§ 9′-17′, read from the online edition page for tablet A, 2026-12-19); the eight single paragraph rulings TLHdig records (after ii 3, 15, 22, 28, 38, 54, 70, 75) coincide with those §§. Segment labels are structural; sense labels are written by the Editor from the English.",
        "notation": "TLHdig transliteration with its markup converted: [ ] lost (del_in/del_fin); ⸢ ⸣ damaged (laes_in/laes_fin); [...] lost stretch of unstated length (an empty TLHdig break); … TLHdig's placeholder for one lost word (kept); (_) TLHdig placeholder for a possible further lost word (kept); text inside [ ] = the edition's modern restoration; ! corrected sign (corr c=\"!\"); (?) uncertain (corr c=\"?\"); <x> omitted, <<x>> superfluous or erased (TLHdig 〈 〉, 〈〈 〉〉); determinatives in {} ({d} divine, {GIŠ}, {URU}, {ÍD}, {NA₄}, {ḪUR.SAG}, {MEŠ}, {ḪI.A}, {KAM}), with any break mark inside the braces kept where TLHdig puts it; Sumerograms and Akkadograms in capitals as TLHdig gives them, told apart in each line's logograms list (italic Akkadograms cannot be shown in plain text); ˽ TLHdig's joining mark, kept; subscript indices as TLHdig (kit₉, NA₄). Hittite i̯a is written -ia- as in TLHdig (the online edition prints -ya-). No sign was added, removed or changed.",
        "license": "Transliteration and cuneiform reading aid: TLHdig Beta 0.4 — G. Müller, D. Prechel, E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis (TLHdig) Beta Version 0.4, Zenodo, doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); text from E. Rieken et al., Mythen der Hethiter, hethiter.net/: CTH 344. Changes made: markup converted to house notation; lines grouped into segments; restoration, damage and logogram fields derived mechanically; TLHdig footnotes reduced to plain text. The tlhdigNotes (German) are TLHdig's, CC BY 4.0. The project's own apparatus (segment labels, flags, field structure, and all English translation, notes and glossary built on this file) is CC0 1.0. The ancient text is in the public domain.",
        "verificationStatus": "edition-dependent, photo-check pending; Hittitologist review required",
        "fetchedAt": "2026-12-19 (TLHdig zip re-downloaded from Zenodo 24373727, md5 a31a1ac9808ac77432466a910ed85969, identical to the 2026-12-14 copy text)"
    },
    "segments": segs,
}
json.dump(source, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)

allL = [r for s in segs for r in s["lines"]]
print("lines", len(allL), "segments", len(segs))
print("restored", [r["n"] for r in allL if r["restored"]])
print("broken", [r["n"] for r in allL if r["broken"]])
print("broken-not-restored", [r["n"] for r in allL if r["broken"] and not r["restored"]])
print("damaged", sum(r["damaged"] for r in allL), "clean", [r["n"] for r in allL if not (r["broken"] or r["damaged"])])
print("flags", [(r["n"], len(r["flags"])) for r in allL if r.get("flags")])
