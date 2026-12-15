# Chapter 1 Editor Report

Memphite Theology, the Shabaka Stone (BM EA 498), the whole stone: 96 lines, read on Breasted's 1901 facsimile with Erman 1911 as an identification aid.
This is the program's first Egyptian text.
Editor pass: 2026-12-15, claude-opus-5-5 (editor).

- Chapter: `chapter-1.json`, now `1.0.0-rc1`, status `editor-review`.
  The central glossary is pinned at `6.5.0` and is not modified.
  The new overlay `_translation-glossary.json` is at `1.0.0`.
- Editorial questions: all 105 are resolved.
  Each one is folded into an overlay entry or escalated below, and the array is now empty.
- Notes: `notes.official` is written on all 96 lines.
  The `commentary` field stays empty.
  Wherever a reading rests on the Editor's or the Translator's judgement rather than on a checked lexicon or edition, the note ends with a *For the Egyptologist.* paragraph.
- English changed on 11 lines: 11b, 13c, 48, 52a, 53, 54, 55, 56, 57, 58, 59.
  Each change is governed by an overlay entry (see below).
- The `translit` and `signs` fields are unchanged.
- Status cannot pass `editor-review` until the Egyptologist review is done (founder ruling 2026-12-15).
- Lens: no entry carries the Wheel of Heaven lens, and none is `speculative`.
  The English renders a creation by Ptah through heart and tongue.
  `nṯr` is "god"; no Elohim reading and no canon comparison appears in the English or in the notes.

## Speculative entries requiring sign-off

None.

---

## Founder items

### F1. Translit order in two-file passages (52a, 53, 54, 55)

**Issue:** The Editor reads two-file passages right file first, because the signs face right (entry `two-file-reading-order-right-first-memphite-theology`, `inferred`).
The English now follows that order.
The `translit` fields of 52a, 53, 54 and 55 still give the files in visual left-to-right order: `(ns | ḥꜣty)`, `(Ḏḥwty | Ḥr)`, `(sp(t)y | ꞽbḥw)`.
The source file's own translit for 57 already puts the right file first.
So the translit is now internally inconsistent, and in four lines its order differs from the English.

**Options considered:**
- A: re-order the translit in `source-egy-1.json` and in the chapter (right file first).
- B: keep the visual order and rely on the notes.

**Why escalating:** The source file is the Translator/referee record, and the Editor does not edit source fields.
**Recommendation:** A, done by the source stage, so that source and chapter stay identical.

### F2. Col. 58: "the maker of all", not Atum (Q97)

**Entry:** `ir-tm-maker-of-all-col-58-memphite-theology` (`inferred`)
**Change:** The draft followed Erman: "Atum, who caused the gods to come into being, said (?) concerning Ptah".
The plate shows D4 X1 U15? followed directly by O34 of *sḫpr*, with no A40 (crop `adj/p3b/crops/57-58-s4.png`).
Every certain Atum on the stone (53, 55, 56) ends in A40.
D4 writes *ꞽr* "make".
The English now reads "'the maker of all (?), who caused the gods to come into being' was said (?) of (?) Ptah-Ta… (?)".
**Why escalating:** This is a substantive departure from both the draft and Erman.
It rests on the absence of a determinative and on U15, which is marked `?`.
**Recommendation:** ship as inferred; the Egyptologist should confirm the reading on a photograph.

### F3. Pairing of heart and tongue with Horus and Thoth (Q86)

**Entry:** `heart-tongue-horus-thoth-pairing-memphite-theology` (`inferred`)
**Decision:** The two files are kept in parallel and in reading order: 53 "heart | tongue", 54 "Horus | Thoth".
On the plate, heart and Horus are both in the right file, and tongue and Thoth both in the left.
The note states the resulting pairing, heart–Horus and tongue–Thoth, which is Breasted's equation (p. 50).
Erman's opposite pairing (p. 937) follows his typesetting, not the plate positions.
No gloss such as "(the heart)" is added to the English.
**Why escalating:** It is the central interpretive point of the text, and it rests on layout, not on an explicit statement.
**Recommendation:** ship as inferred.

