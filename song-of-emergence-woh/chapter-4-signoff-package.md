# Song of Emergence, column IV — sign-off package

**Book:** `song-of-emergence-woh`, chapter 4
**Title:** Song of Emergence, Column IV — the months counted, the earth bore two children, and the scribe's colophon
**Status:** `awaiting-human` · **Version:** `1.0.0-rc1` · Provisional (book ruling 2026-12-14) · compiled 2026-12-19
**Copy text:** TLHdig Beta 0.4 (Zenodo 24373727, CC BY 4.0; Müller, Prechel, Rieken, Schwemer), edition-dependent and labelled; markup converted only (`work/scripts/parse_any.py`, `build_source3.py`). Paragraph numbers from the online edition's page for tablet A (numbers only).

**Text:** A iv 1′–35′, put together from five joined pieces (KUB 33.119, CHDS 6.157, KUB 33.120, KBo 52.10, KUB 48.97), with the scribe's colophon (iv 28′–35′); tablet B, KUB 36.1, left column: four remnants that TLHdig says cannot be placed.

The Hittitologist review and the photo check stay open, as for columns I–II. No Hittite dictionary was reachable; meanings rest on TLHdig's lemma glosses and the Translator's and Editor's knowledge, and every note says which.

## Summary

| | |
|---|---|
| Lines | 39: 35 on tablet A (4 segments, § 26⁗–29⁗), 4 on tablet B |
| Lines resting partly on the edition's restorations | 26 |
| Column line numbers | TLHdig's column numbering for joined lines; iv 35′ derived from position (= KUB 33.120 iv 26′), flagged |
| Overlay glossary | v1.3.0 (with chapters 3–4) — 26 entries: 15 direct, 11 inferred, 0 speculative |
| Central glossary | unchanged (pinned 6.5.0) |
| Reviewer, lines | 27 approve, 9 revise (applied), 3 flag-for-human (ruled below) |
| Reviewer, glossary | 15 approve, 1 flag-for-human, 1 revise (revisions applied; flags ruled below) |
| Lens leakage | 0 flags |
| Transliteration | every line re-rendered from the XML by the Reviewer: all match |

## Founder rulings 2026-12-19

