# Chapter 3 Editor Report

**Book:** Zohar (ZHR-WOH), pass 1: Idra Rabba, Sulam §§1–71 (Zohar III 127b–130b)
**Copy text:** Toronto, Fisher Library, Friedberg MSS 5-015 (early 15th c.), fols. 263v–266v
**Editor pass:** 2026-12-05 (claude-opus-5-5)
**Status at end of pass:** `editor-review`, version `1.0.0-rc1`

## Summary

- All 95 editorial questions are resolved: they are folded into overlay entries, or decided in the note on the unit. The decisions that need the founder are listed below.
- A new overlay, `zohar-woh/_translation-glossary.json` v1.0.0, has 22 entries: 21 `direct` and 1 `speculative` (apparatus only).
- There are no new central entries. The proposals file `work/central-glossary-proposals.json` holds appliesTo extensions with short Zohar addenda for the 10 central entries the chapter cites. It gives the full modified entry objects. Suggested central version: 6.5.0.
- `notes.official` is written for all 72 units. `commentary` is left empty, because the reader renders `notes.official`.
  - §0 holds the chapter introduction: the dating (Castile, c. 1280–1300, Moses de León and his circle; the ascription to R. Shimon bar Yoḥai reported as tradition) and the only TBWTT-5:51 citation.
  - §7 states the irreducible difference: in the Zohar, *Elohim* names a divine gradation within one God.
  - §44 explains the eye-skip.
- The English is changed in 5 units, each governed by an overlay entry:
  - §§10, 55 and 59: the names Israel and Joseph (`personal-names-zohar`).
  - §39: "Elohim understands" without the article (`elohim-divine-gradation-zohar`).
  - §§60–61: *ramin* rendered "cast" and "cast down" (`ramin-thrones-cast-dan-7-9-zohar`).
  - All other manuscript readings are kept as the Translator drafted them. No `text` field was changed.
- Lens discipline:
  - The notes have no `framework` label.
  - No note presents the Zohar as encoding the Elohim hypothesis.
  - The one comparison with the hypothesis (§12) is labelled speculative. Following ADR 0021, it presents the hypothesis as adopted and revisable and names Raël's account as one source.

---

## Speculative entries requiring sign-off

### `kings-of-edom-earlier-creations-comparison-zohar`

**Source:** Idra Rabba §§10–12. The Ancient One "engraved and measured" kings on a curtain (*parsa*), and they "did not endure" (*la itqayyemu*) until he set them aside. The kings are those of Gen 36:31.
**WoH choice:** apparatus only, in the note on §12. It governs no English. The note sets the image beside the hypothesis's idea that earlier attempts at designing life were abandoned before one succeeded (Raël's account, TBWTT-4:49 and 5:64; these are cited in the glossary rationale, not in the reader note). The note also says three things: the likeness is one of structure only; the Idra speaks of configurations within the Godhead; and nothing in the text points to the hypothesis.
**Why speculative:** no single source makes the link. The Zohar describes emanations within one God before the "balance". The older rabbinic motif (Genesis Rabbah 3:7, worlds built and destroyed) and the later Lurianic "breaking of the vessels" are part of the reception and are stated in the note on §11 as `direct`. The step to the parent-civilization hypothesis is the project's own synthesis. Plan §6 lists this comparison and requires the label `inferred` or `speculative`.
**Recommendation:** ship as a labelled, apparatus-only note. Drop it if the founder prefers this chapter without any lens note. Dropping it needs only the second paragraph of the §12 note and the entry to be deleted.

---

## Decisions for the founder

### Rendering of the divine-name sign ∴ (`divine-name-sign-zohar-manuscript`)

**Issue:** the scribe never writes the four letters. He uses a sign of three points with a hook, which occurs in 20 units.
- At §57 (Ps 44:24) the sign stands where the Masoretic text has *Adonai*.
- At §67 (Ezek 37:9; Masoretic *Adonai YHWH*) the sign has a different, doubtful form, like the letters *gw*.

**Options considered:**
- **(A) YHWH (recommended, as drafted).** "YHWH [?]" at §67, with notes at §1, §57 and §67.
- (B) Yahweh, the house rule for biblical YHWH in site prose.
- (C) the LORD, the convention of English Zohar translations.
- (D) [the Name], which marks the sign as a sign.

