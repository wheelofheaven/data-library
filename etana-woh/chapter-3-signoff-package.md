# Etana (etana-woh), chapter 3: sign-off package

Status **awaiting-human**, version 1.0.0-rc1, tier Provisional. Title: Etana, the Middle Assyrian tablets — the eagle in the pit, Etana's dreams, and a broken fragment of the flight.
Witnesses: the three Middle Assyrian tablets VAT 10291, Ist A 142 and VAT 10137 (Oracc X000003–X000005). Transliteration: J. Novotny, Oracc cams/etana (CC0), unchanged. No public-domain image exists (Ebeling 1941 not reachable), so all 99 lines are labelled "unchecked-no-image" (founder ruling R3-D2).

One round with chapter 4 (founder ruling R3-D4): the decision list below is shared by both packages.

| | |
|---|---|
| Lines | 99 in 6 segments |
| Lines with notes | 99 |
| Copy check | 99 unchecked-no-image (ruling R3-D2) |
| Reviewer verdicts | 93 approve, 6 revise (5 notes, 1 English: r 7′ "He has filled(?)"; all applied), 0 flag |
| Overlay glossary | 19 entries ({'direct': 14, 'inferred': 5}), version 1.4.0 |
| Lens leakage / cross-version fills | none |

## Items requiring decision (chapters 3 and 4, one round)

Chapter 3:
1. **The [word] fill mark**, first used in this book: English supplied by VAT 10137 col. i′ into Ist A 142 rev. v is bracketed as a whole word (v 10′ "[You will take]", v 13′ "[Etana]", v 14′ "[to the eagle]", v 15′ "[My friend]", v 16′ "[In my dream]", v 18′ "[In]"). Recommended: confirm.
2. **"From sunrise"** at VAT 10291 r 2′: *ṣīt šamši* is a fixed phrase, so the "{d}UTU = Shamash" convention does not apply to it. Recommended: confirm.
3. **Title** "a broken fragment of the flight": "flight" names the episode by the standard placement; it is not a word on the tablet (disclosed in the ii′ 1′ note). Recommended: keep.

