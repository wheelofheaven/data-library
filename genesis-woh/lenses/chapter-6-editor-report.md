# Genesis 6 lens: editor report

Lens file: `genesis-woh/lenses/chapter-6.json`, 0.1.0 (draft) → 0.2.0 (editor-review).
Editor: claude-opus-5-5 (lens editor), 2026-11-28.
Schema 2: `meaning[]` and `note` edited; `decoded` left `[]` for the coordinator's build.
Layer 2 (`genesis-woh/chapter-6.json`), `canon-map.json` and both glossaries are untouched.
The writer's generator (`gen6/build_ch6.py`) is no longer authoritative; the JSON was edited directly (2-space indent, `ensure_ascii` off).
Validator: `python3 scripts/validate_genesis_lenses.py --core-catalog …/core-origin/model/catalog.json --glossary genesis-woh/lenses/decoding-glossary.json` → 0 errors. The 5 warnings concern chapters 1, 4, 5 and 9; none concerns chapter 6.

## Method

Unit references are 1-based: M = Meaning card by verse, N pXsY = note paragraph X, segment Y.


- Every quotation attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json` and `chapter-3.json`, in the French original and the project's English text: 2:39, 2:49–2:58, 2:62, 2:66–2:68, 3:251.
- Author-opinion quotations were checked in `lets-welcome-the-extraterrestrials/chapter-1.json` and `chapter-2.json` (1:47, 2:25, 2:27) and `extraterrestrials-took-me-to-their-planet/chapter-3.json` (3:219, 3:234).
- Hebrew claims were checked against the pointed text and transliteration of layer 2 (Genesis 3:17, 5:22–29, 6:1–22, 7:2, 7:5, 8:21, 9:9–11, 11:10–11). Concordance claims were checked with a consonantal search of the layer-2 Hebrew of Genesis and of the other `-woh` books that carry Hebrew.
- Rabbinic and biblical texts were checked on the Sefaria v3 API (see the table). The Septuagint was checked against the Rahlfs token file already in the scratchpad (`lxx/acc.csv`), Augustine against the Dods translation on New Advent, and *1 Enoch* against Charles in `book-of-enoch/`.
- The decoded output for chapter 6 (`decoded/decoded-verses-6-9.txt`) was read so that every note sentence about the Reading matches what the build produces.
- Pins were checked against the origin/main core catalog: 0008 0.1.0, 0009 0.1.1, 0010 0.2.0, 0012 0.1.0, 0019 0.1.0. All match, and all five are still bound after the edit.
- Labels follow `.claude/rules/content.md` and the chapter 4–5 convention:
  - a sentence reporting canon content is `framework`;
  - a sentence about what a text contains is `direct`;
  - a pairing the canon does not make, or a report of author opinion applied to the verse, is `inferred`.
- Lessons from the chapter 4–5 reviewers were applied:
  - quotations are verbatim in English and French;
  - the house phrase is "the project's English text";
  - each Meaning card keeps the verse's own point;
  - the silence marker is present for 6:9–12;
  - scholarship is exact or cut.

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`.
- `lens.coreClaims` unchanged.
- `_lenses.json`: only row 6 was changed (editor-review / 0.2.0). The file was re-read immediately before writing, and rows 1–5 and 7–9 were left as found.

### The sons of the Elohim (6:1–4)

- **M 6:1–2.** "The Messages say so directly:" → "In the Messages' words,". The old wording was filler.
- **M 6:3.** "The Messages explain the limit by the long lives…" → "The Messages read the verse with the long lives…". TBWTT 2:53 comments on the verse; it does not call the 120 years a limit.
- **M 6:4.** Cut "and the Messages leave them out of their quotation". That is apparatus, and N p4s2 already makes the point. The card now keeps the verse's own point: "the verse does not say who they were."
- **N p1s2 (reception history).**
  - Augustine: "From Augustine … on, much Christian reading took them for the line of Seth" → "Augustine (*City of God* 15.23) took them for “the sons of Seth”, and much Christian reading followed him." The Sethite reading is older than Augustine (Julius Africanus), so "from Augustine on" was inexact. The quoted phrase is verified in 15.23.
  - Genesis Rabbah 26:5: the curse clause was cut for length. The answer about long lives is now attributed to the rabbis who give it, Rabbi Chanina and Rabbi Shimon ben Lakish, not to Rabbi Shimon bar Yochai.
