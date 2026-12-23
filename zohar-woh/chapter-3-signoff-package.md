# Zohar: Idra Rabba §§1–71 (zohar-woh) 1.0.0 — sign-off package

**Status:** `awaiting-human`, 1.0.0. Nothing is committed.
**Scope:** a new book in the kabbalah tradition, chapter 3 (the Idra Rabba, first pass). It has 72 units: the scribe's heading (§0) and Sulam §§1–71, which are Zohar III 127b–130b in the Mantua foliation. The chapter runs from the gathering, through the kings of Edom, to the Ancient One from the skull to the nose.

## Copy text (oldest-witness rule)

- **Toronto, Thomas Fisher Rare Book Library, Friedberg MSS 5-015**, fols. 263v–266v. It was copied in the early 15th century by Shabtai Balbo of Candia and is read from the Library's IIIF images.
- **Older witnesses are open checks:**
  - Paris, BnF héb. 839 (14th c.) is incomplete for §§1–71, opens differently, and its images could not be reached.
  - Escorial G-I-15 is not online.
- **Collation only:**
  - Mantua 1558–60 (the first printing) and Vat. ebr. 186 (early 15th c.).
  - A vocalized modern e-text of unknown licence, used only to place the Sulam paragraph boundaries on the manuscript. None of its text is shipped.
- **Method.** Two blind readers worked from the page images, reader A forwards and reader B in reverse page order. Two referees settled every disagreement on the image and placed the Sulam boundaries: R1 did §§1–23 and R2 did §§24–71. The manuscript text was compared with the received text only after both readings were settled. 338 differences of substance are listed per unit, and another 97 spelling-only differences are counted.
- **Image re-check** (after the Editor, for the four spots where the sense turns on one letter):
  - §71: ז, not נ ("seen and not seen", as at §31); high confidence.
  - §56: בגו "within", not a numeral; medium confidence.
  - §64: ד׳ "four"; medium confidence.
  - Heading: בנגידא, with מקשה confirmed; high confidence.
  - One slip: the checker saw the received heading in a work file before reading that spot. Its reading agrees with the transcription.
- **§44 eye-skip.** Friedberg omits the second white's clause, which gives that white the three lamps Netsaḥ, Ḥesed and Tif'eret. Vat. ebr. 186 has the clause (fol. 122v). The English follows Friedberg, and the missing words appear in the note only.

## Results

| | |
|---|---|
| Units | 72 (heading + §§1–71) |
| Unit confidence (lowest line in the unit) | 6 high, 32 medium, 33 low |
| Marginalia (mostly later hands) | 21, kept apart in the source file |
| Editorial questions | 95 raised, 95 resolved |
| Reviewer | approve-with-changes; 11 required changes, all applied |
| Overlay glossary | new, 1.0.1, 22 entries (21 direct, 1 speculative) |
| Central glossary | 6.5.0 (shared with Enūma eliš I): no new entries for this book; Zohar addenda and references added to 10 entries; `arc` added to the source languages |
| Lens leakage in the English | 0 |

"Low" means that at least one line in the unit has a doubtful letter. Doubts that change the sense are marked in the English with [?] or [doubtful word]. Other doubts are marked in the Aramaic only.

## Decisions for you

1. **The divine-name sign ∴ → "YHWH". RULED 2026-12-05: YHWH.** This is the recommended option, and the Editor and the Reviewer agree. It is the form the Library's Bible translations use (for example the central entry *bi-nishbati*, "says YHWH"). "Yahweh" would read the house identification into a text where the Name denotes an aspect of the one God. The alternatives are "the LORD" or a transliteration such as *Adonai*.
2. **The §12 comparison (speculative, notes only). RULED 2026-12-05: keep, notes only.** Kings that "did not endure" before the lasting arrangement are set beside the canon's account of earlier attempts that failed (TBWTT-4:49, 5:64). The note is framed under ADR 0021 as the project's hypothesis under investigation, and it states the difference: the Idra speaks of configurations within the Godhead, not of makers in history. The Reviewer keeps it. The options are keep (recommended) or drop.
3. **Editor rulings, recommended as they stand:**
   - Biblical names in their usual English forms (Israel, Joseph), with the rabbis transliterated. This applies to this book only.
   - §39: "Elohim understands", without the article.
   - §§60–61: *ramin* "cast / cast down", where the Daniel translation has "set". This is an exception confined to this book.
   - The §44 eye-skip is translated as written.

## Open checks

1. Paris BnF héb. 839 and Escorial G-I-15, if their images become reachable.
2. 33 units still contain at least one doubtful letter. A second image pass at higher magnification would raise this count.
3. Courtesy notices to the Fisher Library and the BAV are still to be sent; an earlier version of this line said they had been (see `.claude/plans/library-round-2026-12/courtesy-notices.md`). If either library objects, revisit this book.
4. Chapters 1–2 (Hakdamah, Bereshit) and the rest of the Idra (§§72 onward) are later passes.

## Files

- `source-arc-3.json`: the diplomatic transcription, with expansions, marginalia, collation and re-check notes for each unit.
- `chapter-3.json`, with `reviewerReport`.
- `_meta.json` and `_translation-glossary.json` (1.0.1).
- `chapter-3-editor-report.md` (with a section on the post-review changes) and `chapter-3-reviewer-report.md`.
- `work/`: both readings, both referee files, the reader memo and referee brief, the acquisition report, the image re-checks, and the central-glossary proposals.
- Elsewhere: the catalog entry in `catalog.json`; central glossary 6.5.0 in data-content.