**Weighing:**
- **For (A):** every Library Bible translation renders the Tetragrammaton "YHWH", and the Idra's quotations are those same verses. YHWH also does not vocalise a name the scribe deliberately leaves unwritten.
- **Against (B):** the house rule governs site prose, where the project identifies YHWH with a member of the Elohim. Carrying a vocalised "Yahweh" into the Zohar would bring that identification into a text where the Name designates a configuration of the one God (in Zoharic usage chiefly Ze'ir Anpin / Tif'eret). That would blur the irreducible difference the notes must state.
- **Against (C):** "the LORD" hides which name stands in the verse, and that matters at §§57 and 67.
- **On (D):** it is the most diplomatic option, but it reads badly in about 30 quotations.

**Why escalating:** the choice touches a house terminology rule. Any of the options can be applied mechanically.

### Biblical names (`personal-names-zohar`)

The draft mixed two systems: Yisra'el and Yosef inside quotations that have central entries, but Israel, Jacob, Abraham and Solomon elsewhere. In this text the Zohar comments on the name right after quoting it. At §59 the draft read "In thee will Yisra'el bless": Israel above. Two spellings in one sentence suggest two referents. The Editor therefore ruled usual English forms for biblical names throughout this book, as in English Zohar scholarship. The Idra's rabbis are transliterated (Rabbi Shimon, Elazar, …). This is confined to this book, and the Bible translations are unchanged. **Recommendation:** confirm.

### Elohim without the article at §39 (`elohim-divine-gradation-zohar`)