- **N p3s1.** *Bəšaggam* → *Beshaggam*, the house transliteration.
- **N p3s2.** This sentence was factually wrong: "the men born after the Flood still live longer: Shem reaches 600". Shem was born before the Flood (5:32). It now reads: "the lives recorded after the Flood still run longer: Shem lives another five hundred years after the Flood (11:10–11)."

### The decision to destroy (6:5–8)

- **N p2s3, rewritten.** The draft quoted TBWTT 2:66, the post-Flood promise, which belongs to Genesis 8. The segment is now limited to the decoding of the same word: "The Messages decode the same word when they quote 8:21 (“the imagination of man’s heart is evil”): “Man’s goal is scientific progress.”"
  - Canon refs: 2:66, 2:68 → 2:67, 2:68.
  - `coreClaim` 0010 was dropped from this segment. The sentence is about the decoding of *raʿ*, not about the Flood decision.
  - 2:66 is still quoted once in the chapter, at N 6:13–22 p3s3.
- **N p3s1.** "the “toil” of 3:17 and 5:29" → "the “hardship” (*itsavon*) of 3:17 and 5:29". Layer 2 has "hardship" in both verses. The root *ʿ-ts-b* is now named.

### Noah and the corrupted land (6:9–12)

- **N p2s3.** Recast the unclear closing sentence: "the violence reported against humankind" → "the evidence gathered against humankind", which follows LWTE 2:25's "accumulates proof". The label stays inferred, with author-opinion standing.

### The instructions for the ark (6:13–22)

- **M 6:13.** Cut "In the verse, the one who warns Noah is also the one who destroys." That is apparatus, and N p1s1–s3 carry it. The card now gives the verse and then the canon.
- **M 6:14–15, rewritten** so the card retells the whole verse:
  - it now includes gopher wood, compartments and pitch;
  - "shipwright's terms" was cut;
  - it closes with "They do not explain the wood, the compartments or the pitch, which belong to a boat." This is the correction that glossary ruling 6 asks the Meaning to carry.
- **M 6:16.** The bare *tsohar* became "an opening for light in it (the *tsohar*)". "The *tsohar* and the door are not explained" moved out of the card; N p2s4 says it.
- **M 6:17.** "and a flood followed:" → "and the waters followed the explosion:". This follows TBWTT 2:58 ("When the explosion took place … immense tidal wave").
- **N p2s3.** *tachtiyyim shenim u-shelishim* → *tachtiyyim sheniyyim u-shelishim*. The layer-2 Hebrew has שְׁנִיִּם; *shenim* is a different word.
- **N p2s4.** "The Reading swaps only “ark” and “decks”" → "In the description of the vessel the Reading swaps only…". The passage also swaps "two of each" (6:19–20), so the unqualified "only" was false.
- **N p2s5 (speculative, LWTE-1:47): cut.** See founder item 3.
- **N p3s1.** "it is established after the Flood, in 9:9–17" → "the word returns after the Flood, in 9:9–17". It is debated whether 6:18 announces the 9:9 covenant, and the note should not settle it.
- **N p3s3.** Cut "Core claim 0010 does not read that later promise as binding the original decision." It was internal apparatus with nothing to attach to in chapter 6.
- **N p4s2, shortened.** The draft repeated the whole TBWTT 2:58 passage already quoted in M 6:19–20. It now reads: "The Messages call the pairs “an image” for “a living cell of each species, male and female”, from which the whole being can be reconstituted; after the Flood “each animal was recreated from the cell preserved in the ark.”" The mother's-womb analogy was not attached to the preserved cells, to avoid misattributing it.
- **N p5s2: cut.** It quoted "It was a colossal task…" word for word, as the M 6:22 card already does.

### Density

| Passage | Note before → after (chars) | Segments before → after |
|---|---|---|
| 6:1–4 | 4,754 → 4,748 | 13 → 13 |
| 6:5–8 | 3,116 → 3,001 | 11 → 11 |
| 6:9–12 | 2,370 → 2,371 | 7 → 7 |
| 6:13–22 | 4,821 → 3,990 | 17 → 15 |

- Chapter 5's longest note is about 4,300 characters.
- The 6:1–4 note stays the longest in wave C. It covers the most-debated four verses in Genesis, and it is mainly reception history and philology that the reader needs for the canon reading.
- A reviewer who wants it shorter could cut N p1s2's Onkelos sentence and the closing "Most modern commentators…" sentence.