### F4. Sentence boundary at 55/56 (Q91)

**Entry:** `ptah-section-syntax-cruxes-kept-visible-memphite-theology` (`inferred`)
**Options considered:**
- A: Erman: "(Shu and Tefnut) who bore (?) the Ennead".
- B: Breasted: "The Ennead formed the sight of the eyes …".
**Decision:** Both readings are shown in the English: "who bore (?) the Ennead (or, as a new sentence: The Ennead bore (?) …)".
The grammar of *ms.n* + noun favours B.
**Why escalating:** The signs cannot decide.
The Egyptologist (with Sethe 1928) should rule, after which the alternative can be dropped.

---

## Inferred entries (for review)

| Entry | Lines | Decision |
|---|---|---|
| `two-file-reading-order-right-first-memphite-theology` | 52a, 53, 54, 55, 57, 64 | The right file is read first. This gives "heart and tongue" (52a), "heart \| tongue" (53), "Horus \| Thoth" (54) and "teeth \| lips" (55, removing Erman's "mason's error") |
| `heart-tongue-horus-thoth-pairing-memphite-theology` | 52a, 53, 54 | See F3 |
| `sw-particle-and-pronoun-memphite-theology` | 6, 11b, 13c, 20b, 31b, 56, 57, 59–64 | Before a clause with its own subject, *sw* is the particle "so (?)" (11b and 13c changed from "he (?)"). Before a participle, "it is he (or: it) who" (56, 57). After a verb, it is the object "him". The referent in 56–57 is left open |
| `mdw-ntr-divine-word-memphite-theology` | 56, 59 | "divine word (?)", against Breasted's "hieroglyph" |
| `mtwt-seed-memphite-theology` | 55 | "seed (?)", against Breasted's "phallus" and Erman's "veins"; the determinative is D53? |
| `ms-bear-and-form-memphite-theology` | 6, 49b, 50b, 51a, 56, 58, 59 | "bore" with a parent as subject, "formed" for Ptah |
| `ir-tm-maker-of-all-col-58-memphite-theology` | 58 | See F2 |
| `ptah-section-syntax-cruxes-kept-visible-memphite-theology` | 48, 53, 54, 55, 56, 59, 61 | Alternatives shown in the English with "(or: …)": 48 "in (or: as) Ptah"; 53 "as (or: through)"; 54 "power over (or: in)"; 56 the sentence boundary; 59 "was content (or: came to rest)". At 61, statives are read instead of Erman's imperatives |
| `dedication-vocabulary-memphite-theology` | 1, 2 | "copied (?) … anew" (Erman p. 925), against "wrote anew" |
| `judgement-and-drama-vocabulary-memphite-theology` | 3–24, 29b, 31b, 62–64 | The ordinary senses of the words. "(I)" and "(my)" are supplied for the unwritten first-person suffix. *tꜣ* is "land" |
| `ptah-section-vocabulary-memphite-theology` | 49a–61 | "form (?)" for *t[?]t* (against "emanation" and "part"), "foremost (?)" for *ḫꜣt*, "conclusion (?)", "wrongdoing (?)", "granary (?)"; *ḥn?* is left untranslated |

Direct entries (13): the bracket convention; no restoration from the reading aids; refIds; divine and royal names; place names and epithets; *nṯr* and *psḏt*; *kꜣw* "kas"; *ḥꜣty*/*ꞽb* "heart"; *ns* "tongue"; *ḥmswt* left untranslated; *m-ꜥ=f* "with him"; *ḥtp* "content"; the lexical basis pending review.

### Ptah-section decisions at a glance

- **52a order:** "the heart and the tongue". The quadrat sets the tongue on the left and the heart on the right, and the stone's reading order is right first.
  This is less certain inside a single quadrat than in the long files.
- **53–54 pairing:** see F3.
- **55 *m-ꜥ=f*:** "with him" (`direct`).
  The signs are m + D36 + =f, and Erman's own type shows them.
  "Before him" (Breasted, Erman) needs another preposition.
- **55 *mtwt*:** "his seed (?)".
- **55/56 boundary:** see F4.
- **58–59:** in 58, "the maker of all (?)" is said of Ptah (F2).
  In 59, *sw ḥtp Ptḥ* is "So (?) Ptah was content (or: came to rest)".
  Breasted's "he united with Ptah" needs a preposition that is not written.
  The Thoth clause stays unread.
- ***sw*:** see the table above.
  Erman's Exkurs (p. 949) was checked on the page image.

---

## Unresolved readings and lines still uncertain

None of the 105 questions is left open, but the following lines remain uncertain, and their uncertainty is kept visible in the English.

- **Not translatable beyond isolated words:** 8, 9, 25b–37, 45, 47.
- **Lost:** 25a, 26a, 27a, 28a, 29a, 30a, 33a, 34a, 35a, 38–44, 46, and 51b, where only a scribal blank survives.
- **Low confidence:**
  - 2: the second half;
  - 6: almost every word;
  - 13b: *ṯwwt?*;
  - 15c, 16c, 17c, 19, 21b, 22, 23: mostly unread;
  - 63, 64: most small signs unnamed.
- **Unread verbs, not supplied:**
  - 10a, 11a, 20a, 21a: the verbs of motion and seizing;
  - 55: "proclaimed";
  - 56: "send up / führen";
  - 57: the legs;
  - 59: the Thoth verb and "placed";
  - 60: several.
- **Untranslated words:**
  - *ꞽp(t)?* (55);
  - *ḥn?* (54);
  - *ꞽm? ꞽm?* (58);
  - *mn[ḫ]?* (62);
  - *ḥmswt* (57).
- **Squeeze readings reported by Erman are not written in:**
  - *ns* written with *n* (52a, 53);
  - Thoth without a stand (54, 59);
  - another word for the tablet-on-stand sign (58).
  The Egyptologist should check these against a photograph.

### Inherited open checks (from the source file)

Sethe 1928, the TLA, Sharpe 1837, Bryant and Read 1901 and the Egyptologist review were not available.
Breasted's article was read in OCR only; no page images of it were available, so its citations (pp. 44–50) could not be checked against the page.
The Erman passages cited for the key decisions (pp. 937, 938, 949) were checked on the page images.

---

## Glossary changes for review

### Central glossary

None. 6.5.0 has no Egyptian entries, and none were added (brief: overlay only).

### Per-translation overlay (`_translation-glossary.json` 1.0.0, new)

- Added: `bracket-convention-egyptian-memphite-theology` (claim_type: `direct`)
- Added: `no-restoration-from-reading-aids-memphite-theology` (`direct`)
- Added: `refids-and-column-numbering-memphite-theology` (`direct`)
- Added: `two-file-reading-order-right-first-memphite-theology` (`inferred`)
- Added: `heart-tongue-horus-thoth-pairing-memphite-theology` (`inferred`)
- Added: `divine-and-royal-names-romanisation-memphite-theology` (`direct`)
- Added: `place-names-and-epithets-memphite-theology` (`direct`)
- Added: `ntr-god-and-psdt-ennead-memphite-theology` (`direct`)
- Added: `ka-kau-kas-memphite-theology` (`direct`)
- Added: `haty-and-ib-heart-memphite-theology` (`direct`)
- Added: `ns-tongue-memphite-theology` (`direct`)
- Added: `sw-particle-and-pronoun-memphite-theology` (`inferred`)
- Added: `mdw-ntr-divine-word-memphite-theology` (`inferred`)
- Added: `hmswt-left-untranslated-memphite-theology` (`direct`)
- Added: `m-a-f-with-him-memphite-theology` (`direct`)
- Added: `mtwt-seed-memphite-theology` (`inferred`)
- Added: `ms-bear-and-form-memphite-theology` (`inferred`)
- Added: `ir-tm-maker-of-all-col-58-memphite-theology` (`inferred`)
- Added: `htp-content-memphite-theology` (`direct`)
- Added: `ptah-section-syntax-cruxes-kept-visible-memphite-theology` (`inferred`)
- Added: `dedication-vocabulary-memphite-theology` (`inferred`)
- Added: `judgement-and-drama-vocabulary-memphite-theology` (`inferred`)
- Added: `ptah-section-vocabulary-memphite-theology` (`inferred`)
- Added: `lexical-basis-pending-egyptologist-review-memphite-theology` (`direct`)

Promotion candidates for a later central release, once more Egyptian texts exist: *nṯr*, *kꜣ*, *ꞽb*/*ḥꜣty*, and the Egyptian bracket convention.

---

## Revisions applied 2026-12-15

These revisions follow the Reviewer report (`translation.reviewerReport`) and the founder's rulings of 2026-12-15.
Status stays `awaiting-human` and the version stays `1.0.0-rc1`.
The same list is in `translation.revisionsAfterReview`.

- **F1 (accepted).** `translit` and `text` of 52a, 53, 54 and 55 are copied from `source-egy-1.json`, right file first.
  The English was already in that order.
  The notes no longer say that the translit keeps the visual order.
- **F2 (accepted).** 58 keeps "the maker of all (?)". The note records the ruling and Erman's "Atum" (p. 941).
- **F3 (accepted).** The heart goes with Horus and the tongue with Thoth. The 54 note and the pairing entry record the ruling; the English is unchanged.
- **F4 (accepted with the Reviewer's fix).** The alternative at 56 reads "(or, as a new sentence: The Ennead formed (?) …)" (Breasted p. 49).
- **55.** "With him" stays. `m-a-f-with-him-memphite-theology` moves from `direct` to `inferred`.
  The note gives "before him" as the reading of Breasted (p. 49), Erman (p. 938) and later translators, and leaves the question to the Egyptologist.
  The bracket now reads "(the teeth … | the lips …)", with "…" for the drawn but unidentified signs, and "of Atum" is no longer joined to it.
  The note records the second pair that Breasted ("phallus and hands", p. 49) and Erman ("Adern und Hände", p. 938) read.
- **56–57, *sw*.** The particle reading is now an alternative in the English: at 56 "(or: thus (?) all the gods were formed)", and at the first *sw* of 57 "made (or: thus (?) were made) the kas".
  The 56 note is corrected: Erman reads this sentence (Co) with the particle, "Auffassung zweifelhaft" (p. 949). The pronoun reading at 56 is the Editor's extension.
- **Erman p. 948.** The secure and probable particle examples (Cs, Cu, Ce; Ct, Cr, Cw, Cd) are on p. 948. This was checked on the page image.
  The citations are corrected in the notes of 11b, 59 and 63 and in the overlay entry.
- **54.** "through (or: as) Ptah"; *m Ptḥ* is added to the syntax-cruxes entry.
- **24.** The English is now "Geb (to) Thoth … […]" and the label is "Gb Ḏḥwty ⸢ḏ⸣[...]". The partial "sp[…]" and the restored "[d mdw]" are removed.

Lines changed: 11b, 24, 52a, 53, 54, 55, 56, 57, 58, 59, 63.

### Overlay 1.0.0 → 1.1.0

- Modified: `sw-particle-and-pronoun-memphite-theology` (rule 2 keeps the particle alternative visible at 56–57; examples cited to p. 948; 56 no longer presented as an Erman pronoun case).
- Modified: `ptah-section-syntax-cruxes-kept-visible-memphite-theology` (54 *m Ptḥ*; 56 alternative "formed").
- Modified: `m-a-f-with-him-memphite-theology` (was `direct`, now `inferred`).
- Modified: `ms-bear-and-form-memphite-theology` (later "gave birth to" named in standardEnglish; Breasted's alternative at 56 is "formed").
- Modified: `two-file-reading-order-right-first-memphite-theology` (the translit is now right-first, F1).
- Modified: `heart-tongue-horus-thoth-pairing-memphite-theology` (F3 recorded).
- Counts: 12 direct, 12 inferred, 0 speculative.

The founder fixed the version at 1.1.0.
These are modifications of existing entries, so under the semver rule they would normally call for a major bump.