Job 28:23 is poetry, and in Hebrew the subject has no article and takes a singular verb. In the Idra it names one divine face (Ze'ir Anpin). The draft's "The Elohim understands" also clashed with the house rule that "the Elohim" takes a plural verb. The English now reads "Elohim understands its way". Deut 6:5 at §7, "YHWH your Elohim", is unchanged. **Recommendation:** confirm.

### *Ramin* at §§60–61 (`ramin-thrones-cast-dan-7-9-zohar`)

The central Daniel entry fixes "thrones were set", and WoH Daniel has "placed". The Zohar reads *ramin* as "cast down" ("the first throne is *ramin*, which has no rule"). Keeping "set" would make §61 say the opposite of the Zohar's reading. The English now reads "thrones were cast [ramin]" (§60) and "The first throne is cast down [ramin]" (§61). The Daniel translation is not touched. **Recommendation:** confirm. The proposals file records the exception in the central Daniel entry.

### The §§44–45 eye-skip (as instructed; recorded for sign-off)

The manuscript passes from "the second white" (*ḥiwwara tinyana*) to the third white's verb *lahiṭ*. It loses the received text's second-white clause: "shines, goes up and goes down, and strikes and brings forth three other lamps, called Netsaḥ, Ḥesed and Tif'eret, and they blaze in perfection, in joy". It also loses "the third white". As a result, §44 is only "The second white", and §45's actions fall to the second white. The English translates the manuscript. The note on §44 gives the missing words, names the cause (homoeoteleuton) and cites the collation for §§43–45. The note on §45 points back to it. Nothing is supplied in the English, and no `witness_secondary` fill is used. **Recommendation:** confirm. This follows the oldest-witness rule.

---

## Unresolved editorial questions

None of the 95 questions is left unresolved. The items below are readings the Editor kept as transcribed but would like the Reviewer to re-check on the image, because the sense turns on one letter:

### `ZHR-WOH-3:71`

**Issue:** the transcription reads *itḥannun* with *n* ("shown grace [?]", three times). The received text reads it with *z*, *itḥazun* "seen", and *z* and *n* look alike in this hand. With *z*, the sentence matches §31 ("seen and not seen").
**Options considered:** (A) keep *n* as transcribed (current); (B) re-read as *z* if the image allows.
**Why escalating:** this is a palaeographic question for the referee, not an editorial one.

### `ZHR-WOH-3:56` and `ZHR-WOH-3:64`

**Issue:** two numerals are doubtful. At §56 the group *b?g?* could mean "in three" or be the numeral "two"; the received text has "in two colours". At §64 the numeral *r?'* / *d'* could be "four [?]".
**Why escalating:** as for §71.

### `ZHR-WOH-3:0`

**Issue:** the scribe's heading, *nagida* "prince" (doubtful letter), and the name *Miqshah*.
**Options considered:** translate it as unit 0 (current), or move it to a chapter-level field.
**Why escalating:** this is a data-model choice for the orchestrator. The Editor kept it as unit 0, because its note carries the chapter introduction.

### Older witnesses (open checks O8, carried forward)

Paris BnF héb. 839 (14th c.) and Escorial G-I-15 are older than Friedberg 5-015 but were not reachable. If either holds §§1–71 complete, it outranks the copy text under the oldest-witness rule.

---

## Disposition of the 95 editorial questions

**Lexical and convention questions (Q0–Q23):**

- **Q0 ∴** → `divine-name-sign-zohar-manuscript`; YHWH kept; escalated (above).
- **Q1 Attiq forms** → `attiqa-attiq-yomin-ancient-one-zohar`; the English titles are kept and transliterated in the notes; a central appliesTo extension is proposed.
- **Q2–Q3 Arikh / Ze'ir Anpin** → `arikh-anpin-long-face-zohar`, `zeir-anpin-small-face-zohar`; normalised spelling; the manuscript's *appin* is reported; §19 forms kept.
- **Q4 gulgalta** → `gulgalta-skull-zohar` ("skull").
- **Q5 moḥa / qeruma** → `moha-brain-qeruma-membrane-zohar` ("brain", "membrane").
- **Q6 kings of Edom** → `kings-of-edom-zohar-reading` (direct, literal vocabulary; *parsa* "curtain" kept apart from the parasang) plus the speculative comparison entry.
- **Q7 tiqqun** → `tiqqun-arrangement-zohar` ("arrangement(s)", "arrange").
- **Q8 lamps** → `botsinin-lamps-hod-hadar-hedvah-zohar` ("Majesty, Splendour and Joy").
- **Q9 spirit** → `rucha-spirit-nose-section-zohar`.
- **Q10 Book of Concealment** → `sifra-di-tseniuta-book-of-concealment`.
- **Q11 ratson** → `ratson-favour-forehead-zohar` ("Favour" / "a time of favour").
- **Q12 Elohim** → `elohim-divine-gradation-zohar`; §39 anarthrous; the difference is stated at §7.
- **Q13 names** → `personal-names-zohar`; text changed at §§10, 55, 59.
- **Q14 Hebrew markers** → `hebrew-quotations-and-markers-zohar` (as drafted).
- **Q15 capitals** → lower case kept for wisdom, judgment and mercy; names and titles capitalised (recorded in the notes).
- **Q16 Ps 119:126** → `et-laasot-ps-119-126-zohar` (m. Berakhot 9:5).
- **Q17 bedolḥa / bedolaḥ** → as drafted (`hebrew-quotations-and-markers-zohar`); note on §17.
- **Q18 Gen 49:22** → wording kept with [ʿalei ʿayin]; the Zohar's "over the eye" reading and b. Berakhot 20a are in the note.
- **Q19 Isa 48:9** → "I restrain [eḥtom]" kept; the pun is explained at §70.
- **Q20 ramin** → `ramin-thrones-cast-dan-7-9-zohar`; text changed at §§60–61.
- **Q21 be-tuqpi** → "on my bosom" kept; the literal sense is in the note.
- **Q22 pardashqa** → `nose-vocabulary-pardashqa-zohar` (transliterated; the uncertainty is stated).
- **Q23 heading** → unit 0 kept (see above).

**Manuscript-reading questions (Q24–Q94):**

- All 71 are resolved under `manuscript-readings-convention-zohar`. The manuscript is translated as written, and every difference of substance is stated in the note on its unit, with the received reading. Marginal corrections are in [ ], and variant glosses are not adopted.
- The Translator's default was taken in every case. The points of note:
  - Q36 (§13): the probable corruption of "hidden two thousand years" is explained.
  - Q41 (§18): the count of nine sides against thirteen is noted.
  - Q54 (§31): *leih* for *leit* is noted, with a cross-reference to §§49 and 56.
  - Q55 (§32): the long omission, including the naming of Ze'ir Anpin as YHWH, is noted.
  - Q59 (§36): "the cup" is a probable slip, not in the collation list.
  - Q62 and Q84 (§§39, 61): homoeoteleuton omissions.
  - Q67–Q68 (§§44–45): the eye-skip (above).
  - Q90 (§67): the doubtful sign.
  - Q94 (§71): flagged for re-check.

---

## Glossary changes for review

### Central glossary (proposed only; `work/central-glossary-proposals.json`)

These are modifications: an appliesTo extension plus a rationale addendum. wohChoice and claim_type are unchanged in every case.
- `ancient-of-days-attik-yomin-dan-7-9-cross-corpus`: +17 units (ZHR-WOH-3:5 … 71).
- `elohim-as-translation`: +3:7, 3:39.
- `edom-kings-before-israel-monarchy-documentary-anchor`: +3:10, 3:12.
- `ruach-arba-ruchot`: +3:67, 3:68.
- `ben-porat-yosef-textual-philological-crux-irrecoverable-gen49`: +3:55.
- `daniel-7-throne-vision-completes-four-tradition-wire-cross-corpus`: +3:37, 3:60, 3:61 (with the *ramin* exception).
- `bi-nishbati-divine-self-oath`: +3:59.
- `chesed-v-emet-steadfast-love-and-truth`: +3:33.
- `kesef-over-la-socher-merchant-weight-bullion-formula`: +3:15.
- `mannah-bread-from-heaven-ex-16-quranic-and-nt-cross-corpus-with-disavowals`: +3:17.
- Add `arc` to `sourceLanguages`. Suggested version: 6.5.0 (minor). Use 7.0.0 if rationale addenda count as modifications.

### Per-translation overlay (`zohar-woh/_translation-glossary.json`, new, v1.0.0)

- Added, `direct`:
  - `manuscript-readings-convention-zohar`
  - `divine-name-sign-zohar-manuscript`
  - `hebrew-quotations-and-markers-zohar`
  - `personal-names-zohar`
  - `idra-assembly-zohar`
  - `et-laasot-ps-119-126-zohar`
  - `attiqa-attiq-yomin-ancient-one-zohar`
  - `arikh-anpin-long-face-zohar`
  - `zeir-anpin-small-face-zohar`
  - `gulgalta-skull-zohar`
  - `moha-brain-qeruma-membrane-zohar`
  - `tiqqun-arrangement-zohar`
  - `kings-of-edom-zohar-reading`
  - `sifra-di-tseniuta-book-of-concealment`
  - `ratson-favour-forehead-zohar`
  - `elohim-divine-gradation-zohar`
  - `botsinin-lamps-hod-hadar-hedvah-zohar`
  - `hiwwara-whites-of-the-eye-zohar`
  - `rucha-spirit-nose-section-zohar`
  - `nose-vocabulary-pardashqa-zohar`
  - `ramin-thrones-cast-dan-7-9-zohar`
- Added, `speculative`: `kings-of-edom-earlier-creations-comparison-zohar` (apparatus only; sign-off required).

---

## Post-review changes (2026-12-05)

The Reviewer approved with changes (`chapter-3-reviewer-report.md`). The image re-check (`work/recheck-2026-12-05.json`) corrected the transcription at §§0, 56, 64 and 71 before this pass. No `text` field was changed by the Editor.

- **R1 (§45 note):** removed the wrong claim that the seventh lamp is Tif'eret and was lost. The note now says that in the received text the seventh lamp comes after the six lamps of the first and second whites, while the manuscript has named only three (§43), so the count does not add up (compare §18).
- **R2 (§12 note):** the comparison now attributes the account ("Raël's *The Book Which Tells the Truth* reports …"), uses the source's word "failed", and cites TBWTT-4:49 and TBWTT-5:64 in the reader note. Optional O3 adopted: "investigates" replaces "holds as adopted and revisable". The overlay entry's wohChoice is updated to match.
- **R3 (§§39, 44, 61 notes):** "the scribe's eye" → "a copyist's eye (in this copy or its exemplar)". The Vat. ebr. 186 result is pending with the orchestrator.
- **R4 (§71 English and note):** "are called [?]" → "[doubtful word]"; the note gives *itqerun*, *itbaqqaran* and the received *mitdabqan*.
- **R5 (§1 English and note):** "[One who cries out?] every day is calling"; the note gives the lexical basis (*rmy*, *rami qala*; alternatively "the one on high").
- **R6 (§29 English and note):** "[would you think? Rather?]", marked as a conjecture on doubtful letters.
- **R7 (§0 note):** "his companions (nine in the received text; this manuscript names eight, §4)".
- **R8 (§71 English and note):** "they are seen and not seen, and the master of masters, and they are not seen by all"; the note gives *itḥazun* (re-check) and the link to §31.
- **R9 (§56 English and note):** "within [?] colours"; the note gives *be-go* (medium confidence), the received *be-terei*, and the unadopted marginal variant.
- **R10 (§64 note):** the numeral is *d'* "four" (re-checked, medium confidence). The English is unchanged.
- **R11 (§0 English and note):** "[?]" after "prince" removed, and the note's doubtful-letter sentence deleted.

**Overlay** → v1.0.1. Two entries changed; no claim_type or appliesTo change:
- `kings-of-edom-earlier-creations-comparison-zohar`: wohChoice updated (R2).
- `manuscript-readings-convention-zohar`: wohChoice and rationale updated (R3–R6).

**Chapter:** status `awaiting-human`, version `1.0.0`; reviewer `claude-opus-5-5`, reviewedAt `2026-12-05`; `reviewerReport` filled.

**Still for the founder:**
- sign-off on the speculative §12 entry;
- the ∴ → YHWH decision.

Optional items O1, O2 and O4–O10 were not applied.
