# Book of the Heavenly Cow (book-of-the-heavenly-cow-woh) 1.0.0, Provisional: sign-off package

**Status:** all four chapters `stable` 1.0.0, verificationTier `provisional`. Signed off by zarazinsfuss on 2026-12-05 ("All four, Provisional"; "Sign off and publish"; comparison notes "Keep, notes only").
**Scope:** the whole text, 102 units:
- ch. 1, revolt and destruction: 26 units;
- ch. 2, withdrawal to the sky: 34 units plus 19 vignette captions;
- ch. 3, the new order: 15 units;
- ch. 4, the closing columns: 8 units.

**Founder ruling 2026-12-05:** "All four, Provisional". The shrine is about half illegible in the available photographs, and it ships with its gaps.

## Copy text (oldest-witness rule)

- **Tutankhamun's outermost shrine** (Carter 207, JE 60664, c. 1330 BCE) is the copy text wherever it has the passage. It is read from Harry Burton's photographs (Griffith Institute TAA i.3.24.26–37; © Griffith Institute, not reproduced; a courtesy notice is still to be sent).
  - It has none of the destruction or withdrawal narrative (Seti I cols 1–55).
  - It is secure for Seti 56–67 and 91–92, and for some captions.
  - S-25–37 is aligned to Seti 67/68–90 by position only.
  - The south panel is written retrograde: the signs face right, but the columns read left to right. The joins with Seti 57–58 and 91 prove it.
  - W-01–08 and the foot of S-37 are royal framing (Tutankhamun's titulary). They are recorded in `framing` and in notes, not as units.
- **Seti I (KV 17)** fills the rest: chapters 1–2, chapter 4's last columns and the captions. Lefébure 1886 pls. XV–XVIII is the copy text. Naville 1876 is the second witness, and the reading witness for cols 6, 36, 79–80 and the parts of cols 5, 35 and 37 hidden in the scan's gutter.
- **Method.** Each witness had two blind readers (one reading in reverse order) and referees. Budge 1912 and 1904 served as sign aids for the Seti text, with the plate deciding: there were 128 disagreements with Budge, and each went to the plate. A second pass aligned Budge's type sign by sign to raise confidence in cols 22–95. The TLA, Piankoff, Hornung, Lichtheim, Wente and the other modern editions were not used.
- **Units.** Project sense units, `BHC-WOH-{ch}:{n}`. Each unit carries a `tutCol`/`setiCol` concordance. Captions are `BHC-WOH-2:V1–V19`.
- **Source corrections:** 16 logged corrections in the sources' `corrections` arrays and in `work/source-corrections.md`. Most are *ḫr* → *ẖr* (sign T28). The rest are the 2:10 bracket, the removal of the Seti restoration at 3:3, and *ḥr?* at 1:20.

## Results

| | |
|---|---|
| Units | 102 (shrine-primary 24, Seti-primary 78) |
| Confidence by chapter | ch. 1: 8 high, 16 medium, 2 low · ch. 2: 2 / 28 / 23 · ch. 3: 0 / 8 / 7 · ch. 4: 0 / 0 / 8 |
| Unread share of the transliteration | ch. 1 ≈ 10% · ch. 2 ≈ 34% · ch. 3 ≈ 47% · ch. 4 ≈ 50% |
| Editorial questions | 106 raised, 106 resolved |
| Reviewer | approve-with-changes for all four chapters; all required changes applied (English revised in 15 units) |
| Overlay glossary | new, 1.0.1, 29 entries (26 direct, 2 inferred, 1 speculative) |
| Central glossary | proposals only (`work/central-glossary-proposals.json`); not applied, because the central file has no Egyptian entries yet |
| Lens leakage in the English | 0 |

Key readings:
- *ddꞽt* is translated "red ochre", not Budge's "mandrakes".
- "Life, prosperity, health" replaces Budge's "strength".
- The Heh gods.
- Nun.

Chapter titles claim only what the witness shows. Ch. 2 omits "Nut becomes the cow", because that falls in a gap in Seti I. Ch. 3 omits "deputy", and ch. 4 omits the *ba* litany and Heka, because the shrine does not show them.

## Decisions for you

1. **Sign off the four chapters as Provisional.** The book page will say that the readings are provisional, and that chapters 3–4 rest on a shrine that is about half illegible in the available photographs. **Recommended: sign off.**
2. **The two speculative comparison notes.**
   - **RULED 2026-12-05: sign off as Provisional; both notes kept, notes only.**
   - **1:23:** the destruction set beside the Raëlian report of the creators' decision to destroy life on Earth (TBWTT-2:58) and their later promise (TBWTT-2:66), with Atrahasis.
   - **2:7:** Ra's withdrawal to the sky set beside the creators' departure (TBWTT ch. 2).

   Both are framed under ADR 0021 as the hypothesis under investigation. Both state the differences: Ra is the sun god, the instrument is not a flood, the decreeing god halts the destruction himself, and Egyptology reads the book as a myth of the solar cycle and of kingship. The Reviewer kept both. **Recommended: keep, notes only.**

## Open checks

1. **Higher-resolution shrine scans** (the Griffith notice asks for them). They would let chapters 3–4 be re-read and move out of Provisional.
2. **Plate checks a person should make:**
   - 1:20, face (Lefébure) against heart (Naville);
   - 1:7, whether there is a verb of speaking;
   - 2:23, nine or six strokes;
   - 2:10, the plural strokes.
3. **A second copy of Lefébure 1886**, for cols 6, 36, 79 and 80, which the scan's gutter hides.
4. **3:1:** the spelling *Ḏḥwtj* should be *Ḏḥwtꞽ*. This is a source normalisation that was not authorised in this pass.
5. **Hornung 1982 verse numbers** (an optional `hornungVerse` concordance), and the scholarship cited as "(page to verify)".
6. **Central glossary:** add the first Egyptian entries from the proposals at the next central revision.
7. **Hieroglyph layer** (plan D2), deferred.

## Files

`source-egy-{1..4}.json`, `chapter-{1..4}.json` (with `reviewerReport`), `_meta.json`, `_translation-glossary.json` (1.0.1), `chapters-1-4-editor-report.md`, `chapters-1-4-reviewer-report.md`, and `work/`:
- the readings and the referee files for both witnesses;
- the reader memo;
- the build note and scripts;
- the source corrections;
- the central-glossary proposals.

No images are included.