Chapter 4:
4. **(?) on words resting on unchecked signs** (fill-notation clause 2): a wholly unchecked line is labelled once; in a checked line, a word whose identity rests on specific unchecked signs takes (?). Recommended: confirm.
5. **Ascent entry at the negated line** SBM o? 10′ ("I will not go up to heaven") as well as r? 28′. Both write *ana šamê elû* on the primary tablet. Editor and Reviewer: attach to both. Recommended: both.
6. **r? 17′ *irtaḫi(?)*** left in transliteration inside the English (Novotny's ir-ta-hi, unidentified; King's ir-ta-bi "was heavy" not followed). First such device in the book. Recommended: keep.
7. **1879-07-08, 43 r 6′ "the scribal art(?)"**: ṭup-⸢šar⸣-[x]-⸢ti⸣ is surely *ṭupšarrūti*, but the lost sign is inside the word and the tablet does not fix it elsewhere; r 8′ ba-[x]-⸢mu⸣ of the same shape is a gap. Options: (a) gap "[…]" with *ṭupšarrūti* in the note, consistent with the one-lost-sign rule; (b) widen the rule to words fixed by their own preserved stem and ending. Recommended: (a).
8. **SBN o 9 strict gap** "[he spoke to him]" rather than "[Etana(?)]" (the fill's name has lost its first sign). Recommended: confirm.

Both:
9. **Overlay version** 1.4.0 (1.3.0 for chapter 3, 1.4.0 for chapter 4; entries extended, nothing reversed) or 2.0.0 under a strict reading. Recommended: 1.4.0, as for chapter 2.

Not escalated, left as drafted: the segment ids (`ascent-1`, `fall`, `dream-2`, `ascent-2`) and episode codes; the Reviewer's non-blocking suggestions for chapter 3 iv 8′ ("He answered(?)") and v 21′ (it-tal-ku-ni), which would change English and are recorded in chapter-3.json revisionsAfterReview.

## Founder rulings 2026-12-19

1. [word] fill mark: confirmed.
2. "From sunrise" (*ṣīt šamši*): confirmed.
3. Chapter 3 title with "flight": kept.
4. (?) on words resting on unchecked signs: confirmed.
5. Ascent entry at SBM o? 10′ and r? 28′: both.
6. r? 17′ *irtaḫi(?)* in the English: kept.
7. 1879-07-08, 43 r 6′: gap "[…]", *ṭupšarrūti* named in the note (option a).
8. SBN o 9 strict gap: confirmed.
9. Overlay version: 1.4.0.

## Open after release

Assyriologist review (lists in both editor reports); a scan of Ebeling 1941 for the Middle Assyrian tablets (chapter 3 is wholly unchecked on an image); better photographs of 1882-03-23, 6, 1879-07-08, 43 rev. and the K 19530 piece (BM) for the 42 unchecked chapter 4 lines; collation of SBM r? 27′ (extra sign) and r? 32′ (Harper "du oder tum").

## Editor escalation report

# Chapter 3 Editor Report

Etana, Middle Assyrian version from Aššur: VAT 10291 (Oracc X000004), Ist A 142 rev. iv–v (X000003) and VAT 10137 (X000005), 99 lines in 6 segments.
Copy text: J. Novotny's Oracc transliteration (CC0), unchanged, **not checked on an image** (no public-domain image; founder ruling R3-D2), tier Provisional.
Editor pass: 2026-12-16, claude-opus-5-5 (editor).

- Chapter: `chapter-3.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0` (not modified). Overlay `_translation-glossary.json` `1.2.0` → `1.3.0`.
- Editorial questions: 47 of 47 resolved. Each resolution is listed below and folded into an overlay entry; the open points are escalated. The array is now empty.
- Notes: `notes.official` written on all 99 lines. A note covers whichever of these apply:
  - the lexical point;
  - *Fill from the same version* (VAT 10137 col. i′, with line; 8 lines);
  - *Duplicate* (VAT 10137 variant or illegible duplicate, no fill; 3 lines);
  - *Tablet.* (not checked on an image, where a reading rests on damaged signs or an erasure; 9 lines);
  - *Other versions (comparison only)* (14 lines). This quotes Novotny's CC0 Oracc JSON with tablet and line, and each quote was checked string by string.

  `commentary` stays unused, as in chapters 1–2.
- English changed on 9 lines. Each change is governed by an overlay entry, listed below.
- Segment labels corrected on 5 of 6 segments, in `chapter-3.json` and `source-akk-3.json` alike. Only the `label` strings changed. A diff of `source-akk-3.json` with the labels removed is identical to the original.
- Not touched: chapter-1/2 files, `source-akk-4.json`, chapter-4 files, `_meta.json`. Nothing committed.

## Speculative entries requiring sign-off

None.
No overlay entry carries the Wheel of Heaven lens, and none is `speculative`. No Elohim reading appears anywhere.
The central `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` entry is not attached (see Q40 and the `scope-and-lens-etana` clause).

---

## Decisions that changed the English

| refId | Draft | Now | Entry |
|---|---|---|---|
| VAT 10291 o 17′ | […] the pit(?) […] | […] the pit […] | middle-assyrian vocab, eagle vocab |
| VAT 10291 r 10′ | The eagle in the pit(?) […] | The eagle in the pit […] | same |
| VAT 10291 r 13′ | […] in the pit(?) […] | […] in the pit […] | same |
| VAT 10291 r 16′ | […] the pit(?) […] | […] the pit […] | same |
| VAT 10291 r 2′ | From the rising of Shamash to […] | From sunrise to […] | utu-shamash extension, middle-assyrian vocab |
| Ist A 142 iv 14′ | to, with […] | to […] | middle-assyrian vocab |
| Ist A 142 v 15′ | … ⟨I saw⟩ a second(?) dream. | … ⟨I saw⟩ a second dream. | middle-assyrian vocab |
| Ist A 142 v 16′ | [In my dream] (it) was gathered: | [In my dream] (there) were gathered | middle-assyrian vocab |
| Ist A 142 v 18′ | … like heaps, | … like a heap, | middle-assyrian vocab |

The reasons for each change:

- ***šuttatu* "pit" (Q2).** The (?) existed only because the segment label said "dreams". The word is fully preserved on these four lines.
  - The plural of *šuttu* "dream" is *šunātu*, not *šuttātu*.
  - Ist A 142 and VAT 10137 spell "dream" šu-ta and šu-ti-.
  - At o 11′ the noun follows *ištu qereb* "from inside", with *šūlânni* "bring me up".
  - The same noun is the eagle's pit on the Morgan tablet (MLC 1363 r vi 2′, šu-ut-ta-as-su). It is also the pit in the comparison texts K 1547 o 8′ (ana šu-ut-ta-ti), Berkshire Museum 7.6 r 20′ and VAT 10529 o 9′.
  - o 11′ keeps "the pit(?)", because one of its signs is lost (the interior-sign rule).
- **r 2′ (Q15).** *ṣīt šamši* is the fixed expression for "sunrise" or "the east". The god is not addressed in the line.
- **iv 14′ (Q23).** *ana itti* is one compound preposition, "to (a person)".
- **v 15′ (Q29).** *šutta* is singular, so "two dreams" is ruled out and 2ta is the ordinal.
- **v 16′ (Q30).** *paḫrat* is feminine singular and agrees with the feminine *elpetu* (v 17′). VAT 10137 i′ 9 even writes the nominative el-pe-tu.
- **v 18′ (Q32).** *gurunni* is singular.

---

## Label changes (chapter-3.json and source-akk-3.json)

| Segment id | Was | Now | Reason |
|---|---|---|---|
| `rescue-obv` | "… asks to be brought out; Etana: 'I will keep you alive'; dreams are first mentioned" | "… asks to be brought up from inside the pit; Etana: 'I will keep you alive'; the pit is named again" | o 17′ šu-ut-ta-te is "the pit" (Q2) |
| `rescue-rev` | "'from sunrise to …'; the eagle offers what is needed for giving birth; Etana fills the mouth of the pit" | "'from sunrise to …'; 'I myself will give you that of giving birth' (speaker not named); someone fills the front of the pit(?)" | r 5′ names no speaker and no "what is needed". r 7′ has no subject, and *pūtu* is "front", not "mouth" (Q17, Q18) |
| `dreams-vat10291` | "the eagle in dreams, a sequence counted up to the fourth" | "the eagle in the pit, fluttering(?), a sequence counted up to the fourth" | Q2, Q5 |
| `dreams-ist-a-142` | "… tribute; the mighty bow beneath him" | "… tribute; the submissive bow down beneath me" | v 22′ ana šap-lu-ia "beneath me"; *kanšū* is "submissive", and no word for "mighty" is read (Q31) |
| `ascent-vat10137` | "'my friend, the land is like …'" | "'my friend, the land, how(?) …'" | *kī* before a lost word. ii′ 16′ has *kī ibašši* "how it is" (Q37) |

**Not changed (structural fields, for the founder).** These stay as they were: the segment **id** `dreams-vat10291` and its **episode** code `E3` ("First dreams and their reading"), in both files. After Q2 these lines belong with E1, the eagle in the pit. The plan (`plan-etana.md` R3.1 and R3.2) also describes VAT 10291 as having a "first mention of dreams (o 17′)" and "a run of dreams, counted up to the 4th (r 10′–17′)". Renaming the id and moving the episode code are left to the founder, together with the plan text.

---

## Fill mark chosen (Q1)

**Square brackets around the whole English word or phrase**, whether its signs are wholly or partly supplied by VAT 10137 col. i′ (`witness_secondary`):

- v 10′ "[You will take]"
- v 13′ "[Etana]" (e-ta- from VAT 10137, -na on Ist A 142)
- v 14′ "[to the eagle]"
- v 15′ "[My friend]"
- v 16′ "[In my dream]"
- v 18′ "[In]"

Fills that give only unidentified signs (v 11′ DUR KU₃, v 12′ BE) give no English. Each fill is named in the line's note with tablet and line.

**Why this mark is consistent with chapters 1–2 and the overlay:**
- The central `lacuna-bracket-convention` already defines [word] as "restored from another manuscript witness". That is exactly this case, so no new mark is needed.
- Bracketing the whole word follows the way ⟨ ⟩ brackets whole words at Morgan r vi 6′ and Susa o 10.
- Chapters 1–2 had no [word] because each used one witness. The overlay said so, and that clause is now rewritten.
- Where both tablets are preserved and differ (v 17′, v 19′), Ist A 142 stands and VAT 10137 is a variant in the note.

**Recorded in:** `fill-notation-edition-dependent-etana`, chapter 3 clause (5), and the `lacuna-bracket-convention…` extension.

---

## Resolution of the 47 editorial questions

| # | refId | Resolution | Entry |
|---|---|---|---|
| 1 | Ist A 142 v 10′ ff. | [word], whole word bracketed (above) | fill-notation, lacuna |
| 2 | VAT 10291 r 10′ | "the pit" (šuttatu). The (?) is removed where the word is fully preserved, and labels are corrected | MA vocab, eagle vocab |
| 3 | o 11′ | Kept: "from inside the pit(?) bring me up(?)!" | fill-notation, cruxes |
| 4 | r 10′ TI LA | Gap kept. TI.LA *balāṭu* is given in the note only | MA vocab, cruxes |
| 5 | r 14′ | Kept: "he flutters(?)", "wings(?)" | MA vocab, cruxes |
| 6 | r 18′ | Kept: "[…] roaring […]". The Morgan "roaring lion" (r vi 3′) is cited as comparison only | MA vocab, later-versions |
| 7 | o 2′ | Kept: "he seeks(?)" | MA vocab, cruxes |
| 8 | o 5′ / o 10′ / ii′ 15′ | Kept: o 5′ is a gap; "Etana(?)" at o 10′ and ii′ 15′ | fill-notation |
| 9 | o 7′ | Kept: "looked at him(?)" | MA vocab, cruxes |
| 10 | o 8′ | Kept: -me unrendered, "he spoke". The note gives both analyses of -me | MA vocab |
| 11 | o 9′ | Kept: "You, Etana, king of the beasts," | MA vocab |
| 12 | o 13′ | Kept: "let him bring […]" | MA vocab |
| 13 | o 18′ | Kept: gap | — |
| 14 | r 1′ | Kept: "upon(?) me". "Upon" rests on UGU, and the edition's restored [na] is not translated | MA vocab, cruxes |
| 15 | r 2′ | **Changed**: "From sunrise to […]" | utu-shamash ext., MA vocab |
| 16 | r 4′ | Kept: "He left(?)" | MA vocab, cruxes |
| 17 | r 5′ | Kept: literal "that of giving birth". VAT 10529 o 12′ and the Nineveh "plant of birth" are comparison only; "plant" is not supplied | MA vocab, later-versions |
| 18 | r 7′ | Kept: "He has filled the front of the pit(?)". Label corrected | MA vocab, cruxes |
| 19 | r 8′ | Kept | MA vocab, cruxes |
| 20 | iv 6′, 8′ | Kept: "He had(?)", "He answered" | MA vocab, cruxes |
| 21 | iv 10′–12′ | Kept: ia is a gap | MA vocab |
| 22 | iv 13′ | Kept: U₂-MAR is a gap; "a second(?)" | MA vocab, cruxes |
| 23 | iv 14′ | **Changed**: "to […]" | MA vocab |
| 24 | iv 9′ | Kept: "possessions(?)" | MA vocab, cruxes |
| 25 | v 2′, 11′ | Kept: "the heights(?)". The note gives the adjective "upper"; there is no word for heaven | MA vocab, cruxes, scope |
| 26 | v 4′, 23′ | Kept: "he presented(?)". "Related (the dream)" is in the note; the v 23′ restoration is not translated | MA vocab, cruxes |
| 27 | v 9′ | Kept: "the people you made(?), you" | MA vocab, cruxes |
| 28 | v 10′ | Kept: "[You will take] […] in your hand;" | fill-notation, MA vocab |
| 29 | v 15′ | **Changed**: "a second dream" (no (?)) | MA vocab |
| 30 | v 16′–17′ | **Changed**: "(there) were gathered / rushes(?) in the house" | MA vocab, cruxes |
| 31 | v 22′ | "beneath me" kept; **label corrected** | MA vocab |
| 32 | v 18′–19′ | **Changed**: "like a heap" | MA vocab |
| 33 | v 20′ | Kept: "evil serpents" | Susa vocab (serpent), eagle vocab (evil) |
| 34 | v 21′ | Kept: "they come(?)" | MA vocab, cruxes |
| 35 | ii′ 4′ | Kept: "double-hour, he raised(?)". K 19530+ o? 6′ ⸢ul-li⸣-šu-ma is comparison only | MA vocab, cruxes, later-versions |
| 36 | ii′ 17′ | Kept: "one double-hour(?)". The Susa entry's "road" is not applied, and a clause saying so is added | MA vocab, Susa vocab, cruxes |
| 37 | ii′ 7′, 16′ | Kept: "how(?)"; **label corrected** | MA vocab, cruxes |
| 38 | ii′ 8′ | Kept: "its sides(?)" | MA vocab, cruxes |
| 39 | ii′ 11′ | Kept: "garden plots(?) are set" | MA vocab, cruxes |
| 40 | ii′ 1′–18′ | Ascent entry not attached. Chapter 3 clause added to `scope-and-lens-etana` | scope |
| 41 | ii′ 3′, 12′ | Kept: "has turned to" (both senses open); "a canal(?)" | MA vocab, cruxes |
| 42 | ii′ 13′ ff. | Kept: "ditto" | MA vocab |
| 43 | ii′ 5′, 10′ | Kept: ii′ 5′ is a gap; "the eagle(?)" at ii′ 10′ | eagle vocab, cruxes |
| 44 | {m} | Dropped in English. Clause added to the `dingir-prefix-prose-drop-convention` extension | dingir ext. |
| 45 | r 9′ | Kept: "[…] his face […]" | MA vocab |
| 46 | v 7′–8′ | Kept: present ("is brought", "will give") | MA vocab |
| 47 | title | Kept as drafted (see escalation below) | — |

---

## Unresolved editorial questions / items for the founder

### `ETANA-WOH-MA2:r.10'` (segment `dreams-vat10291`): id and episode

**Issue:** after Q2, VAT 10291 r 10′–19′ describes the eagle in the pit, not dreams. The label is corrected. The segment id `dreams-vat10291` and episode `E3` were left unchanged, because they are structure rather than labels.

**Options:**
- A: rename the id (e.g. `pit-vat10291`) and set the episode to E1, in both files.
- B: keep the id and episode, and note the mismatch.

**Why escalating:** the id is a stable key, and the plan's R3.1 and R3.2 tables carry the same "dreams" reading. Both need the founder's decision and a docs fix at publication.

### Fill mark for within-version fills (Q1)

**Decision taken:** [word], the whole English word bracketed even when only some of its signs come from VAT 10137.

**Why escalating:** this is the first [word] in the book. Please confirm. The alternatives were:
- bracket only wholly supplied words;
- mark nothing in the English;
- not translate fills at all.

### `ETANA-WOH-MA2:r.2'`: "sunrise" (Q15)

**Decision taken:** the fixed phrase *ṣīt šamši* is "sunrise", and the overlay's "{d}UTU = Shamash" rule is narrowed to places where the god is meant.

**Why escalating:** it is a conditional clause on a central-entry extension. Please confirm.

### Title (Q47)

The title is "… and a broken fragment of the flight". "Flight" names the episode as identified by wording parallels with the Nineveh version (eBL/Oracc placement); it is not a word on the tablet. The title is kept as drafted, and the scope note on ii′ 1′ explains the identification.

**Alternative:** "… and a broken passage on the land and the sea".

### Overlay versioning

The overlay was bumped to 1.3.0, as the caller asked, because no decision of chapters 1–2 changed. However, 10 existing entries got appended clauses, and the lacuna extension had its "[word] does not occur" sentence replaced. A strict reading of the semver rule (modification = major) would give 2.0.0. The founder rules on this, as for 1.2.0.

### `_meta.json`

`_meta.json` was not touched, as instructed. It still needs updating for chapters 2–3 at publication.

### For the Assyriologist (sense not secured; marked (?) in the English or argued in the note)

Entries: `middle-assyrian-tablets-vocabulary-etana` (`inferred`) and `cruxes-kept-visible-etana`.

- ***šuttatu* against *šuttu* (o 11′, 17′; r 10′, 13′, 16′).** Please confirm "pit". The case is set out in the MA vocabulary entry.
- **TI LA (r 10′, 13′, 16′).** Is the logogram TI.LA (*balāṭu* "recover, live") meant? If so, the lines would say that the eagle recovered in the pit, and r 10′–15′ would count the stages of its recovery.
- **i-ṣa-ab-bu-ba (r 11′, 14′, 17′):** *ṣabābu*, its tense and the final -a.
- **-me after Etana (o 8′, ii′ 6′):** -ma or the quotative -mi.
- **o 16′ *uballaṭka*:** 1st person (Etana) or 3rd.
- **r 7′ um-de-la-a:** stem and form; PU₂ against *šuttatu*; person (the D-stem prefix u- is 1st and 3rd singular, so "He has filled(?)" or "I have filled").
- **v 4′, 23′ *ušamḫir*:** "presented", or "related (a dream)".
- **v 15′ 2ta šu-ta:** the ordinal taken without (?), because the singular spelling makes "two dreams" unlikely; also possible are 2ta as the numeral *šittā*, šu-ta as a dual *šuttā*, and the adverb "a second time".
- **v 16′–17′:** *paḫrat* with *elpetu* as subject; Ist A 142 has the accusative el-pe-ta.
- **ii′ 4′ ul-li-[x]:** D-stem of *elû* "raised", or *ullû* "that".
- **ii′ 8′ *idātu*:** "sides" or "signs".
- **ii′ 17′ 1 KASKAL:** bare KASKAL for *bēru*, on the basis of be-ra at ii′ 4′, where the later version has KASKAL.GID₂; "road" (*ḫarrānu*) is the alternative.
- **Lexical basis.** No dictionary was consulted directly, and X000003, X000004 and X000005 are not lemmatised on Oracc (`lexical-basis-pending-assyriologist-review-etana`).

### Open checks (no image)

No line of this chapter has been checked on an image. Ebeling, AfO 14 (1941) pls. 9–12 is PD in the EU and © in the US to 2036, and was not found online.

These lines depend most on damaged signs or on an image:
- VAT 10291 o 7′, o 11′, o 13′ (possible erasure), r 7′, r 10′ (TI LA), r 16′;
- Ist A 142 v 15′ (the omitted ul), v 22′;
- VAT 10137 ii′ 4′, ii′ 16′.

---

## Glossary changes for review

### Central glossary

None. The central glossary (6.5.0) is not modified.

### Per-translation overlay (`etana-woh/_translation-glossary.json` 1.2.0 → 1.3.0)

**Added:** `middle-assyrian-tablets-vocabulary-etana` (claim_type: `inferred`). It covers the vocabulary of the three Middle Assyrian tablets and the decisions above, and applies to 78 lines.

**Modified (chapter 3 clauses appended, ETANA-WOH-MA1/MA2/MA3 refIds attached; chapters 1–2 decisions unchanged):**
- `fill-notation-edition-dependent-etana` (`direct`): chapter 3 clauses (1)–(6). These cover the edition's restorations, the stem rule, the interior-sign rule, ⟨I saw⟩, within-version fills in [ ], and no fills across versions. 99 lines.
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (extension, `direct`): "[word] … does not occur" is replaced. [word] now occurs in chapter 3 for VAT 10137 fills. 98 lines.
- `eagle-and-etana-vocabulary-etana` (`direct`): MA clause covering eagle, my friend, evil, and *šuttatu* "the pit". 11 lines.
- `susa-tablet-oath-and-appeal-vocabulary-etana` (`inferred`): "serpents" at v 20′; KASKAL is not "road" at ii′ 17′. 2 lines.
- `cruxes-kept-visible-etana` (`direct`): MA list. 31 lines.
- `later-versions-comparison-only-etana` (`direct`): chapter 3 clause, with the paragraph heading *Other versions (comparison only)*. The sources are MLC 1363, VAT 10529, K 1547, Berkshire Museum 7.6, K 19530 + Rm 2, 454 + 1879-07-08, 180, and Rm 522. 14 lines.
- `scope-and-lens-etana` (`direct`): chapter 3 clause. The VAT 10137 ii′ fragment is translated as read, and the central ascent entry is not attached, because the Akkadian does not say "go up to heaven". *šūlânni* means "out of the pit", and *elâti* comes without a word for heaven. 99 lines.
- `lexical-basis-pending-assyriologist-review-etana` (`direct`): MA clause covering unlemmatised Oracc, no image, and a review in two parts (signs and lexicon). 99 lines.
- Extensions of central entries:
  - `dingir-prefix-prose-drop-convention`: the {m} clause, and {d}UTU in *ṣīt šamši*. 7 lines.
  - `sumerian-proper-name-transliteration-convention`: Etana. 8 lines.
  - `utu-shamash-sun-god-justice-divinity-cross-corpus`: *ṣīt šamši* "sunrise". 1 line.

**Totals:** 16 entries, 13 `direct`, 3 `inferred` and 0 `speculative`.

## Orchestrator note (2026-12-16)

Escalation item 1 applied mechanically before review: segment id `dreams-vat10291` renamed `pit-vat10291` and its episode moved E3 → E1, in chapter-3.json and source-akk-3.json, following the šuttatu "pit" decision. Earlier mentions of the old id in this report are historical.

## Revisions applied after review (2026-12-18)

The Reviewer's report (`translation.reviewerReport`) returned 93 approve and 6 revise verdicts, and 1 glossary revision.
All revise points and two non-blocking points were applied.
Status stays `awaiting-human` and version `1.0.0-rc1`; the overlay glossary stays at 1.3.0.
The same list is recorded in `translation.revisionsAfterReview`.

### Line notes and English

- **o 12′ (note).** The Morgan comparison now reads someone "took his hand" (who took whose hand is not stated), as chapter 1's note on MLC 1363 r vi 1′.
- **r 7′ (English and note).** "He has filled the front of the pit(?)" → "He has filled(?) the front of the pit(?)". The note says that the D-stem prefix u- is both 1st and 3rd person singular ("he has filled" or "I have filled"), as at o 16′. This is the only English change.
- **r 10′ (note).** The gloss of MLC 1363 r vi 2′ follows chapter 1: "he got (him) past(?) his pit", with "he let the eighth month pass (in) his pit" as the alternative. "The eagle is fed in its pit for months" is replaced by what the lines say, with r vi 3′ "the eagle took food".
- **iv 11′ (note).** "(in Assyrian also 'I heard', see iv 8′)" deleted. *šemû* has a strong first radical, so iš-me is 3rd person only (1st person *ašme*).
- **v 15′ (note).** "Rules out 'two dreams'" became "makes 'two dreams' unlikely". The numeral *šittā*, a dual *šuttā* and "a second time" are named as alternatives for the Assyriologist. English unchanged.
- **ii′ 17′ (note).** The basis for "one double-hour(?)" is now be-ra (*bēra*) at ii′ 4′ in the same column, with the later version's KASKAL.GID₂ as comparison. "Road" (*ḫarrānu*) stays the stated alternative. "Following the edition's sense" removed.
- **v 10′ (note; non-blocking).** Adds that v 10′–12′ align with VAT 10137 i′ 2′–4′ by eBL's line concordance and the line count only.

### Segment label (non-blocking)

- `dreams-ist-a-142`: "the eagle answers" → "the one who sits before him answers" (v 5′ a-šib maḫ-ri-šu), in chapter-3.json and source-akk-3.json (label only).

### Overlay glossary (version kept at 1.3.0)

- Modified: `middle-assyrian-tablets-vocabulary-etana` (`inferred`). The ii′ 17′ basis is reworded as above; the v 15′ reason is softened, with the alternatives; the r 7′ choice is now "He has filled(?)", with the 1st/3rd person ambiguity. A revision sentence is added to the rationale.
- Modified: `susa-tablet-oath-and-appeal-vocabulary-etana` (`inferred`). The KASKAL clause now matches the MA entry.
- Modified: `cruxes-kept-visible-etana` (`direct`). "He has filled(?)" at r 7′ added to the list; r 7′ was already in `appliesTo`.

### Not applied

- iv 8′ "He answered(?)" (non-blocking; would change English).
- v 21′ note on the perfect alternative it-tal-ku-ni (non-blocking; not requested).
- `scope-and-lens-etana` `literal` still summarises the story as "the eagle is fed in its pit". That entry was not in scope, and the phrase describes the composite story rather than a chapter 3 line. It is left for the founder.


## Reviewer report (summary)

```json
{
  "counts": {
    "approve": 93,
    "revise": 6
  },
  "glossaryCounts": {
    "approve": 11,
    "revise": 1
  },
  "lensLeakage": "None. All 99 English lines, the title, segment labels and preceding-lacuna texts scanned: no Elohim, canon, Raëlian, ancient-astronaut or ascent vocabulary; šūlânni is 'bring me up' out of the pit, elâti 'the heights(?)' with no word for heaven, VAT 10137 ii′ translated only as read ('double-hour', 'he raised(?)', 'the land, how(?)'), no Standard Babylonian word in the English. The title's 'flight' and the segment label 'the ascent' name the episode by the standard (eBL/Novotny) placement and are disclosed in the ii′ 1′ note; acceptable.",
  "sourceCheck": "Every translit re-read against Oracc X000003/X000004/X000005 (export 2026-12-11): identical (o 13′ comment ($erasure?$) carried). witness_secondary / parallel fields identical to source-akk-3.json; segment labels identical in both files.",
  "fills": "v 10′, 13′, 14′, 15′, 16′, 18′ fills checked against VAT 10137 i′ 2′, 5′-8′, 10′; v 13′-19′ alignment secured by overlapping signs, v 10′-12′ by eBL concordance and line count. No SB text in the English.",
  "segmentLabels": "Non-blocking: label of dreams-ist-a-142 says 'the eagle answers', but the answerer at v 5′-6′ is only 'who sits before him' (the eagle is inferable from the fills at v 13′-14′ and the edition's restoration at v 23′); suggest '… the one who sits before him answers 'your dream is good' …' or 'the eagle(?) answers'. Other labels match the English.",
  "escalationReportAdjustments": "Read after verdicts. No verdict changed. The report confirms the unsourced 'edition's sense' for 1 KASKAL (no source named) and itself lists 'a second time' as open for v 15′, which supports the v 15′ note revision. The orchestrator's id rename pit-vat10291 / episode E1 is consistent with the šuttatu decision.",
  "statusNote": "Status set to awaiting-human (6 line revisions, 1 glossary revision; all on notes/apparatus except the proposed (?) on r 7′). Founder ruled Provisional; Assyriologist review not a precondition."
}
```

## Revisions applied after review

- {"refId": "ETANA-WOH-MA2:o.12'", "field": "notes.official", "change": "Comparison gloss of MLC 1363 r vi 1′ changed from 'Etana took his hand' to \"someone 'took his hand' (who took whose hand is not stated)\", as chapter 1's note."}
- {"refId": "ETANA-WOH-MA2:r.7'", "field": "i18n.en, notes.official", "change": "English 'He has filled' → 'He has filled(?)'; note now states that the D-stem prefix u- is both 1st and 3rd person singular ('he has filled' or 'I have filled', as at o 16′). Added to cruxes-kept-visible-etana wohChoice."}
- {"refId": "ETANA-WOH-MA2:r.10'", "field": "notes.official", "change": "Comparison gloss of MLC 1363 r vi 2′ now as chapter 1 ('he got (him) past(?) his pit', alternative 'he let the eighth month pass (in) his pit'); 'the eagle is fed in its pit for months' replaced by what the lines say, with r vi 3′ 'the eagle took food'."}
- {"refId": "ETANA-WOH-MA1:r.iv.11'", "field": "notes.official", "change": "Deleted \"(in Assyrian also 'I heard', see iv 8′)\": šemû has a strong first radical, so iš-me is 3rd person only (1cs ašme)."}
- {"refId": "ETANA-WOH-MA1:r.v.15'", "field": "notes.official", "change": "'rules out' softened to 'makes \"two dreams\" unlikely'; numeral šittā, dual šuttā and the adverb 'a second time' named as alternatives for the Assyriologist. English unchanged."}
- {"refId": "ETANA-WOH-MA3:ii'.17'", "field": "notes.official", "change": "Basis for 'one double-hour(?)' now be-ra (bēra) at ii′ 4′ in the same column, with the later version's KASKAL.GID₂ as comparison; 'road' (ḫarrānu) kept as stated alternative; 'following the edition's sense' removed."}
- {"refId": "ETANA-WOH-MA1:r.v.10'", "field": "notes.official", "change": "Added that v 10′–12′ align with VAT 10137 i′ 2′–4′ by eBL's line concordance and line count only (non-blocking point)."}
- {"refId": "segment dreams-ist-a-142", "field": "label (chapter-3.json and source-akk-3.json)", "change": "'the eagle answers' → 'the one who sits before him answers' (v 5′ a-šib maḫ-ri-šu; non-blocking point)."}
- {"refId": "_translation-glossary.json", "field": "middle-assyrian-tablets-vocabulary-etana; susa-tablet-oath-and-appeal-vocabulary-etana; cruxes-kept-visible-etana", "change": "MA vocabulary: ii′ 17′ basis (be-ra at ii′ 4′, KASKAL.GID₂ comparison, 'road' alternative; 'the edition's sense' removed), v 15′ reason softened with alternatives, r 7′ 1cs/3cs ambiguity recorded. Susa vocabulary KASKAL clause reworded to match. Cruxes list adds 'He has filled(?)' at r 7′. Glossary version kept at 1.3.0."}
- {"refId": "not applied", "field": "—", "change": "Non-blocking suggestions not applied because they would change other English or were not requested: iv 8′ 'He answered(?)'; v 21′ note on the perfect alternative (it-tal-ku-ni)."}

## Sign-off

Signed off by zarazinsfuss on 2026-12-19 ("yes, sign-off ok"), Provisional tier. Chapter set to stable 1.0.0.
