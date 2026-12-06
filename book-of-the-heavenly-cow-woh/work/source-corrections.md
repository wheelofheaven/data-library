# Source corrections: book-of-the-heavenly-cow-woh

Authorized by the orchestrator (2026-12-05) and applied by the Editor (claude-opus-5-5) on 2026-12-05.

**Scope.** In the transliteration the readers sometimes wrote ḫr for the sign group T28+D21, which is ẖr ('under', with the Gardiner T28 phonogram ẖr). Where a unit's `signs` show T28 D21 for that word, ḫr was changed to ẖr and nothing else. The change is made in `egy` (or in the fill text for a fill) of `source-egy-*.json`, in the matching `setiCol` spans, and in the matching `text` and `witness.setiCol` spans of `chapter-*.json`. Each change is also logged in the source file's `corrections` array.

| # | Unit | Seti col. | Field | From | To | Count | Signs (evidence) |
|---|---|---|---|---|---|---|---|
| 1 | BHC-WOH-1:4 | 4 | egy | ḥnꜥ ḫr nṯr=ꞽ Nnw | ḥnꜥ ẖr nṯr=ꞽ Nnw | 1 | (N35 V28 D36) T28 D21 (R8 A40) |
| 2 | BHC-WOH-1:18 | 18 | egy | ꞽst ḫr ḥnwt | ꞽst ẖr ḥnwt | 1 | (G43 X1 S29 M17?) T28 D21 (B1 Z1 V28) |
| 3 | BHC-WOH-2:10 | 35 | fills[0].text | ⸮ḫr nbwt? | ⸮ẖr nbwt? | 1 | O1 D21 D54 T28? D21 V30? (fill, Naville 1876; T28 identified with doubt, the egy's own ⸮…? doubt mark kept) |
| 4 | BHC-WOH-2:14 | 38 | egy | ḥw? ḫr ‹?›k | ḥw? ẖr ‹?›k | 1 | G43 A2 T28 D21 *hookbar V31 |
| 5 | BHC-WOH-2:16 | 40 | egy | pw ḫr ‹?› | pw ẖr ‹?› | 1 | (G43 Q3) T28 D21 *hookbar |
| 6 | BHC-WOH-2:19 | 42 | egy | ‹?›w ḫr sꜣt Nwt | ‹?›w ẖr sꜣt Nwt | 1 | (G43 X1) T28 D21 (G39 X1) |
| 7 | BHC-WOH-2:19 | 42 | egy | kkw? ḫr ꞽm | kkw? ẖr ꞽm | 1 | (G43 N5 N5) (T28 D21) Z2 (G17 M17) |
| 8 | BHC-WOH-2:23 | 45 | egy | ꞽ ḫr ḥꜣt mnty | ꞽ ẖr ḥꜣt mnty | 2 | M17 (Z4 T28) D21 (F4 X1) … M17 Z4 T28 D21 (F4 X1), twice |
| 9 | BHC-WOH-2:24 | 46 | egy | ḫr ẖt ꞽt ꞽrw | ẖr ẖt ꞽt ꞽrw | 1 | [46] T28 D21 F32 (Z1 X1) |
| 10 | BHC-WOH-2:24 | 46 | egy | ḫr n m n sbꜣw | ẖr n m n sbꜣw | 1 | Z2 T28 D21 N35 G17 N35 |
| 11 | BHC-WOH-2:25 | 47 | egy | ꞽm=f ḫr ḥꜣt Šw | ꞽm=f ẖr ḥꜣt Šw | 1 | (G17 M17) I9 T28 D21 (F4 X1) |
| 12 | BHC-WOH-2:27 | 49 | egy | ‹?›t ḫr pꜣ | ‹?›t ẖr pꜣ | 1 | (Z4 X1) T28 D21 G40 G17 |

Total: 13 occurrences in 12 entries (chapter 1: 2; chapter 2: 11). The English already rendered every one of these as 'under' (or 'in front of' for ẖr ḥꜣt), so no English changed.

## Not changed (outside the authorization)

- ~~BHC-WOH-2:24, col. 46, 'ḫr m rd‹wy›=f'~~ (T28 without D21): left at first, then corrected after review; see below.
- **ḫr without T28 in the signs** (left alone as genuine ḫ readings or outside the rule): 2:1 'ḫpr ḫr trꞽ' (col. 26: `Aa1 D21`), 2:8 '[...]ḫr=n' (col. 33: `Aa1 D21` + fallen man, sḫr), 2:V10 'ḫr.t(?)=k' (`Aa1? D21 X1`).
- Chapters 3 and 4 already write ẖr for T28 groups; no change.

## Post-review corrections (2026-12-05)

Authorized by the orchestrator after the Reviewer's report (chapters-1-4-reviewer-report.md, §§1, 7). Applied by the Editor and logged in each source file's `corrections` array.

| # | Unit | Column | Field | From | To | Signs (evidence) |
|---|---|---|---|---|---|---|
| 13 | BHC-WOH-2:24 | Seti 46 | egy | ‹?› ḫr m rd‹wy›=f | ‹?› ẖr m rd‹wy›=f | (X1 N33 M17 N33 N33 N33) T28 G17 (D58 D56 I9): T28 without its D21 complement, still the phonogram ẖr |
| 14 | BHC-WOH-2:10 | Seti 35 | fills[0].text | [rmṯ]‹w› pr r | ‹w› pr r | [35] Z2 O1 D21 D54 …: the head of col. 35 shows the plural strokes Z2, which complete rmṯ at the foot of col. 34 (D21 V13 B1 A1); nothing is lost, so the referee's lacuna bracket around a restored rmṯ is removed |
| 15 | BHC-WOH-3:3 | shrine S-06 | egy | ḥn[ꜥ] ẖr.t | ḥn[...] ẖr.t | [S-06] 'sign after V28 N35 lost in crack; D36 (ꜥ of ḥnꜥ) expected from Seti col. 58 but not visible': the bracketed ꜥ was a restoration from the Seti recension |
| 16 | BHC-WOH-1:20 | Seti 21 | egy | rmṯ ꞽb? r ḏd.ꞽn | rmṯ ḥr? r ḏd.ꞽn | (F34? Z1) as settled; Lefébure 1886, the copy text, draws the face D2 (ḥr), Naville 1876 the heart-jar F34 (ꞽb); the unit's own variants entry says 'Lefébure stands' |

**Caveat (Reviewer §2).** A ḫr→ẖr change records the sign group T28(+D21); it does not decide the lexeme. In New Kingdom texts the group can also write ḫr (e.g. 1:18 *ꞽst ẖr ḥnwt*, where the English does not say 'under').

**Not done.** 3:1 writes *Ḏḥwtj* with j where the book otherwise uses LUT ꞽ (Reviewer §2). This is a notation fix outside the authorization, so it is left for the orchestrator.

## Effect on validation

`work/scripts/validate.py` now applies every source file's `corrections` array to the referee readings before comparing (a correction map). It checks that each `from` string occurs the logged number of times. Run on 2026-12-05: 0 errors (114 Seti columns, 66 shrine columns).
