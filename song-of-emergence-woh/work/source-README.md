# song-of-emergence-woh: source layer, column I pilot

Built 2026-12-14 for round 2027-01. Research and file-building only. Nothing was edited or committed in any repository.
The plan is `.claude/plans/library-round-2027-01/plan-song-of-emergence.md`. Founder rulings of 2026-12-14 apply: option A, column I pilot, no reference English, the TLHdig cuneiform as a labelled reading aid, and Hittitologist review required.

## What is here

| File | What it is |
|---|---|
| `source-hit-1.json` | Copy-text layer for column I of tablet A. 46 lines in 8 segments, shaped like `enuma-elish-woh/source-akk-1.json`. |
| `_meta.json` | Book metadata modelled on `enuma-elish-woh/_meta.json`, with a `licensing` block in the style of `song-of-the-hoe-woh`. Code `EMRG-WOH`, `hit`. It names `chapter-1.json`, which does not exist yet: the Translator writes it. |
| `scripts/parse_col.py` | Mechanical TLHdig AOxml → house-notation converter. Run with `python3 -I parse_col.py <xml> "Vs. I" <out>`. |
| `scripts/build_source.py` | Builds `source-hit-1.json` from the parser output. |
| `dl/zenodo-24373727-live.json` | The Zenodo API record, fetched live on 2026-12-14. This is the licence evidence. |

The zip was not downloaded again. The scout's copy in `se-dl/tlhdig/` matches the Zenodo checksum: md5 `a31a1ac9808ac77432466a910ed85969`.
I used the scout's two extracted files and extracted nothing new. Temporary work files were deleted.

## Copy text

- **Dataset:** Thesaurus Linguarum Hethaeorum digitalis (TLHdig) Beta Version 0.4.
  - Zenodo record 24373727, doi:10.5281/zenodo.24373727, published 2026-11-19.
  - Creators: Gerfrid Müller (Würzburg), Doris Prechel (Mainz), Elisabeth Rieken (Marburg), Daniel Schwemer (Würzburg).
  - Zip: `TLHbasisONLINE25_1_ZENODO_Beta_04.zip` (78,999,594 bytes).
- **Files used:**
  - `TLHbasisONLINE25_1_ZENODO_Beta_04/CTH 344_XML_MYTH/KBo 52.10+.xml` (320,016 bytes). Tablet A, all six fragments.
    The header says: created 2005-11-07; joins by "TS" 2024-04-26; corrected 2024-04-29.
  - `…/CTH 344_XML_MYTH/KUB 36.1.xml` (tablet B). I checked it: its clauses start at edition clause-line 216, so it has **no column I lines**.
- **Witness:**
  - Every column I line is on KUB 33.120 (Bo 2388). TLHdig labels these lines `{€1} Vs. I 1` to `{€1} Vs. I 46`.
  - So every line is `attestation_line: "primary"`, `duplicates: []`, and there are no fills.
- **Licence evidence.** From the live Zenodo API record, fetched 2026-12-14:
  - The API field reads `"license": {"id": "cc-by-4.0"}`.
  - The record page shows the label "Creative Commons Attribution 4.0 International" and links `creativecommons.org/licenses/by/4.0/legalcode`.
  - The creators and the date match the scout's copy.

## What the file contains

- **46 lines.** RefIds run `EMRG-WOH-I:1` to `EMRG-WOH-I:46`. `witness_primary` reads `KUB 33.120 i n`.
- Each line has these fields:
  - `tlhdigLabel`;
  - `editionLines`: the Rieken clause-lines 1–63 the line carries, with a clause running in from the line before listed first;
  - `restored`, `broken` and `damaged`;
  - `restorations`: the bracketed text that is the edition's restoration;
  - `logograms`: each one tagged Sumerogram or Akkadogram;
  - `tlhdigNotes`: TLHdig's German footnotes as plain text, 14 in all, also CC BY;
  - `ruling_after`;
  - `flags`.
- **8 segments.** These are the edition's §§ 1–8. They coincide exactly with the 7 paragraph rulings TLHdig records, after i 4, 11, 17, 24, 29, 36 and 41.

  | Segment | Lines | Label |
  |---|---|---|
  | `i-proem` | 1–4 | The former gods are called to listen |
  | `i-alalu` | 5–11 | Alalu king in heaven, Anu serving him |
  | `i-anu` | 12–17 | Anu takes the throne |
  | `i-kumarbi-revolt` | 18–24 | Kumarbi revolts; Anu flees |
  | `i-the-bite` | 25–29 | Kumarbi's bite |
  | `i-gods-inside` | 30–36 | The gods inside Kumarbi |
  | `i-the-spitting` | 37–41 | Kumarbi spits |
  | `i-nippur` | 42–46 | To Nippur; the column breaks off |

  The labels are provisional sense labels, not translation.
