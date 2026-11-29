# Genesis 7 lens: editor report

Lens file: `genesis-woh/lenses/chapter-7.json`, 0.1.0 (draft) → 0.2.0 (editor-review), schema 2.
Editor: claude-opus-5-5 (lens editor), 2026-11-28.
Layer 2 (`genesis-woh/chapter-7.json`), `canon-map.json`, `decoding-glossary.json` and all other glossaries are untouched. `decoded` stays `[]` on every passage (the coordinator builds it).
Validator: `python3 scripts/validate_genesis_lenses.py --core-catalog …/core-origin/model/catalog.json --glossary genesis-woh/lenses/decoding-glossary.json` → 0 errors. The 5 warnings concern pins in chapters 1, 4, 5 and 9, not chapter 7. Unit tests pass (57).

## Method

- Every assertion attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json`, French original and the project's English text: 2:14, 2:55, 2:58, 2:59, 2:60, 2:61, 2:62, 2:68, 2:76 (and 2:64 for context).
- Author-opinion passages were read in `lets-welcome-the-extraterrestrials/chapter-1.json` and `chapter-2.json`, English and French: LWTE 1:48, 2:25–28.
- Every quotation in curly quotes or guillemets was matched by script against the canon files, LWTE, layer 2 (Genesis 2, 6, 7), the Rashi texts and the project's Atrahasis and Gilgamesh translations. The only strings that did not match were glosses ("seven seven", "expire", "to be strong, prevail", "a man and his wife", "the ark rose above the earth"), the decoded Reading of 7:18, and two King James quotations, which were checked separately (see the table).
- Hebrew claims were checked against the pointed text and transliteration in layer 2 (2:7, 6:7, 6:9, 6:15, 6:17, 6:19, 7:1–24).
- Labels follow `.claude/rules/content.md` and the chapter 4–5 convention:
  - a sentence that reports canon content is `framework`;
  - a sentence about what a text contains, or about the lens's own method, is `direct`;
  - a retelling that only applies the lens naming or the rocket decoding is `inferred`.
- Core pins: `woh-claim-0010` 0.2.0, the current catalog version in the origin/main export. Its exclusions were checked:
  - no geological reading is bound to 0010;
  - no "Council decided the reset" wording appears;
  - no Mesopotamian–canon parallel of the two parties appears (ADR 0015).
- Naming:
  - YHWH is rendered "the creators".
  - The first *Elohim* in the chapter (7:9) is rendered "those who came from the sky", and 7:16 has "the Sky People".
  - "Elohim" does not occur in any Meaning unit.
  - The ark is "the rocket" in the Meaning, as in the chapter 6 and 8 drafts and the decoding glossary (6:14–9:18).
  - Boarding "two by two" stays literal (glossary ruling 7).
- Lessons from the chapter 4–5 reviewers were applied: quotations are verbatim, with the French where it matters; the house phrase "the project's English text" is used; the Meaning keeps the verse's own point; silence is stated plainly; scholarship is stated only as far as it could be checked.

## Coordinator rulings applied

1. **TBWTT 2:62, second sentence ("a couple of each human race of the Earth"), removed** from the 7:6–16 note. The note no longer quotes 2:62. The eight-person list of 7:7 and 7:13 stays, now without the contrast. This is a founder item (below).
2. **ETTMTTP 2:23 removed** from the 7:21–24 note. The canon map places it at 8:15–19, and the chapter 8 draft uses it there.
3. **Speculative breakup-dating segment cut** (was 7:17–20 note p3s3, with LWTE-4:34). The segment repeated the signed-off Genesis 1 day-3 note in substance. The framework segment on the single continent stays (TBWTT 2:14, 2:58). Its `coreClaim` 0010 was dropped, because 0010 excludes the geological reading and the segment rests on the canon refs alone. No speculative segment remains in chapter 7. The cross-reference in the Gen 1 day-3 note is a founder item (below).
4. **"Watching from orbit"** is absent, as the writer left it. The Meaning keeps to the canon's own words: "was to orbit the Earth during the cataclysm" and "life was preserved a few thousand kilometers above the Earth".

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`.
- `lens.coreClaims` unchanged (0010 at 0.2.0).
- `_lenses.json`: only row 7 was changed. The file was re-read immediately before writing, and rows 6, 8 and 9 were left as found (row 6 already showed editor-review 0.2.0 from the parallel editor).

