# Book of the Heavenly Cow: build note for source-egy-1…4.json

Built 2026-12-05 from the settled referee readings. Nothing was re-read from the images. Scripts: `scripts/build.py` (builder), `scripts/validate.py` (checks). Both run with `python3 -I`.

## Inputs

- Seti I, cols 1–21: `referee/S1/final.json`. Its records for 22–50 are ignored.
- Seti I, cols 22–50: `referee/S1b/final.json`.
- Seti I, cols 51–95 and captions V1–V19: `referee/S2b/final.json`.
- Shrine: `referee/T/final.json` and `alignment.md`. They give the direction, the framing and the alignment.
- `referee/S2/` is the superseded first pass of 51–95. It is kept for the record only and was not used.
- `readings/tut-A`, `readings/tut-B` are the two blind shrine readings behind T.

## Units

- **Chapter 1 (26 units, all Seti).** This follows S1 units 1–20 for cols 1–21 and S1b units 2–6 for cols 22–26.
  - Unit 21 joins S1 unit 21 (the col. 21 cartouche) to S1b unit 1 (col. 22, the night pouring of the beer).
  - Unit 11 keeps the "sn" at the top of col. 12, because it completes the last word of col. 11.
  - S1b's closing formula "ꞽn rmṯ nb ḏr hrw tpꞽ" stays its own unit (unit 26). It is where the referees end the episode.
- **Chapter 2 (34 units + V1–V19).**
  - Units 1–27 follow S1b units 7–33.
  - Units 28–33 follow S2b's units for cols 51–55.
  - Unit 34 is the shrine's own deity captions, W-09–W-18. They stand over the cow, have no Seti parallel and are TUT-primary by position.
  - Two boundaries differ from the S1b tables:
    - Unit 21/22 is cut at the lacuna in col. 40, after "ḫpr sḫt".
    - Unit 25/26 is cut at the first "ḫpr r ꜥt?" in col. 43. S1b's table ends unit 25 at "sꜣt Nwt" but starts unit 26 at "ḫpr r ꜥt?", which do not meet.
  - Where a sentence continues across a column top, the continuation stays with its sentence:
    - col. 31 top goes to unit 6;
    - col. 38 "wꞽ ḫpr …" goes to unit 13.
  - Captions:
    - V1 is TUT-primary (W-vig-1, secure).
    - V2 and V4 are TUT-primary by position (W-vig-2, W-vig-3). Referee T matches the two shrine ḥḥ captions to V2/V4 without settling which is which, so they are assigned in physical order.
    - The other captions are Seti.
- **Chapter 3 (15 units, all TUT).**
  - Units 1–10 group whole shrine columns by sense (S2b units). The Seti text is cut where the T alignment puts each shrine column boundary. Shrine columns are split only where the shrine's own text shows the break:
    - S-05 after "Nw";
    - W-21 before the final "ḏd.ꞽn".
  - The "ḏd.ꞽn" that opens Seti 62's Thoth sentence is expected at the unread foot of S-13. It is kept with W-21's unit in the Seti parallel.
  - Units 11–12 cover the first part of the S-right block (S-25–S-37). The block is aligned by position only, between W-19 (Seti 67 opening) and the S-top strip (Seti 91).
    - It is split by T's low-confidence anchors: S-27 foot "[ibis] pw" ~ Seti 71/72; S-28 "wnn=f" ~ Seti 74; S-34 jars + bird ~ the ba litany, 85–87.
    - Where 83/84 falls is set by proportion between the anchors and is not verified. This gives S-25–27 ↔ 67(rest)–72; S-28–32 ↔ 73–83; S-33–34 ↔ 84–87; S-35–37 ↔ 88–90.
  - Units 13–15 are the two-figure scene captions. They sit over Seti cols 75–83 on pl. XVIII, and no Seti caption was read for them. Each repeated caption is one unit: S-scene-1+4 and S-scene-2+5.
- **Chapter 4 (8 units).**
  - Units 1–2 are the rest of the S-right block (positional).
  - Units 3–5 are the S-top strip ↔ Seti 91–92 (secure). S-14 is illegible; it is included in unit 3, before the Seti 91 opening.
  - Units 6–8 are Seti 93–95, which are not on the photographed panels.

## Witness handling

- **Shrine lacunae are not filled word by word.** The referee alignment is at column-span level, and the recensions differ in wording and spelling. So the shrine's gaps stay gaps in `egy`, and the Seti text of the whole span is given in `parallel`. This includes all of Seti 67(rest)–90 for the positional units.
- **Fills** are used only where Lefébure's column is lost in the scan gutter. `egy` marks the place with ⟦F1⟧ and `fills` gives Naville's reading:
  - ch1:7 (col. 6);
  - ch2:10 (col. 35);
  - ch2:13 (col. 37).
- **Units read wholly from Naville** have `witness_primary` SETI-N: ch1:5–6, ch2:11–12, V8, V13.
- **Framing.**
  - W-01–W-08 are in the `framing` array of chapter 2, the west end with the vignette.
  - The foot of S-37 (nswt? <Nb-ḫprw-Rꜥ>) is in the `framing` array of chapter 4.
  - S-25's nswt nb tꜣ.wy <Nb-ḫprw-Rꜥ> stays as text, following T: it sits inside a speech.
- **Signs.**
  - Shrine units give exactly the unit's signs. S-05, W-21 and S-37 are split at the matching sign groups.
  - Seti units that use part of a column give the whole column's sign string (`signsScope: "whole-columns"`), because the referees did not align signs to words.
- **Confidence** is the minimum over the columns a unit reads from, primary and fills. Parallel columns are not counted.
- **Flag.** Col. 35's settled text begins "[rmṯ]‹w›". The bracket is the referee's and is kept as settled; it is worth a look at review.

## Validation (`scripts/validate.py`)

These checks run from the output files against the referee files:

- every Seti column 1–95 and caption V1–V19 is reproduced exactly once by its pieces (primary, fill or parallel);
- every shrine column (57 cow text, 1 illegible, 8 framing) is reproduced exactly once, with the S-37 foot as framing;
- n is continuous and refIds are well formed;
- fill markers match fills;
- confidence equals the minimum over its columns.

Result: 0 errors. The pieces are 121 primary, 3 fill and 51 parallel for Seti, and 60 primary and 9 framing for the shrine.