## Label changes

| Unit | Old | New | Reason |
|---|---|---|---|
| N 6:13–22 p2s5 | speculative | removed | See founder item 3 |
| N 6:13–22 p5s2 | framework | removed | Duplicated M 6:22 |
| N 6:5–8 p2s3 | framework (0010) | framework (no coreClaim) | The content is now the *raʿ* decoding (2:67–68), not the Flood decision |

No other label changed. After the edit:

- the Meaning has 12 framework units, 4 inferred and 2 direct;
- the notes have 23 direct segments, 14 framework and 9 inferred;
- no segment is speculative.

## Writer's items and coordinator rulings applied

1. **ETTMTTP 2:104 and 2:123 (descent of Israel from the unions): out.** They are not cited, and neither is LWTE-1:18. See founder item 1.
2. **TBWTT 2:62.** It is cited only for the three stages (M 6:16, N p2s2, N p2s3). Its second sentence ("a couple of each human race of the Earth") is not quoted or paraphrased anywhere in chapter 6. See founder item 2.
3. **Nephilim segment (N 6:1–4 p4s4) labelled inferred, with claim 0012: accepted.** The canon omits the Nephilim clause from its quotation of 6:4 (TBWTT 2:54). The identification with the Watchers belongs to the corpus (0012's comparative layer), and the segment says so.
4. **First Elohim mention at 6:9: accepted.** M 6:9 has "those who came from the sky", and M 6:11–12, 6:13, 6:17, 6:18 and 6:22 have "the Sky People". In 6:2 and 6:4 the Meaning has "the creators in exile", per the glossary's `benei-ha-elohim` entry. YHWH (6:3, 6:5–8) is "the creators". No Meaning card contains "Elohim". Verbatim canon quotations keep "Elohim"/"Yahweh" as printed.
5. **Claim 0010 at 0.2.0.** Every 0010-bound unit agrees with the record's scope:
   - destruction was decided on the distant planet;
   - the exiles saved Noah against that decision;
   - the motives in TBWTT and LWTE are registered, not merged (N 6:9–12 p2s2–s3);
   - the post-Flood promise is not read as binding the decision;
   - no mechanism is added beyond the canon.
6. **Claim 0071.** Neither the continental breakup nor any Flood-dating of it appears in chapter 6. "The continent was submerged…" is quoted verbatim from 2:58 and is not glossed.

## Verification table

| Item | Status | Basis |
|---|---|---|
| TBWTT 2:39, 2:49, 2:50, 2:51, 2:52, 2:53, 2:54, 2:55, 2:56, 2:57, 2:58, 2:62, 2:66, 2:67, 2:68, 3:251: every quotation, English and French | verified | `the-book-which-tells-the-truth/chapter-2.json`, `chapter-3.json`, word for word |
| TBWTT 2:54: French marks the cut « (...) »; the English has no ellipsis | verified | Same; see errata |
| LWTE 2:25, 2:27; ETTMTTP 3:219, 3:234 quotations | verified | LWTE `chapter-2.json`; ETTMTTP `chapter-3.json` |
| LWTE 1:47 wording (segment now cut) | verified | LWTE `chapter-1.json` |
| *benei ha-elohim* in Job 1:6 (and 2:1); *benei elohim* without the article in Job 38:7 | verified | Sefaria (Miqra according to the Masorah) |
| Onkelos 6:2 *benei ravrevaya*, "the sons of the rulers" | verified | Sefaria, Onkelos Genesis 6:2 |
| Genesis Rabbah 26:5: "the children of judges" (R. Shimon bar Yochai); "because they lived long lives without pain and without suffering" (R. Chanina and R. Shimon ben Lakish) | verified | Sefaria, Midrash Rabbah 2022 English + Hebrew |
| *1 Enoch* 6:2 "the children of the heaven"; 7:2 "great giants" | verified | `book-of-enoch/chapter-6.json`, `chapter-7.json` (Charles) |
| Augustine, *City of God* 15.23: "the sons of God, who were according to the flesh the sons of Seth" | verified | New Advent (Dods) |
| Sethite reading older than Augustine (Julius Africanus) | editor's knowledge | Standard; the wording no longer depends on it |
| "Most modern commentators take them as divine beings" | editor's knowledge | Standard (Westermann, Wenham, Speiser on 6:1–4) |
| *yadon* hapax; senses strive / judge / abide / remain | editor's knowledge | BDB/HALOT s.v.; Rashi 6:3 reads "strive" |
| Rashi on 6:3 ("For 120 years I will be long-suffering…") | verified | Sefaria, Rosenbaum–Silbermann |
| Deuteronomy 34:7 (Moses 120) | editor's knowledge | Standard |
| Shem's 500 years after Arpachshad's birth, "two years after the deluge" | verified | Layer-2 11:10–11 |
| Nephilim only in Gen 6:4 and Num 13:33; Anakites "of the Nephilim" | verified | Sefaria Num 13:33 |
| LXX 6:4 οἱ δὲ γίγαντες (also for *gibborim*) | verified | Rahlfs token file `lxx/acc.csv` |
| *n-p-l* derivation uncertain | editor's knowledge | Standard (HALOT s.v.) |
| *raʿat* / *raq raʿ* / *yetser* in 6:5; 8:21 wording | verified | Layer-2 Hebrew and English |
| *yetser ha-raʿ* as later rabbinic concept | editor's knowledge | Standard |
| J/P division 6:5–8 / 6:9–22; Flood story as two woven accounts; 6:19–20 vs 7:2 | editor's knowledge | Standard source criticism (e.g. Westermann; Friedman). Attributed to "source critics" |
| *vayyinnachem* (6:6), *yenachamenu* (5:29), root *n-ch-m* | verified | Layer-2 Hebrew |
| *vayyitʿatsev* (6:6), *be-itsavon* (3:17), *itsvon* (5:29), root *ʿ-ts-b* | verified | Layer-2 Hebrew |
| נח / חן reversed letters | verified | Layer-2 Hebrew 6:8 |
| Parashat Bereshit ends at 6:8 | editor's knowledge | Standard |
| *tsaddiq* first in the Bible at 6:9 | verified | Consonantal search of layer-2 Genesis (6:9 is the first hit). Genesis precedes every other book |
| *tamim* of unblemished animals (Lev 1:3) | editor's knowledge | Standard |
| Rashi on 6:9 *be-dorotav* (both views, "cf. Sanhedrin 108a") | verified | Sefaria |
| *hithallech et-ha-elohim* only Enoch (5:22, 5:24) and Noah (6:9) in Gen 5–6 | verified | Layer-2 Hebrew |
| *shachat* forms 6:11, 12 (×2), 13, 17; *chamas* 6:11, 13 | verified | Layer-2 Hebrew |
| *tevah* elsewhere only Exod 2:3, 5 | verified (2:3) / editor's knowledge (2:5) | Sefaria Exod 2:3 *tevat gome*; standard concordance |
| *gopher* hapax; *kofer* / *kafarta* | verified | Layer-2 Hebrew; the consonantal hit at 19:24 is *gofrit* "sulphur", a different word |
| *tsohar* only here (as a noun for the ark's opening) | verified | Layer-2 Hebrew; the consonantal hits at 43:16 and 43:25 are *tsohorayim* "noon" |
| Rashi on 6:16 ("Some say this was a window; others say … a precious stone") | verified | Sefaria |
| *tachtiyyim sheniyyim u-shelishim*; "decks" supplied | verified | Layer-2 Hebrew and English (draft's *shenim* corrected) |
| French *étage* = floor and rocket stage | editor's knowledge | Standard French (« fusée à trois étages », TBWTT 2:62 itself) |
| Cubit ≈ 45 cm; 135 × 22.5 × 13.5 m | editor's knowledge + arithmetic | Common cubit, standard estimate; kept with "about" |
| *mabbul* only of this Flood: Gen 6:17–11:10 and Ps 29:10 | verified | Layer-2 Genesis hits 6:17, 7:6, 7:7, 7:10, 7:17, 9:11, 9:15, 9:28, 10:1, 10:32, 11:10; Sefaria Ps 29:10 *lammabbul*. Absence elsewhere from editor's knowledge (BDB lists 13 occurrences, all these) |
| *berit* first at 6:18; returns 9:9–17 | verified | Layer-2 consonantal search |
| *le-minehu* / *le-minah* in 6:20 and 1:11–25 | verified | Layer-2 Hebrew |
| 6:22 formula and 7:5 with YHWH | verified | Layer-2 English/Hebrew |
| Core claim 0010 statement: "Genesis 6-9 and the Book of the Watchers put destruction and rescue under one authority" | verified | `core-origin/model/claims/woh-claim-0010.json` 0.2.0 |
| 0010 records the TBWTT and LWTE motives side by side | verified | 0010 scope `includes[0]` |
| Decoded Reading: "the creators in exile" 6:2/6:4; *raʿ* → "the desire to progress", *raʿat* kept; "rocket", "stages", "a living cell of each" | verified | `decoded/decoded-verses-6-9.txt` |

## Founder escalations

### 1. ETTMTTP 2:104 and 2:123 (and LWTE 1:18) kept out of 6:1–4

**Issue:** The canon map lists them on 6:1–2 and 6:4, flagged `sensitive`. They describe the descent of the people of Israel from the unions. The glossary's `benei-ha-elohim` note says this material "belongs in a Meaning note after editorial review".

**Coordinator ruling:** They stay out. LWTE-1:18 also stays out.

**Recommendation:** Confirm. If the founder wants the descent statement in the lens, the place is a single labelled framework segment in N 6:1–4 p2, quoting ETTMTTP 2:104 verbatim. It should not go in a Meaning card.

### 2. TBWTT 2:62, second sentence, kept out of chapter 6

**Issue:** "Inside there was, besides Noah, a couple of each human race of the Earth." It concerns who landed, not the instructions of 6:18. 2:62 is cited in chapter 6 only for the three stages.

**Recommendation:** Confirm. The sentence belongs with the landing (Genesis 8) or the Table of Nations (2:68 on the races replaced), if anywhere.

### 3. Speculative LWTE-1:47 segment cut (was N 6:13–22 p2s5)

**Text cut:** "Raël's own commentary in *Let's Welcome the Extraterrestrials*, which is not dictated canon, suggests how a boat could enter the story: wooden boats in the ports “had been carried by the enormous tidal waves at the time of the huge explosions”, and survivors finding their remains could take them for the vessel in which humans were saved. Applying this to the wording of Genesis 6:14 goes beyond what he says."

**Honest?** Yes. The quotation is verbatim, the label is right and the disclaimer is true.

**Needed?** No.
- LWTE 1:47 is author opinion about physical wreckage near Ararat. It says nothing about the text of Genesis.
- The segment rested only on that opinion and then went a step beyond it.
- The clash it addressed (gopher wood, pitch) is already handled as glossary ruling 6 asks: M 6:14–15 says the Messages do not explain these boat details, and N p2s4 lists them.
- Cutting it leaves chapter 6 with no speculative segment.

**Options:** A. Cut (done). B. Restore the text above unchanged, labelled speculative with author-opinion standing.

**Recommendation:** A.

### 4. Naming at 6:9 and in 6:2/6:4

Applied as the coordinator ruled; the founder confirms on the form.
- M 6:9 has "those who came from the sky".
- "the creators in exile" covers the sons of the Elohim.

## Errata (not edited; for the relevant tracks)

1. **TBWTT translation track, 2:54.**
   - The French begins « (...) quand les fils d'Elohim… »; the project's English begins "«When the sons of Elohim…" with no "(…)".
   - The English hides the canon's own cut of the Nephilim clause.
   - Suggested fix: "«(…) When the sons of Elohim came in unto…", as 2:59 and 2:61 already do.
   - N 6:1–4 p4s2 states the discrepancy as it stands.
2. **Canon map, 6:6–8 entry.**
   - LWTE-2:27, the exiles' reason for choosing Noah, is listed only under 6:13–22. Chapter 6 cites it at N 6:5–8 p4s3 (verse 8).
   - LWTE-2:26 is listed under 6:6–8 and is not used.
   - Suggested fix: add LWTE-2:27 (opinion) to the 6:6–8 entry. The validator does not require it.
3. **Decoding glossary, `benei-ha-elohim` notes.** "That belongs in a Meaning note after editorial review" (ETTMTTP 2:104/2:123) should be updated to match the coordinator ruling, if the founder confirms item 1.
4. **Core claim 0010 (0.2.0), outside this track.**
   - The record lists LWTE 2:25–28 with `role: canonical_basis` and calls the two motives "the two canon accounts".
   - Under ADR 0018, LWTE is author opinion.
   - The lens follows ADR 0018: LWTE is cited only with author-opinion standing and labelled inferred. The note says only that 0010 "records both motives side by side".
   - A core revision may want to align the record's wording.
5. **Layer 2.** No errata found in Genesis 6.