### The command to enter (7:1–5)

- **M 7:1.**
  - "into the ark" → "into the rocket", for consistency with the rest of the chapter and with chapters 6 and 8.
  - The sentence "In the Messages the ark is a rocket: the exiled creators, forewarned of the coming destruction, …" became verbatim fragments of 2:58: "it was the exiles, “forewarned of the matter”, who “had asked Noah to build a rocket”".
  - "forewarned of the coming destruction" was a paraphrase.
- **M 7:2–3.** "across the earth" → "on the face of all the land" (layer 2).
- **M 7:4.** Removed "the authorities of the distant planet". The canon names no authorities; it says "they decided, from their distant planet". Now: "the decision was taken on the distant planet: “to destroy all life on Earth by sending nuclear missiles”" (verbatim).
- **M 7:5.** "commanded" → "had commanded" (matches the chapter 6 draft, 6:22).
- **N p1s1.** The draft quoted "dangerous in the eyes of the distant planet" as if scientific progress were the subject. In 2:55 the subject is "All this", the creators' unions and their children. The quotation now runs on verbatim: "was becoming dangerous in the eyes of the distant planet. Scientific progress was enormous on Earth, and they decided to suppress their creation".
- **N p1s3.**
  - Removed "authorities".
  - The method sentence ("The Meaning keeps the verse’s single speaker …") was split into its own `direct` segment (p1s4), because it mixed a canon report with a description of the lens.
- **N p2s1.**
  - The draft wrote that "the pairs of clean animals are “a man and his wife”". In fact *ish ve-ishto* covers the clean and the unclean pairs of 7:2 alike. Corrected.
  - Added the ambiguity of *shiv’ah shiv’ah* ("seven seven": seven pairs or seven of each), with the King James "by sevens".
  - The source-critical sentence moved into its own segment.
- **N p2s2 (J/P).**
  - Softened to "Source critics commonly assign…".
  - The draft said 6:19–20 has the name *Elohim*. It does not (the name is at 6:12, 6:13 and 6:22). Now: "the two-of-each instruction (6:19–20) to the Priestly strand (P), which names God *Elohim*".
  - No standard reference is named: I could not check Speiser's or Wenham's assignments verse by verse.
- **N p2s4.** "The Messages say of the pairs" → "of the couple of each species", the canon's own wording.
- **N p3s1.**
  - "Noah alone is found righteous" → "Noah is righteous (*tsaddiq*) in his generation, as 6:9 already said". The verse does not say "alone".