1. Months as ordinals ("the sixth month"), as at i 45
2. Colophon: "The first tablet of the song GÁxÈ.A; not finished" (name as written; "Song of Emergence" is the modern scholarly name)
3. Scribal names as written: 10-tashu, KAL-SUM (Ziti is TLHdig's own reading of {m}LÚ)
4. Bracket rule extended to every enclitic chain (no column IV line changes)

Every reviewer flag-for-human is covered by these rulings:

- EMRG-WOH-IV:28p: Transliteration and parse verified: <gap c="Kolophon"/> stands at the head of the line, before DUB, as the note says; DUB 'Tontafel'; 1 'ein'; ŠA 'des/der'; SÌR mrp5/6 'Lied' (also 'Sänger', 'Sängerin', 'singen'); GÁxÈ.A…
- EMRG-WOH-IV:29p: ŠU: mrp1 'Hand'. {m}aš-ḫa-⸢pa⸣-la: mrp Ašḫapala PNm, so 'Ashhapala' by the house convention. DUMU: 'Kind', with 'son' derived from {m}; the derivation is stated. {m.⸢D}10⸣-ta-aš-šu is ???; '10-tashu' keeps the logogram a…
- EMRG-WOH-IV:30p: DUMU.DUMU-ŠU: mrp 'Enkel', so 'grandson'. Š[Á]: mrp ŠA, a one-sign word partly restored, so '[of]'. ⸢{m⸣.D}KAL-SUM has no mrp, so 'KAL-SUM' is kept. The bracket and sense are correct. Flagged for F3 only. The Kuruntapiya…

## Open after release

Hittitologist review (ranked list in the editor report); photo check against the Mainz Fotoarchiv; words left in Hittite.

## Editor escalation report

# Chapter 4 Editor Report

Song of Emergence (CTH 344, "Kingship in Heaven"), column IV of tablet A with the scribe's colophon (A iv 1′–35′, on KUB 33.119, CHDS 6.157, KUB 33.120, KBo 52.10 and KUB 48.97), and the four remnants of tablet B's left column (KUB 36.1).
Editor pass: 2026-12-19, claude-opus-5-5 (editor).

- Chapter: `chapter-4.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0` (read-only, grepped only). Overlay `1.1.0` → `1.2.0`.
- Editorial questions: 32 of 32 resolved. Each is folded into an overlay entry, recorded as a decision below, or escalated as a founder item. The array is now empty.
- Source sync: every source-carried field is copied from the rebuilt `source-hit-4.json` (both rebuilds):
  - `flags` (iv 6′–8′ now say TLHdig's `<space/>` is a gap-width estimate; iv 28′, 35′ and B L2′, L4′, L9′ carry TLHdig's gap notes);
  - `restored` / `restorations` (iv 7′ `restored: false`; "(space)" gone from iv 7′ and 8′);
  - `alignment` and `editionLines` for B (now `[]`), the B segment label, and the new `tlhdigClauseIds` on every line.
  - No transliteration, cuneiform or witness field differs from the source.
- Notes: `notes.official` is written on all 39 lines; `commentary` stays empty, as in columns I and II.
  - Every restored line has a *Tablet.* paragraph.
  - Wherever a sense rests on the Translator's or Editor's knowledge and not on TLHdig, the note ends with a *For the Hittitologist.* paragraph.
  - The iv 6′–8′ notes no longer speak of uninscribed surface. The B notes no longer place the left column beside A's colophon. They quote TLHdig's gap note: the column "cannot be placed in the rest of the text".
- English changed on 5 lines (iv 19′, 25′, 26′, 28′, 33′). See "English changes".
- Segment labels are rewritten as sense labels from the English. The B label is the source's. They are **not** copied into `source-hit-4.json`, because the orchestrator's build owns that file now. Copy them if the chapter 2 practice should hold.
- Status cannot go past `editor-review` until the Hittitologist review is done (founder ruling 2026-12-14).

## Speculative entries requiring sign-off

None.
No overlay entry carries the Wheel of Heaven lens, and none is `speculative`.
The earth's crying out (iv 16′–17′), the births (iv 18′, 21′: *ḫaš-*, TLHdig 'zeugen') and the month count (iv 6′, 13′–16′) are translated as the tablet gives them, with TLHdig's glosses.
Nothing is added about who the two children are or what the months count.
No Elohim, extraterrestrial, technology or genetic vocabulary is used in the English, the notes, the labels or the glossary.

---

## Founder items

### F1. Month counts and DUB 1.KAM: ordinals or numerals (Q01, Q22)

**Entries:** `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (extended); `colophon-formula-and-scribal-names-song-of-emergence` (new).

**Source:** ITU 6.KAM (iv 6′); ITU 1.KAM … ITU 10.KAM (iv 13′–16′); DUB 1.KAM (iv 28′).

**Issue:** The brief asks for the months to be rendered plainly and for the choice to be raised. ITU n.KAM can be read as an ordinal ('the sixth month') or as a numeral ('month 6').

**Options considered:**
- **A (applied provisionally):** ordinals, as at i 45 ('the seventh(?) month', signed off). DUB 1.KAM follows the same rule: 'The first tablet'. The draft's 'Tablet one' is changed so that the same written form gets the same English.
- **B:** plain numerals ('month 1, month 2 …'; 'Tablet 1').
- **C:** ordinals for the months, 'Tablet one' for the colophon.

**Why escalating:** The founder asked for the choice to be raised. It also affects a signed-off line (i 45).
**Recommendation:** A. Option B would make i 45 inconsistent. Whether 1.KAM here is ordinal or cardinal goes on the Hittitologist's list (item 3).

### F2. The name of the song in the colophon (Q21)

**Entry:** `colophon-formula-and-scribal-names-song-of-emergence` (new, `inferred`).

**Source:** DUB 1.KAM ŠÁ SÌR GÁxÈ.A ⸢NU TIL⸣ (iv 28′).

**Issue:** TLHdig lists 'Lied' (song) among its candidates for SÌR, but it does not analyse GÁxÈ.A. The draft printed 'the Song of Emergence(?)', the book's published title. It took the reading of GÁxÈ.A from memory and attributed it to Corti, SMEA 49, 2007. That attribution cannot be traced: TLHdig cites Corti only at iv 18′ (note 40), on nu-u[š…].

**Options considered:**
- **A (applied provisionally):** 'The first tablet of the song GÁxÈ.A; not finished.' The logogram is kept, as A.GILIM and KA.ZAL were in column II.
- **B:** 'the Song of Emergence(?)', with the reading marked unverified.
- **C:** 'the Song of Going Forth(?)'.

**Why escalating:** The book's title rests on this reading. Option A makes the colophon not say the title.
**Recommendation:** Keep A until the Hittitologist confirms a reading of GÁxÈ.A from a source the project can cite, then switch to B without the (?).
The note at iv 28′ marks the Corti attribution as "from memory and unverified". The founder may also want the book's title note (`_meta.json`) to say where the title comes from. I have not changed it.

### F3. Printing the logographic scribal names (Q25, Q26, Q27)

**Entries:** `colophon-formula-and-scribal-names-song-of-emergence` (new); `hittite-and-hurrian-names-romanisation-song-of-emergence` (extended).

**Source:** {m.⸢D}10⸣-ta-aš-šu (iv 29′, the father); ⸢{m⸣.D}KAL-SUM (iv 30′, the grandfather); {m}LÚ (iv 32′, 35′, the teacher).

**Issue:** TLHdig reads {m}LÚ as *Ziti*. It gives no reading for the other two names.

**Options considered:**
- **A (applied provisionally):** Ziti (TLHdig's reading); '10-tashu' and 'KAL-SUM' (logograms kept, determinatives dropped, šš → sh).
- **B:** Hittite readings from the Translator's memory (Tarhuntashu, Kuruntapiya). These are unchecked.
- **C:** logograms for all three (LÚ too).

**Why escalating:** How the scribe's family is printed is the founder's call. The brief named it as one.
**Recommendation:** A. It reads a name only where TLHdig gives a reading. B is ruled out by the traceability rule. C would ignore a reading the edition does give.

---

## Decisions recorded (not escalated; for confirmation at sign-off)

- **Q03, one-sign words and elements.** These follow from the chapter 2 wording, so no new rule is made.
  - The exception for "a partly restored last sign" applies to a *preserved word*. A word of one sign that is partly restored has no preserved part, so it is bracketed, as the [Ninlil] rule does for a logogram inside one sign: [month] (iv 6′, 14′, 15′), [of] (iv 30′), [not(?)] (B 9′).
  - In written groups, the founder's na-aš ruling brackets only the restored element:
    - [and(?)] (iv 17′, the connective's sign is partly restored);
    - [them(?)] (iv 18′, -u[š]);
    - [his(?)] (iv 19′, -[Š]U).
  - At iv 23′, n[a-] keeps 'and' unbracketed. The *n* of the connective is preserved, and the restored *a* belongs to the lost enclitic.
  - The `translation.bracketConvention` now uses the chapter 2 wording, plus this application. The draft's own phrase "a word of two or more signs" is dropped.
- **Q04.** '[messenger]' (iv 23′). MU carries the stem's *m*, so it is not a restored ending, and the within-word rule applies.
- **Q05.** '[(he) keeps …-ing]' (iv 2′). The person rests on the restored ending, so the whole verb is bracketed.
- **Q06.** TLHdig's `<space/>` inside a break is printed '[…]'. Per the rebuilt source, it is TLHdig's estimate of the gap's width at the join, not uninscribed surface and not a restoration. The notes on iv 6′–8′ now say so.
- **Q07.** IŠTU '[from]', as at ii 40. 'with' is given in the note and on the Hittitologist's list.
- **Q08.** šaka[n](?)-…, LÚ-na-[…], nannai[t](?) and I-PA-AN-TU are kept in transliteration (TLHdig gives no analysis).
  - The note on iv 7′ says that column I writes LÚ-na-tar (i 25–29). It does not adopt that reading.
- **Q09.** '[… wisdom] (he) took to his soul'. ZI is 'soul', as at ii 48. *dāš* is 'took'; TLHdig's *ta=aš* is in the note.
- **Q10.** 'the Abzu', after TLHdig's geographical name *apzuw=a-*. The central lower-case 'abzu' entry is scoped to Sumerian and is not applied.
- **Q11.** '[knows]', with the present kept.
- **Q12.** '(began) to cry out(?)' / 'kept crying out'. Supplying '(began)' for a lone supine follows the tense entry. The (?) marks the form TLHdig does not analyse.
- **Q13.** 'bore' for *ḫaš-*, which TLHdig glosses 'zeugen'. English 'beget' is said of a father, and the subject is the earth. Nothing is added. The point is on the Hittitologist's list (item 2).
- **Q14.** 'and [them(?)]' follows TLHdig's text. Corti's readings are given from TLHdig note 40.
- **Q15. Changed.** The draft had 'on [his(?)] throne'. TLHdig does not analyse GU.ZA, and no GU.ZA gloss exists in the TLHdig files of this text, so the English now keeps the logogram: 'on [his(?)] GU.ZA'. 'Throne' goes to the Hittitologist.
- **Q16.** 'a pleasant word' (TLHdig 'angenehm', 'Wort; Sache').
- **Q17.** 'mouth(?)' for ⸢KAxU(?)⸣-da. This keeps the column I sense with (?), and the complement -da is named in the note.
- **Q18.** '[gave] gifts', with 'rewarded' in the note.
- **Q19. Changed.** The draft had 'a shirt(?)'. TLHdig glosses GÚ.È.A 'Gewand', so the English is now 'a garment'. The note says the two garments are written with different logograms. 'Shirt' goes to the Hittitologist.
- **Q20.** 'of silver … in [their] midst'. The draft's note was wrong on two points, and both are corrected:
  - TLHdig does list 'Silber' for KÙ.BABBAR;
  - TLHdig does list *ištarniya-* + -*šmi* 3rd plural.
- **Q23.** 'Hand of' (TLHdig ŠU 'Hand').
- **Q24.** 'son' in the filiation only. TLHdig has DUMU 'Kind'; 'son' is derived from the male determinative {m} on Ashhapala's name. 'Children' stays in the narrative.
- **Q28.** 'pupil' for GÁB.ZU.ZU (TLHdig 'Ausgebildeter', one trained by Ziti).
- **Q29. Changed.** 'was worn away' became 'was crushed away' (TLHdig *ḫarra-* 'zerstoßen' + *arḫa* 'weg'). 'Worn' is not TLHdig's.
- **Q30.** 'and I, Ashhapala,' / 'wrote it before Ziti.' The pronoun moves to the verb's line under the tense entry.
- **Q31.** B's left column stays a segment of its own, after A's colophon. Its notes now follow TLHdig's gap note that it cannot be placed. TLHdig's clause ids 293–296 are kept in `tlhdigClauseIds` only. The Translator's reasoning about tablet layout is dropped from the notes.
- **Q32.** 'lord(?) of wisdom' at iv 10′, where the ending is marked (?), and 'lord of wisdom' at iv 12′.
- **Iv 26′. Changed.** 'to the [messenger]'. In A-N[A], only part of the last sign is restored, as in IŠ-T[U] at ii 40, so 'to' is not bracketed.

## Segment labels (chapter-4.json only)

| Segment | § | Lines | Label |
|---|---|---|---|
| iv-p26 | § 26⁗ | iv 1′–5′ | The wagon; from the wagon (column IV opens in a break) |
| iv-p27 | § 27⁗ | iv 6′–16′ | The sixth month went (by); the wagon; wisdom to his soul; Ea, lord of wisdom; set off(?) for the Abzu; keeps counting: the months went (by), and the tenth month arrived; the earth began to cry out(?) |
| iv-p28 | § 28⁗ | iv 17′–27′ | The earth kept crying out and bore the children; the messenger went; a pleasant word; the earth bore two children; Ea heard the words; the king gave gifts, a garment; silver to the messenger |
| iv-p29 | § 29⁗ | iv 28′–35′ | The colophon: the first tablet of the song GÁxÈ.A, not finished; hand of Ashhapala, son of 10-tashu, pupil of Ziti; this tablet was crushed away, and Ashhapala wrote it before Ziti |
| iv-B | — | B L1′–L9′ | Tablet B (KUB 36.1), left column: four line remnants (TLHdig: not placeable in the text) — the source's label |

The draft's iv-p27 label said that Ea sets off for the Abzu. The English does not name the subject of iv 11′, so the new label does not either.

## Citations

- **TLHdig note 40** (Corti, SMEA 49, 2007, 112, on nu-u[š…]) is the only scholarly work cited in the notes, at iv 18′.
- **Removed / marked unverified:** the Corti 2007 attribution for the reading of GÁxÈ.A (iv 28′). It is now marked "from memory and unverified".
- **Marked as Translator's or Editor's knowledge, unchecked:**
  - *šakan* (iv 3′);
  - LÚ-*na-* (iv 7′);
  - *-iya* on x-u-i-ia (iv 8′);
  - ZI 'mind' (iv 9′);
  - one verb in ú-i-ú-e-iš- / ú-i-ú-i-iš- (iv 16′);
  - *ḫaš-* used of both parents (iv 18′);
  - GU.ZA 'chair, throne' (iv 19′);
  - *nanna-* (iv 20′);
  - 'shirt' (iv 25′);
  - Tarhuntashu and Kuruntapiya (iv 29′, 30′);
  - the ending of B *-šit* (B 4′).
- **Lexical aid checked against the copy-text file.** The draft said TLHdig offered only wrong lemmas in five places. In four of them TLHdig also lists the fitting candidate:
  - '10 zehn' (iv 15′);
  - 'Silber' (iv 26′);
  - 'Lied' (iv 28′);
  - *anda* 'darin / in' (iv 25′).
  - The notes and `textual_note`s are corrected. The `translatorNote` is kept as the Translator's record, and `editorNote` records the correction.
- **Whole deposit searched** for glosses of untranslated words. The deposit holds only `KBo 52.10+.xml` and `KUB 36.1.xml`. Nothing was found for GU.ZA, GÁxÈ.A, I-PA-AN-TU, *nannai-*, *šakan* or KAxU. INIM 'Wort' is found at another line of tablet A.

---

## Unresolved editorial questions

None are left open in the chapter. Everything that needs a Hittite dictionary is on the list below.

### Lines that most need the Hittitologist

In order of weight:

1. **iv 28′:** the reading of SÌR GÁxÈ.A, and so the book's title (F2). Also whether Corti 2007 is the source of the reading.
2. **iv 18′, 21′:** *ḫaš-* 'bore' or 'begot' (TLHdig 'zeugen'; also *ḫeš-* 'open'). Also '(it)' = the earth as subject at iv 18′, and nu-u[š…] (TLHdig against Corti, note 40).
3. **iv 6′, 13′–16′, 28′:** ITU n.KAM and DUB 1.KAM, ordinal or cardinal (F1). Also *pait* 'went (by)', *ti[yat]* 'arrived', and the case of ITU 10.KAM-*aš*.
4. **iv 16′–17′:** whether ú-i-ú-e-iš-ke-u-an and ú-i-ú-i-iš-ke-et are one verb, and how it relates to *weškewan* at ii 54 (also 'cry out(?)'). Also the supplied '(began)'.
5. **iv 29′–32′, 35′:** the names {m.D}10-*taššu*, {m.D}KAL-SUM, {m}LÚ = Ziti and Waršiya (F3). Also GÁB.ZU.ZU 'pupil'.
6. **iv 33′:** *arḫa ḫarran ēšta* said of a tablet; and which tablet 'this tablet' is.
7. **iv 19′:** GU.ZA (kept); *malāe-* 'approved'; {d}É(?)-A(?).
8. **iv 10′, 12′, 22′:** {d}A.A as Ea (the chapter 2 founder ruling, extended by the brief). Also the title *ḫattannaš* EN-*aš*.
9. **iv 11′:** *apzuwa-* 'the Abzu' and *iyanniš* 'set off(?)'.
10. **iv 23′:** ⸢KAxU(?)⸣-*da katta*; ṬE₄-[MU]; n[a-.
11. **iv 24′–27′:**
    - NÍG.BA *piyanaet*, 'gave' or 'rewarded';
    - GÚ.È.A, and -*aš-ši* after it;
    - *anda*;
    - I-PA-AN-TU;
    - KÙ.BABBAR-*aš*;
    - *ištarni*[*šmi*], 'their' or 'your';
    - *ḫulaliya-* 'wraps(?)'.
12. **iv 9′:** *dāš* or *ta=aš*; ZI 'soul' or 'mind'.
13. **iv 2′, 5′, 10′:** the stem-lost verbs -*nuškezzi*, -*našḫanda* and -*ši(?)-x-iaet*.
14. **iv 3′, 7′, 8′:** *šakan-*; LÚ-*na-*; {URU}x and x-*u-i-ia*; EGIR-*pa*, 'back' or 'again'.
15. **iv 20′:** *nannait*; *uttar* 'word' or 'matter'.
16. **iv 4′:** IŠTU, 'from' or 'with'.
17. **B left column:** the remnants (*-šit*, UL) and TLHdig's statement that they cannot be placed.

### For the orchestrator (source file, not changed by the Editor)

- **iv 28′.** TLHdig's `<gap c="Kolophon"/>` stands at the head of the line, before DUB. The source flag says "gap note after this line". The chapter note says "at the head of this line"; the flag is kept as given.
- **Clause ids.** The source says B's left-column ids 293–296 "only continue the count after A's". In TLHdig's own data, B's right-column ids 216–234 equal A's `nr` values for the parallel A iii 24′–37′ lines (e.g. B r. 1′ id 216 = A iii 24′ nr 216), and A's `nr` 293–296 are iv 31′–34′. The ids may therefore be in A's `nr` series rather than its `id` series.
  - TLHdig's gap note ("not placeable") settles the placement either way, and the notes now follow it.
  - The wording of `alignment` may need a check.

---

## Resolution map (Q → entry)

| Questions | Entry |
|---|---|
| Q01 (F1), Q17 | `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (extended) |
| Q02, Q07, Q09, Q11, Q12, Q13, Q15, Q16, Q18, Q19, Q20 | `wagon-births-messenger-and-gifts-vocabulary-song-of-emergence` (new, `inferred`) |
| Q03, Q04, Q05, Q06 | `restoration-notation-single-witness-song-of-emergence` (extended) |
| Q08, Q15, Q21 | `cruxes-kept-visible-song-of-emergence` (extended) |
| Q10, Q25, Q26, Q27 | `hittite-and-hurrian-names-romanisation-song-of-emergence` (extended; Q25–Q27 escalated as F3) |
| Q12, Q30 | `line-tense-and-aspect-rendering-song-of-emergence` (extended) |
| Q14 | `tlhdig-readings-against-older-editions-song-of-emergence` (extended) |
| Q21 (F2), Q22 (F1), Q23, Q24, Q25, Q26, Q27 (F3), Q28, Q29, Q30 | `colophon-formula-and-scribal-names-song-of-emergence` (new, `inferred`) |
| Q24 | `eating-stone-and-offering-vocabulary-song-of-emergence` ('children' in the narrative) |
| Q31 | notation entry and the B notes (TLHdig gap note); no lexical entry |
| Q32 | `gifts-and-greeting-vocabulary-song-of-emergence` (extended) |

---

## Glossary changes for review

### Central glossary

- No change. Version 6.5.0 is pinned and was read-only.

### Per-translation overlay (1.1.0 → 1.2.0)

New entries:
- Added: `wagon-births-messenger-and-gifts-vocabulary-song-of-emergence` (claim_type: `inferred`). Column IV narrative vocabulary; 21 refIds.
- Added: `colophon-formula-and-scribal-names-song-of-emergence` (claim_type: `inferred`). Colophon formula and names; iv 28′–35′.

Modified. Each gets a "Column IV" sentence in `wohChoice` and `rationale`, plus column IV `appliesTo`. No column I or II decision and no claim type changed:
- `restoration-notation-single-witness-song-of-emergence`: one-sign words and elements, n[a-, A-N[A, ṬE₄-[MU], and gap-width `<space/>`. `source` also names column IV and tablet B's left column. 39 refIds.
- `hittite-and-hurrian-names-romanisation-song-of-emergence`: the Abzu, Ashhapala, Warshiya, Ziti; 10-tashu and KAL-SUM kept.
- `ea-a-a-logogram-song-of-emergence`: iv 10′, 12′, 22′ ({d}A.A), iv 19′ ({d}É-A 'Ea(?)').
- `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence`: month ordinals, *tiya-*, *kappuiške-*, KAxU 'mouth(?)'.
- `line-tense-and-aspect-rendering-song-of-emergence`: presents kept, '(began)', the moved 'it', IŠṬUR with 'I', no quotation marks.
- `cruxes-kept-visible-song-of-emergence`: the column IV untranslated words, kept logograms and (?) senses.
- `tlhdig-readings-against-older-editions-song-of-emergence`: iv 18′ (note 40).

`wohChoice` sentence and `appliesTo` only:
- `gifts-and-greeting-vocabulary-song-of-emergence` (iv 9′, 10′, 12′, 16′, 17′, 21′);
- `battle-flight-and-dark-earth-vocabulary-song-of-emergence` (iv 11′);
- `kingship-in-heaven-and-court-vocabulary-song-of-emergence` (iv 24′);
- `coming-out-good-place-and-births-vocabulary-song-of-emergence` (iv 24′);
- `eating-stone-and-offering-vocabulary-song-of-emergence` (iv 18′, 21′).

`appliesTo` only:
- `lexical-basis-pending-hittitologist-review-song-of-emergence` (39);
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (39);
- `dingir-prefix-prose-drop-convention` (iv 10′, 12′, 19′, 22′, 29′, 30′).

Not applied: `storm-god-im-logogram-song-of-emergence`. The 10 in the personal name 10-tashu is not the god.

Totals: 22 entries (15 `direct`, 7 `inferred`, 0 `speculative`).
The version is bumped minor, as the brief instructed. The modifications are additive.
Every `glossaryRef` in chapter 4 resolves, and each line's refs equal the entries whose `appliesTo` contains it. The chapter 1 and chapter 2 refs still resolve.
The chapter 3 Editor's `work/overlay-proposals-ch3.json` was not touched.

### English changes

| Line | Before | After | Entry |
|---|---|---|---|
| iv 19′ | on [his(?)] throne (he) approved. Ea(?) […] | on [his(?)] GU.ZA (he) approved. Ea(?) […] | wagon-births; cruxes |
| iv 25′ | a shirt(?) on his breast [in] | a garment on his breast [in] | wagon-births |
| iv 26′ | an I-PA-AN-TU of silver [to the messenger] in [their] midst | an I-PA-AN-TU of silver to the [messenger] in [their] midst | notation |
| iv 28′ | Tablet one of the Song of Emergence(?); not finished. | The first tablet of the song GÁxÈ.A; not finished. | colophon (F1, F2) |
| iv 33′ | was worn away, | was crushed away, | colophon |

All other English is the Translator's.

## Revisions applied after review

Editor, 2026-12-19, applying `translation.reviewerReport` (Reviewer, 2026-12-19: 27 approve, 9 revise, 3 flag-for-human; glossary 15 approve, 1 revise, 1 flag-for-human).
Status stays `awaiting-human`, the version stays `1.0.0-rc1`, the overlay stays at `1.2.0` (unreleased), and `translation.reviewerReport` is untouched.
The same changes are recorded in `translation.revisionsAfterReview`.
Where the sections above say that TLHdig's `<space/>` stands "at the join" (source sync, Q06), this section supersedes them.

The founder items are unchanged and open for the sign-off: F1 (iv 28′ ordinal; months), F2 (iv 28′ name of the song), F3 (iv 29′ 10-tashu, iv 30′ KAL-SUM).

### Source re-sync

Re-synced from the rebuilt `source-hit-4.json`: `flags` on iv 6′–8′ (no join position), `alignment` on B L1′, L2′, L4′, L9′. All source-carried fields now equal the source.

### Lines

1. **iv 6′, 7′, 8′ (notes only).** The claim that the `<space/>` stands where the pieces join is dropped. TLHdig gives no join position, and line 9′, also on €2+6, has no space. The notes now say: TLHdig's estimate of the width of the lost stretch; not uninscribed surface and not a restoration; the line stands on two joined pieces, and TLHdig does not say whether the gap lies at the join.
2. **iv 11′.** English: 'set off(?) (for) the Abzu'. The case is unmarked, so the supplied direction is now in parentheses, as '(In)' at iv 16′. Note, `textual_note` and the iv-p27 label follow.
3. **iv 14′ (note only).** The lost numeral at the end of iv 13′ is now inferred from the sequence (1, 2, …, 4), and the note says the edition restores nothing there.
4. **iv 15′ (note only).** The nominative reading of ITU 10.KAM-*aš* is marked as the Editor's analysis. TLHdig's only numeral parse (mrp7 '10 zehn') takes -*aš* as the enclitic pronoun. The English is unaffected; the case is added to the Hittitologist's paragraph.
5. **iv 22′ (note only).** INIM 'Wort' is TLHdig's gloss (iii 68″); only *uddār* for INIM.ḪI.A-*ar* is the Translator's knowledge.
6. **B L1′ (note only).** TLHdig's gap note is quoted verbatim: 'Es folgt die linke Kolumne von Exemplar B, die sich nicht in den restlichen Text einordnen lässt.' The clause-id statement is neutral: the ids 293–296 follow A's last id (292) and coincide with A's clause numbers for iv 31′–34′, and they are not taken as a placement.
7. **B L9′.** English: '[not(?)]'. UL is not stem-lost, and the chapter prints no separate '[…]' for a break opening before a word whose first sign is restored (iv 3′, 4′, 8′).

English changed in this revision on 2 lines: iv 11′, B L9′.
English is now changed by the Editor on 7 lines in total: iv 11′, 19′, 25′, 26′, 28′, 33′, B L9′.

### Glossary (overlay, version unchanged at 1.2.0)

- Modified: `restoration-notation-single-witness-song-of-emergence`. The column IV sentence now says 'estimate of the width of the lost stretch (TLHdig does not say whether it lies at the join of the pieces)' instead of 'at a join'. The claim type is unchanged (`direct`).
- `colophon-formula-and-scribal-names-song-of-emergence` (flag-for-human) is unchanged; it carries F1–F3.
- `work/overlay-proposals-ch3.json` was not touched.

### For the orchestrator

- The rebuilt `alignment` on the four B lines still quotes TLHdig's gap note reordered ('lässt sich nicht in den restlichen Text einordnen'). The Reviewer asked for the original word order (B L1′). The chapter note now quotes it verbatim; the source field is synced as given.
- The iv 28′ flag still says 'Kolophon' stands "after this line". The Reviewer confirms it stands at the head of the line.

## Founder rulings 2026-12-19 (recorded after review)

Recorded in `translation.founderRulings` and `translation.revisionsAfterReview.founderConfirmations`. Status stays `awaiting-human`, version `1.0.0-rc1`. Only `chapter-4.json` and this report were touched; the overlay now belongs to the chapter 3 Editor (1.3.0 merge) and was not edited.

- **F1 confirmed.** Ordinals for ITU n.KAM and DUB 1.KAM ('The first tablet'). No English change; iv 28′ note cites the ruling.
- **F2 confirmed.** iv 28′ 'The first tablet of the song GÁxÈ.A; not finished.' The name is printed as written. The note now says that 'Song of Emergence', the book's title, is the modern scholarly name for the composition, and that a reading of GÁxÈ.A is for the Hittitologist. No English change.
- **F3 confirmed.** 10-tashu (iv 29′) and KAL-SUM (iv 30′) printed as written. The notes give Tarḫuntaššu and Kuruntapiya only as unverified possible readings; iv 29′ adds that TLHdig reads 10 as Tarḫunt- in the place name Tarḫuntašša among its parses at iv 15′–16′. No English change.
- **Bracket rule extended (chapter 3 ruling).** The founder's wording replaces the within-word and group sentences in `translation.bracketConvention`. Column IV was checked against it: no group in column IV has a restored enclitic -*a* (iv 12′ {d}A.A-*aš-ša* is fully preserved), and the restored elements already bracketed ([and(?)] iv 17′, [them(?)] iv 18′, [his(?)] iv 19′, [their] iv 26′) and the unbracketed partial last signs (iv 5′, 22′, 26′ A-N[A]) conform. **No line changes.**

English lines changed by these rulings: none.


## Reviewer report (summary)

Independent re-parse of all 39 lines (A iv 1′–35′ and B left column 1′, 2′, 4′, 9′) against the TLHdig Beta 0.4 XML (KBo 52.10+.xml lines 'Rs. IV'; KUB 36.1.xml 'lk. Kol.'). The Reviewer used their own renderer (del_in/fin → [ ], laes_in/fin → ⸢ ⸣, <d> → { }, corr → (?)/(!), <space/> kept) and read every mrp field. All of this was done before the escalation report was read. TRANSLITERATIONS: 39/39 match the XML. The only difference is the codepoint of the omission marks (〈 〉 → < >) at iv 31′ and 34′, which is by design. 'text' = 'translit' throughout. Every source-carried field in chapter-4.json equals source-hit-4.json. VERDICTS: 27 approve, 9 revise (iv 6′, 7′, 8′, 11′, 14′, 15′, 22′; B 1′, 9′), 3 flag-for-human (iv 28′, 29′, 30′ = founder items F1/F2/F3). The revises concern notes and notation consistency. No English sense is rejected, and on only two lines would the English change: iv 11′ 'for' → '(for)', B 9′ drop '[…]'. CHECKS ASKED FOR: Month counts are correct line by line (6 | 1, 2, ?(?) | 4, 5, 6, 7 | 8, 9, 10 arrived | 10). Ordinals follow the signed i 45. The iv 14′ note states the lost third month as fact and should hedge it. The earth giving birth (iv 16′–21′) is rendered word for word ('(it) bore the children', 'The earth bore two children'), with 'bore' openly a construal of TLHdig's 'zeugen', and nothing added about the children. The colophon is verified sign by sign. Its names are Ashhapala (TLHdig PN), Warshiya, Ziti (TLHdig's reading of {m}LÚ), and 10-tashu and KAL-SUM kept as logograms (F3). The 'Kolophon' gap stands at the head of iv 28′. The brackets at iv 6′–8′ are correct; the <space/> is printed '[…]' and described as a gap-width estimate. But 'it stands where the pieces join' is not in TLHdig (also in the source flag and the notation entry). At iv 26′ the brackets are correct: 'to' unbracketed (N[A, partial last sign), '[messenger]' (Ṭ]E₄, partial first sign), 'in [their] midst' (restored suffix only, as at the signed ii 8 '[its]' and i 28 '[your]'). B REMNANTS: they are not placed anywhere. The segment label and every note follow TLHdig's 'not placeable' gap note. The B 1′ note quotes that note out of order, and its gloss on the clause ids is one-sided. GLOSSARY: 15 approve, 1 revise (notation: 'at a join'), 1 flag-for-human (colophon entry, F1–F3). No speculative entry, and no claim type needs changing. LENS LEAKAGE: none (regex scan and line-by-line reading of the English, notes, textual notes, labels, title and both new glossary entries). REFERENCES ACTUALLY OPENED: the two TLHdig XML files, source-hit-4.json, the 1.1.0 and 1.2.0 overlays, a grep of central glossary 6.5.0, chapter-1.json and chapter-2.json (precedents), and, after the verdicts, chapter-4-editor-report.md. No Hittite dictionary or grammar was available or opened. No meaning in this report rests on the Reviewer's memory, except where a reasoning says 'from memory'.

## Sign-off

Signed off by zarazinsfuss on 2026-12-19 ("sign off ok"), Provisional tier. Chapter set to stable 1.0.0.