- **Cuneiform.** I used TLHdig's own `cu` rendering, copied unchanged and labelled as a reading aid. In it, `▒` is a lost sign, and restored signs look the same as preserved ones.
- **Notation conversion.** The conversion is mechanical: `del` → `[ ]`, `laes` → `⸢ ⸣`, an empty break → `[...]`, `corr !`/`?` → `!`/`(?)`, `〈〈 〉〉` → `<< >>`, and determinatives → `{d}`, `{MEŠ}` and so on.
  - TLHdig's `…` (one lost word) and `(_)` (a possible extra lost word) are kept as they are.
  - No sign was added, removed or changed.

## Restored and broken lines

- **Restored** (the line holds modern restoration inside `[ ]`): 22 lines. These are i 1, 2, 3, 5, 6, 7, 8, 9, 10, 13, 18, 27, 28, 32, 37, 38, 40, 41, 42, 43, 44 and 45.
  - Most of these are single signs restored inside a word.
  - The large restorations are i 2, 3, 6, 38, 40, 41 and 42.
- **Broken but not restored:** i 4, 39 and 46.
- **Damage:** 42 of the 46 lines carry damage marks (`⸢ ⸣`). Only i 23 has no break and no damage at all.
- **Lines 41–46** are the start of the column's breakdown. The edition's own note says column I breaks off after i 46 ("Vs. I bricht ab").

## Spot check against the online edition

I compared all 46 lines with the 2012 online edition text (`se-dl/exA.txt`), with markup stripped. The edition was consulted only, not copied.
31 lines agree. The other 15 differ only in the following ways:

- **Sign values.** TLHdig writes `ku-mar-pí` where the 2012 edition has `ku-mar-bi` (12 lines), and `-ia-` where it has `-ya-`.
- **Different readings, where TLHdig is the newer text:**
  - i 13: `tar-uḫ-ta-an-za-an`, where 2012 has `tar-aḫ-`.
  - i 28: `me-mi-iš-⸢ke-u⸣-wa-an`, where 2012 has `-ki-u-`.
- **Sign indices:** `kit₉` and `NA₄`.

There are no differences in line division, and none in which signs are present.

## Flags and open checks

1. **Photo check (pending).** Two readers, blind to each other, check column I against the Mainz Fotoarchiv photos (Bo 2388: BoFN02279, BoFN05714 and others) for:
   - the number of lines (46);
   - the 7 paragraph rulings;
   - which lines are broken at either edge.

   TLHdig is not changed on the strength of a photo alone. Any disagreement goes to the Hittitologist.
2. **Hittitologist review (required before sign-off).** Every sign value is the edition's. Items to put to the reviewer:
   - i 46: TLHdig's damage markup is unbalanced (`⸢ŠÀ-ši ⸢wa⸣…`). It is kept as TLHdig has it.
   - i 28: `<<x>>`, probably DIŠ over an erasure (TLHdig note 11); and `A-NA˽PA-NI`.
   - i 22: HED reads "Anu as a bird" here; the collation favours `na-` (TLHdig note 10). The segment labels avoid the bird reading.
   - i 33: the numeral is 3, against "2" in Trabazo, Haas and Hoffner (TLHdig note 14).
   - i 42: `x-x⸣-u-wa-ni-ia-u-an-za` is disputed (TLHdig notes 18–19).
   - i 41: the restoration `{Ḫ]UR.SAG}`.
3. **Dataset builder.** Before the transliteration and cuneiform columns ship for this slug, the card needs:
   - a per-column CC BY 4.0 note;
   - `CC-BY-4.0` added to its `licenses` list.

   Until then, withhold those two columns. This is ruling D2.
4. **Translator inputs.**
   - There is no Hittite glossary; this is the first Hittite book. Expect every lexical decision to come up as an editorial question.
   - TLHdig's `mrp` fields (lemma, German gloss, morphology; CC BY 4.0) are in the XML but are not copied here. The `se-dl` XML stays available if the Translator wants them.
   - There is no reference English (ruling D6). Güterbock 1948 may be cited in notes only.

## Draft courtesy note to the Hethitologie-Portal Mainz

To: Dr. Charles W. Steitler (charles.steitler@adwmainz.de). For the founder to send.

> Subject: Use of TLHdig Beta 0.4 (CTH 344) and the Fotoarchiv
>
> Dear Dr. Steitler,
>
> Wheel of Heaven (wheelofheaven.world) is a small non-commercial library of ancient texts with new English translations, released CC0.
> We are preparing an English translation of the Song of Emergence (CTH 344), starting with column I of KUB 33.120.
>
> As our copy text we use the transliteration of tablet A in TLHdig Beta 0.4 (Zenodo, doi:10.5281/zenodo.24373727), under its CC BY 4.0 licence.
> It is credited to TLHdig, its four creators and the Mythen der Hethiter edition (E. Rieken et al.), with the changes we made (notation only) stated.
> We also look at the Fotoarchiv photographs of Bo 2388 to check line count and paragraph rulings. We do not reproduce them.
>
> Could you confirm that the CC BY 4.0 deposit covers the CTH 344 files in the Mythen folder? If you would prefer the photographs not to be used even in this way, please tell us.
> Thank you for making this material available.
>
> With kind regards,
> Zara Zinsfuss, Wheel of Heaven