- **N p3s2 (LWTE 2:27).**
  - Added the French.
  - The English "positive and non-violent" has no "positive" in the French (« ne sont pas violents … pleins d'amour et de fraternité »), so the French is given.
  - The segment stays `direct`, labelled author-opinion.
- **N p3s3.** "are calendar days" (an assertion) → "The Meaning keeps … as days: the reading of the creation days as ages covers Genesis 1:5–2:3 only."

### The boarding (7:6–16)

- **M 7:7–9.** "Ahead of the waters" → "Because of the waters of the deluge" (*mippenei*, layer 2).
- **M 7:10–12.**
  - "the waters came when the nuclear missiles … exploded" made a causal link the canon does not state. Now: "in their account the cataclysm was the explosion of the nuclear missiles sent from the distant planet". 2:58 has the missiles and "the explosion" (0010: no mechanism beyond the canon).
  - "the springs" → "all the fountains of the great deep" (layer 2).
- **M 7:13–15: direct → inferred.** The unit says "the rocket", which is a decoding.
- **M 7:16: framework (canon) → inferred (synthesis).** The "colossal task" quotation moved out of the Meaning. Chapter 6 uses it at 6:22, and the chapter 7 note keeps it once. The unit now retells the verse: "went in as the Sky People had commanded, and the creators shut Noah in."
- **N p1.**
  - 2:62 removed (ruling 1).
  - "Of the work of filling the rocket" → "Of the preparation", because the canon's "It" refers to the preparation (the cells), not to boarding.
  - Eight-person segment kept, reworded "names eight people on board".
- **N p2s1.** "Source critics take" → "Source critics commonly explain".
- **N p3s2.** Trimmed. The full tidal-wave sentence now appears once, in the 7:21–24 note.
- **N p3s3 (Mesopotamian durations).**
  - Quotations made verbatim with line breaks: "For seven days and seven nights / the Flood went on" and "For six days and seven nights / the wind blew".
  - Added "When the seventh day arrived".
  - No line numbers are given (see the table: the project's Atrahasis numbering and the Gilgamesh apparatus disagree).
- **N p4s1.** "as everywhere in Genesis 1–11" was inaccurate: YHWH appears only from 2:4. Now "as throughout these chapters".
- **N p4s2.** The draft had Utnapishtim "hand the sealing of the boat to the boatman". The project text is "For the sealing-up of the boat, / to Puzur-Amurri the boatman / I handed over the palace together with its goods". Now: "for the sealing-up of the boat he hands his palace to the boatman Puzur-Amurri".
- **N p4s3.** "loading" → "preparing", as in p1.

### Lifted above the earth (7:17–20)

- **M 7:17.**
  - Dropped "The waters rose and lifted the rocket", which the canon elides with "(…)" and contradicts.
  - Dropped "while the cataclysm passed below", an addition.
  - The unit keeps the verse's point (the forty days, the rising waters, the ark rising) and the canon's reading. 2:60 added to `canon`.
- **M 7:18.** "Here the verse and the Messages part" (an idiom) → "the verse has the ark go on the face of the waters. The Messages exclude that picture: …".
- **N p1s2 (new, direct).**
  - The French of 2:59 uses the intransitive « s’éleva », and the comment of 2:60 repeats it.
  - The printed « audessus » is kept, because a verbatim quotation keeps the printed form (erratum below).
- **N p1s3.**
  - The draft said the quotation "leaves out what stands between “the ark” and “was lift up”". It leaves out the words before "the ark" ("the waters increased, and bare up") and between ("and it"). Now: "leaves out the words around “the ark”".
  - The King James quotation was verified.
  - The sentence now opens "The project’s English text quotes the King James wording".
- **N p1 old s3 cut.** "When the explosion took place, life was preserved …" duplicated M 7:17.
- **N p2s2 split.** The canon segment (`framework`) is now separate from the Reading-method sentence (`direct`).
- **N p3s2.** `coreClaim` 0010 removed (0010 excludes the geological reading).
- **N p3s3 (speculative) cut** (ruling 3).

### All flesh perished (7:21–24)

- **M 7:23.**
  - "which in the Messages had orbited the Earth through the cataclysm" turned the canon's intention ("was to orbit") into a reported fact. Now: "In the Messages the rocket held a living cell of each species, from which each animal was later recreated" (2:58, 2:68).
- **M 7:24.** "right after their comment on the rising" was apparatus. Now: "In the Messages these were days of waiting: “Then it was necessary to wait until there was no more dangerous fallout.”"
- **N p1s1.** The 6:17 quotation is now verbatim with its capital: “Everything that is on the land shall perish”.
- **N p2s1.** The 2:68 sentence was cut; it now appears once, in the 7:1–5 note.
- **N p2s2 (ETTMTTP 2:23) cut** (ruling 2).
- **N p2s3 → p2s2 (LWTE 1:48).** Reworded so that it does not claim Raël cites the verse: "uses the survivors of this verse to argue …". The quotation is verbatim.
- **N p3s1.** "Source critics give" → "commonly give".
- **N p3s2.**
  - Dropped the 2:64 sentence (monitoring the radioactivity). That belongs to 8:1 and chapter 8 has it.
  - Added the French of the 2:60 sentence. Ref 2:64 removed.

## Label changes

| Unit | Old | New | Reason |
|---|---|---|---|
| M 7:13–15 | direct | inferred | Uses the "rocket" decoding; same as M 7:7–9 and chapter 6 6:18 |
| M 7:16 | framework (canon, 2:58, 0010) | inferred (synthesis) | Canon quotation moved to the note; the unit only applies the naming |
| N 7:1–5 p1s4 | (part of a framework segment) | direct | Method sentence split out |
| N 7:17–20 p1s2 | — | direct (new) | French wording of 2:59–60 |
| N 7:17–20 p2s3 | (part of a framework segment) | direct | Reading-method sentence split out |
| N 7:17–20 p3s2 | framework + 0010 | framework, no coreClaim | 0010 excludes the geological reading |
| N 7:17–20 p3s3 | speculative | cut | Coordinator ruling 3 |
| N 7:21–24 p2s2 | framework (ETTMTTP 2:23) | cut | Coordinator ruling 2 |

Counts after the edit: 15 Meaning units (10 framework, 4 inferred, 1 direct); 35 note segments; 0 speculative.

## Writer's items resolved

1. **2:62 race sentence.** Removed (ruling 1).
2. **ETTMTTP 2:23.** Removed (ruling 2).
3. **Breakup dating.** Cut (ruling 3).
4. **"Watching from orbit".** Absent (ruling 4).
5. **J/P assignments.** Softened to "commonly", with no named reference. The draft's factual slip about *Elohim* in 6:19–20 was corrected.
6. **Atrahasis and Gilgamesh XI.** Verified against the project's translations. Line numbers were dropped, and the Puzur-Amurri wording was corrected.
7. **Rashi.** All four comments were verified on Sefaria (Rosenbaum–Silbermann; see the table).
8. **French of 2:60, « audessus ».** Kept as printed in the one quotation that uses it; listed as an erratum.

## Verification table

| Item | Status | Basis |
|---|---|---|
| TBWTT 2:55, 2:58, 2:59, 2:60, 2:61, 2:68, 2:14 quotations (EN) | verified | `the-book-which-tells-the-truth/chapter-2.json`, word for word (scripted check) |
| French: « ils décidèrent de supprimer leur création », « l’arche (...) s’éleva au-dessus de la terre », « qu’elle s’éleva audessus de la Terre et non pas sur les eaux », « Ensuite il fallut attendre qu’il n’y ait plus de retombées dangereuses » | verified | Same file, French `text` |
| LWTE 2:27 (EN + FR) and 1:48 (EN) | verified | `lets-welcome-the-extraterrestrials/chapter-1.json`, `chapter-2.json` |
| Layer-2 quotations (6:17, 7:7, 7:9, 7:10, 7:11, 7:13, 7:16, 7:22, 7:23) | verified | `genesis-woh/chapter-6.json`, `chapter-7.json` |
| Hebrew: *ish ve-ishto* (7:2 ×2), *zakhar u-neqevah* (6:19, 7:3), *shiv’ah shiv’ah*, *tsaddiq* (7:1; 6:9), *machah* (6:7, 7:4, 7:23), *tehom rabbah*, *arubbot ha-shamayim*, *vayyisgor YHWH ba’ado*, *vayyis’u et-hattevah*, *vattarom me’al ha’arets*, *vattelekh hattevah al-penei hammayim*, *gavar* (7:18, 19, 20, 24), *gava’* (6:17, 7:21), *nishmat ruach chayyim* / *nishmat chayyim* (2:7), *vayyisha’er akh-noach* | verified | Layer-2 pointed text and transliteration |
| Ark height 30 cubits (6:15); 150 days at 8:3; 7th month 17th day at 8:4 | verified | Layer 2 |
| KJV 7:2 "by sevens"; KJV 7:17 "the waters increased, and bare up the ark, and it was lift up above the earth" | verified | bible-api.com, KJV |
| Rashi on 7:7 (Genesis Rabbah 32:6), 7:16 (plain sense), 7:17 (eleven cubits, Genesis Rabbah 32:9), 7:20 (Yoma 76a) | verified | Sefaria API, Rosenbaum–Silbermann translation; quotations verbatim |
| Atrahasis: "brought pitch to seal his door", "When he had bolted his door", "For seven days and seven nights / the Flood went on" | verified | `atrahasis-woh/chapter-3.json` (ATRA-WOH-III:ii.29–30, III:v.34–35; file is 1.0.0-rc1, reviewer-approved, not yet stable) |
| Gilgamesh XI: "I entered the boat and sealed up my doors", Puzur-Amurri lines, "For six days and seven nights / the wind blew", "When the seventh day arrived" | verified | `gilgamesh-woh/tablet-11.json` (GILG-WOH-11:90–93, 125–127; stable 1.0.0) |
| Line numbers for these Mesopotamian lines | not given | Project Atrahasis numbers the seven-day line III v 34. The Gilgamesh apparatus (GILG-WOH-11:125) cites it as "Atrahasis III.iv.24-25". Project Gilgamesh line numbers may not match George 2003. |
| J/P assignment of 6:19–20, 7:1–5, the doublet 7:7–9 / 7:13–16, the 40 / 150 days | editor's knowledge | Standard documentary analysis; phrased "commonly"; no reference named |
| Clean/unclean laws in Lev 11, Deut 14; she'erit from sha'ar | editor's knowledge | Standard |
| Canon silent on the seven pairs, the clean animals, the door, verse 11 and the rain | verified | TBWTT ch. 2, ¶¶54–68 read in full |

## Founder escalations

### 1. TBWTT 2:62 kept out of Genesis 7 (coordinator ruling)

**Issue:** 2:62 says that inside the landed rocket there was "besides Noah, a couple of each human race of the Earth". The writer set this against Genesis's eight people.

**Applied:** Removed from chapter 7, in the spirit of the 2:25 ruling. The eight people of 7:7 and 7:13 stand alone.

**Consistency:**

- The chapter 8 draft quotes the same sentence at M 8:4.
- The canon map's 7:1–16 entry lists 2:62 as `alludes`, with the note "A couple of each human race aboard".
- Both need the same ruling.

**Recommendation:** Confirm. Apply the same ruling at 8:4, and revise the map note when the map is next bumped.

### 2. Breakup-dating segment cut; Gen 1 cross-reference

**Issue:**

- The stable Genesis 1 day-3 note says the Wheel of Heaven reading "dates the breakup to the Flood strike (see Genesis 7)".
- With the speculative segment cut, Genesis 7 has the strike (2:58) and the single continent "submerged", but no discussion of the dating.
- "(see Genesis 7)" then points to the Flood account, which still reads correctly.

**Options:**

- **A.** Keep the cut. Gen 1 stays as signed off.
- **B.** Restore the segment in Gen 1's exact wording, with LWTE-4:34 as author opinion.

**Recommendation:** A.

### 3. Speculative entries

None remain in chapter 7. No speculative sign-off is needed.

## Layer-2 and source errata (not fixed here; for the translation track)

1. **Genesis-WoH 7:20 `notes.official`** says: "Rashi reads the symmetry: the ark sat in the water at half its height — fifteen cubits submerged, fifteen above the surface". This is wrong.
   - Rashi on 7:17 and on 8:4 has the ark eleven cubits deep (after Genesis Rabbah 32:9 and 33:7).
   - Rashi on 7:20 says only "above the summits of all the mountains when once the waters reached the level of the mountains" (Yoma 76a).
   - The half-height reading should be removed or re-attributed after checking.
2. **TBWTT 2:60, French `text`:** « audessus » should be « au-dessus » (2:58 and 2:59 have the hyphen). This is probably a lost line-break hyphen. The lens quotes it as printed.
3. **Gilgamesh-WoH XI:125 commentary** cites "Atrahasis III.iv.24-25" for the seven-day line. The project's Atrahasis gives that line as ATRA-WOH-III:v.34. One of the two numberings needs aligning (core 0010's revision triggers already ask for an edition alignment of Atrahasis).
4. **Genesis-WoH 7:21 note** calls *gava’* "the verb of quiet death". The patriarch parallels are correct, but the reading of a "peaceful" register is interpretive. It is not an erratum; it is noted for a future layer-2 pass.
5. **Canon map 7:1–16:** the 2:62 ref note ("A couple of each human race aboard") needs revisiting under escalation 1. The map is not edited here.
