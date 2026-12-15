# Memphite Theology (memphite-theology-woh), chapter 1: sign-off package

Status **awaiting-human**, version 1.0.0-rc1, tier Provisional (founder ruling 2026-12-15).
Copy text: the Shabaka Stone (BM EA 498), read on Breasted, ZÄS 39 (1901), Taf. I–II, with Erman, SPAW 1911, as a sign-identification aid.

| | |
|---|---|
| Lines | 96 in 6 segments |
| Lines with a translation | 66 (many fragmentary) |
| Lost / too little to translate / scribal blank | 18 / 11 / 1 |
| Lines whose English the Editor changed | 11, then 11 lines revised after review |
| Overlay glossary entries | 24 ({'direct': 13, 'inferred': 11}) |
| Reviewer verdicts | 91 approve, 4 revise (24, 54, 56, 57), 1 flag-for-human (55) |
| Lens leakage | none |
| Restorations | none, apart from two small lapses at 24 and 55 (revise) |

## Decisions taken (founder, 2026-12-15)

All nine items below were ruled as recommended and applied: F1–F4 accepted; col. 55 keeps "with him" (inferred, "before him" in the note); col. 58 keeps "the maker of all (?)"; the Reviewer's fixes at 24, 54, 55, 56–57 applied; overlay 1.1.0. Remaining for sign-off: the chapter as a whole.

## Items (as escalated)

1. **F1, reading order of the two-file passages (52a–55).** Re-order the transliteration right file first, to match the English and the direction of the signs. Editor and Reviewer both recommend it.
2. **F2, col. 58.** "The maker of all (?)" in place of Erman's "Atum": the plate shows no god determinative. Reviewer approves.
3. **F3, cols 53–54.** The heart goes with Horus and the tongue with Thoth, which is Breasted's pairing (Erman has the reverse). Reviewer approves.
4. **F4, the 55/56 boundary.** Show both readings; the alternative should read "The Ennead formed (?) …". Reviewer approves with that fix.
5. **55, "with him" (m-ꜥ=f).** Follows the signs, against every published translation ("before him"). Downgraded to inferred, for the Egyptologist.
6. **55, bracket.** Breasted and Erman read a second pair, "phallus/veins and hands of Atum". The English should not join "of Atum" to the teeth and lips.
7. **56–57, sw.** Add the particle reading as an alternative ("thus all the gods were born"), and correct the Erman page citation (948, not 949).
8. **54.** "Through (or: as) Ptah".
9. **24.** Drop the partial "sp[…]" and the restored label "[ḏd mdw]".

## Editor escalation report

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


## Reviewer report

```json
{
  "reviewer": "claude-opus-5-5 acting as woh-reviewer",
  "reviewedAt": "2026-12-15T10:17:39+00:00",
  "scope": "All 96 lines and the 24 overlay entries. The signs of 52a–59 were re-read on fresh crops of Breasted Taf. I–II, with special attention to 53, 54, 55 and 58. Erman pp. 930, 937, 938, 948 and 949 were checked on the page images. Breasted 1901 was read in OCR, and the page headers were used for page numbers. Citations marked [not PD] come from the reviewer's knowledge and were not re-checked against the page.",
  "verdicts": [
    {
      "refId": "MEMP-1",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 924"
      ],
      "reasoning": "Titulary re-read on the plate (left Ptah, right Sokar group O34 V31 D21); the hatched Son-of-Ra cartouche is left '([…])' and Breasted's Shabaka is not supplied."
    },
    {
      "refId": "MEMP-2",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 925",
        "Breasted, ZÄS 39 (1901), Taf. I–II (sic)"
      ],
      "reasoning": "'Copied (?)' follows Erman's explanation of the sic group; the second half is rendered only as far as identified words go, and the 'worm-eaten' sentence of both references is correctly kept out of the English."
    },
    {
      "refId": "MEMP-3",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 919"
      ],
      "reasoning": "Ptḥ pn pw is clear; the rest stays (?), with Erman's view that the group is miscopied from 13c noted."
    },
    {
      "refId": "MEMP-4",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 919"
      ],
      "reasoning": "smꜣw pn and the two ḫꜥ m clauses with king determinatives are on the plate; the uncertain šmꜥw/mḥw keep (?)."
    },
    {
      "refId": "MEMP-5",
      "status": "approve",
      "citations": [],
      "reasoning": "Blank column on the plate; rendered as a scribal blank, not a loss."
    },
    {
      "refId": "MEMP-6",
      "status": "approve",
      "citations": [],
      "reasoning": "Word-by-word with (?) is the honest rendering of a column almost entirely on uncertain signs; 'he (?)' for sw is correct under the overlay's insufficient-context case."
    },
    {
      "refId": "MEMP-7",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 41–43"
      ],
      "reasoning": "ḥtp n=f psḏt as 'content' is the lexical core; the unread bird object of wp is not supplied (Breasted 'Horus and Set')."
    },
    {
      "refId": "MEMP-8",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 930, 948"
      ],
      "reasoning": "Isolated words only; Erman's Seth/Horus kingship sentence (his secure sw example 'Ce', p. 948) is correctly kept in the note."
    },
    {
      "refId": "MEMP-9",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 930"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text."
    },
    {
      "refId": "MEMP-10a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 925"
      ],
      "reasoning": "Erased addressee not supplied (Breasted, Erman: Seth); the unnamed verb of motion stays '…'."
    },
    {
      "refId": "MEMP-10b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Headings rendered as headings, not speakers (Erman p. 927); Breasted's predicate and Seth not supplied."
    },
    {
      "refId": "MEMP-11a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 925"
      ],
      "reasoning": "mḥ 'drown' secure, '(your father?)' kept uncertain."
    },
    {
      "refId": "MEMP-11b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 948–949"
      ],
      "reasoning": "sw before a clause with its own subject (Geb) as the particle 'so (?)' agrees with Erman, who discusses this sentence in his sw excursus (p. 948 bottom: 'und somit gab er sein Erbteil an Horus'). Housekeeping: the note cites p. 949 for the secure examples; they begin on p. 948."
    },
    {
      "refId": "MEMP-12a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 920",
        "Breasted, ZÄS 39 (1901), p. 42"
      ],
      "reasoning": "Unwritten 1sg supplied in parentheses as the convention requires; tense alternatives in the note."
    },
    {
      "refId": "MEMP-12b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 926"
      ],
      "reasoning": "Empty first box and sw mḥw? headings rendered as read."
    },
    {
      "refId": "MEMP-13a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 926"
      ],
      "reasoning": "Geb's speech formula clear; wḏ.n? keeps (?)."
    },
    {
      "refId": "MEMP-13b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "ṯwwt? left untranslated, correctly."
    },
    {
      "refId": "MEMP-14a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 926–927"
      ],
      "reasoning": "Short speech/heading segment re-read on the plate; the English is a literal rendering and the unwritten 1sg is in parentheses only where it is unwritten."
    },
    {
      "refId": "MEMP-14b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 926–927"
      ],
      "reasoning": "Short speech/heading segment re-read on the plate; the English is a literal rendering and the unwritten 1sg is in parentheses only where it is unwritten."
    },
    {
      "refId": "MEMP-15a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 926–927"
      ],
      "reasoning": "Short speech/heading segment re-read on the plate; the English is a literal rendering and the unwritten 1sg is in parentheses only where it is unwritten."
    },
    {
      "refId": "MEMP-15b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 926–927"
      ],
      "reasoning": "Short speech/heading segment re-read on the plate; the English is a literal rendering and the unwritten 1sg is in parentheses only where it is unwritten."
    },
    {
      "refId": "MEMP-16a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 926–927"
      ],
      "reasoning": "Short speech/heading segment re-read on the plate; the English is a literal rendering and the unwritten 1sg is in parentheses only where it is unwritten."
    },
    {
      "refId": "MEMP-16b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Heading 'Horus' with Wepwawet; the loss below is left '[…]'."
    },
    {
      "refId": "MEMP-17a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 926",
        "Breasted, ZÄS 39 (1901), p. 44"
      ],
      "reasoning": "wp(w)[?]t 'the first-born (?)' follows Erman with the unnamed sign marked."
    },
    {
      "refId": "MEMP-17b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Heading 'Horus' with Wepwawet; the loss below is left '[…]'."
    },
    {
      "refId": "MEMP-18a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 926"
      ],
      "reasoning": "sꜣ pw msw 'he is a son, a child (?)': Erman's 'mein' correctly not supplied."
    },
    {
      "refId": "MEMP-18b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Heading 'Horus' with Wepwawet; the loss below is left '[…]'."
    },
    {
      "refId": "MEMP-13c",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 949",
        "Breasted, ZÄS 39 (1901), p. 44"
      ],
      "reasoning": "'Horus stood upon the land' secure; 'So (?)' follows Erman's 'und so (?) vereinigte er dies Land' (Cf), against Breasted's 'he is the uniter'. The falcon/owl question before rn wr is honestly flagged."
    },
    {
      "refId": "MEMP-14c",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 44"
      ],
      "reasoning": "Inb-ḥḏ as 'the White Wall' is the literal name; crowns given as drawn."
    },
    {
      "refId": "MEMP-15c",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 932–933"
      ],
      "reasoning": "Erman's Seth (hatched block) and 'verbrüdert' / 'Doppeltor' are not taken into the English."
    },
    {
      "refId": "MEMP-16c",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 932"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text."
    },
    {
      "refId": "MEMP-17c",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 932"
      ],
      "reasoning": "'House (?)' rests on a sic sign and keeps (?)."
    },
    {
      "refId": "MEMP-18c",
      "status": "approve",
      "citations": [],
      "reasoning": "Isis, Nephthys, Djedu read; uncertain bird left 'Horus (?)'."
    },
    {
      "refId": "MEMP-19",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 933"
      ],
      "reasoning": "Drowning of Osiris rendered only as far as read; mꜣwt? 'new (?)' keeps (?)."
    },
    {
      "refId": "MEMP-20a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Unnamed verbs not supplied (Erman 'Eilt und faßt [ihn]')."
    },
    {
      "refId": "MEMP-20b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 933"
      ],
      "reasoning": "sw after the verb as object 'him (?)'; Erman's sic noted."
    },
    {
      "refId": "MEMP-21a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "kw 'you' read; Erman's 'Wir kommen und nehmen dich' not supplied."
    },
    {
      "refId": "MEMP-21b",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text."
    },
    {
      "refId": "MEMP-22",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Unidentified enclosure kept as a sign description."
    },
    {
      "refId": "MEMP-23",
      "status": "approve",
      "citations": [],
      "reasoning": "All three content words keep (?)."
    },
    {
      "refId": "MEMP-24",
      "status": "revise",
      "citations": [
        "Breasted, ZÄS 39 (1901), Taf. I–II",
        "Erman, SPAW 1911, p. 927"
      ],
      "reasoning": "Only the first sign (I10, ḏ) of the speech formula survives. 'sp[…]' writes part of an English word for a sign and so half-restores 'speaks'; the other columns with a lone I10 (32b–35b) render it as '[too little preserved …]' or note it. Proposed English: 'Geb (to) Thoth … […]' with the note unchanged. Housekeeping: the line label '⸢ḏ⸣[d mdw]' restores the formula inside brackets; the label should read '⸢ḏ⸣[...]'."
    },
    {
      "refId": "MEMP-25a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-25b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-26a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-26b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-27a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-27b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-28a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-28b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-29a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-29b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-30a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-30b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Heading Q1 G5 read in each column; Erman's Seth under a reversal arrow is hatched on the plate and is not supplied."
    },
    {
      "refId": "MEMP-31a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-31b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "rmꞽ ṯn 'your (pl.) tears (?)' read; sw kept 'he (?)' for lack of context."
    },
    {
      "refId": "MEMP-32a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-32b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-33a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-33b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-34a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-34b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-35a",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-35b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-36",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-37",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-38",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-39",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-40",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-41",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-42",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-43",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-44",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-45",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-46",
      "status": "approve",
      "citations": [],
      "reasoning": "Re-checked on Breasted Taf. I–II: dotted wear / hatched channel only; '[…]' with nothing restored is correct."
    },
    {
      "refId": "MEMP-47",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 928"
      ],
      "reasoning": "Re-checked on the plate: only traces and isolated signs; the English renders only identified words, with Erman's continuous reading kept in the note and not in the text. Erman's speech of Isis (p. 928) is not supplied."
    },
    {
      "refId": "MEMP-48",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 44 n. 3",
        "Erman, SPAW 1911, p. 934"
      ],
      "reasoning": "nṯrw ḫpr(w) m Ptḥ: m is undecidable, and 'in (or: as)' keeps it visible; Breasted's own note offers 'as', Erman 'aus'."
    },
    {
      "refId": "MEMP-49a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 934"
      ],
      "reasoning": "Signs named from Erman's type keep (?)."
    },
    {
      "refId": "MEMP-50a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 934"
      ],
      "reasoning": "Only the sledge of Atum survives; '…tum (Atum?)' and no restoration of Erman's 'Vater des Atum'."
    },
    {
      "refId": "MEMP-51a",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 934"
      ],
      "reasoning": "'The mother who bore' is the obvious sense of ms with a mother; Naunet keeps (?)."
    },
    {
      "refId": "MEMP-52a",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 44",
        "Erman, SPAW 1911, p. 934",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Single quadrat F20 S29 | F4 F34 X1; heart-first follows the right-first rule and is the order of both references, with the lesser certainty inside one quadrat stated in the note."
    },
    {
      "refId": "MEMP-49b",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 46, 48",
        "Erman, SPAW 1911, p. 949"
      ],
      "reasoning": "ms nṯrw 'who formed the gods': 'formed' is Breasted's and Erman's verb ('former of all gods'; 'bildete'). Later translators use 'gave birth to'; the overlay records the split."
    },
    {
      "refId": "MEMP-50b",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 48"
      ],
      "reasoning": "As 49b."
    },
    {
      "refId": "MEMP-51b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 935"
      ],
      "reasoning": "Lost above a blank; Erman's figure-in-shrine not taken."
    },
    {
      "refId": "MEMP-52b",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 935"
      ],
      "reasoning": "Nefertem not supplied."
    },
    {
      "refId": "MEMP-53",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 50 n. 1",
        "Erman, SPAW 1911, pp. 936–937",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Reviewer crop of the plate (cols 53–54, top): two scarabs; the right file ends in the heart sign, the left in the tongue; the falcon and ibis of 54 face right, so the right-first rule holds. 'as (or: through)' reproduces Breasted's beth essentiae / instrumenti alternative exactly; Erman (p. 937) reads the lower bracket as 'war in diesem Herzen und in dieser Zunge'. Restorations of Erman ('[alle Götter] … [schuf]') are rightly not taken."
    },
    {
      "refId": "MEMP-54",
      "status": "revise",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 48–49",
        "Erman, SPAW 1911, p. 937",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57",
        "[not PD, reviewer's knowledge, page not re-checked] J. P. Allen, Genesis in Egypt (YES 2, 1988), Memphite Theology chapter"
      ],
      "reasoning": "The Horus | Thoth files, the pairing note and 'power over (or: in)' are sound. But 'through Ptah' renders the same m + noun that the chapter keeps open at 48 ('in (or: as)') and 53 ('as (or: through)'), and here the references diverge again: Breasted 'through Ptah' (p. 49), Erman 'aus Ptah' with explicit doubt ('Ob ich das … richtig als »aus Ptah« fasse, steht dahin', p. 937), and the later standard rendering 'as Ptah'. Proposed English: '… through (or: as) Ptah.' and add 54 to the syntax-cruxes overlay."
    },
    {
      "refId": "MEMP-55",
      "status": "flag-for-human",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 49 and n. 1",
        "Erman, SPAW 1911, p. 938 and n. 1",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57",
        "[not PD, reviewer's knowledge, page not re-checked] J. P. Allen, Genesis in Egypt (YES 2, 1988), Memphite Theology chapter"
      ],
      "reasoning": "Reviewer crop: the plate and Erman's type (p. 938) both show m + the arm D36 + f, so 'with him' is the reading of the signs, but it goes against every translation known to the reviewer ('before him': Breasted p. 49, Erman p. 938, and the later literature). The Egyptologist has to rule whether the arm is the scribe's writing of another preposition. Second point: Breasted ('the teeth and the lips, the phallus and hands of Atum', p. 49) and Erman ('die Zähne und Lippen, die Adern und Hände des Atum', p. 938) both find a second pair in or after the two-file bracket. The English '(the teeth | the lips) of Atum' joins 'of Atum' to teeth and lips. Each file of the bracket also holds signs that are drawn but not identified ([?hooked arrow-like sign], [?three strokes with hooked end], (G? oval)), and none of them shows as '…'. At least the English should read '(the teeth … | the lips …) of Atum' under the bracket convention. mtwt 'seed (?)' is approved (Breasted p. 49 n. 1; Erman p. 938)."
    },
    {
      "refId": "MEMP-56",
      "status": "revise",
      "citations": [
        "Erman, SPAW 1911, p. 938, p. 949",
        "Breasted, ZÄS 39 (1901), pp. 46, 49",
        "[PD, not consulted: no scan] K. Sethe, Dramatische Texte (UGAÄ 10, 1928), the standard edition behind the later readings cited here",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "The 55/56 boundary handling (F4) is approved. Two corrections. (1) The note states that Erman reads 'er ist es, welcher' here by the same construction as 57. On the page image of p. 949, Erman gives this sentence (Co) as 'und so (?) bildete sie (?) die Götter — Auffassung zweifelhaft', that is, the particle. The pronoun-participle reading is the Editor's own extension, and both readings of the sw group should stay visible. The later standard reading (Sethe, followed by Lichtheim) takes the particle with a passive: 'thus all the gods were born'. Proposed English: 'It is he (or: it) who formed all the gods (or: So (?) all the gods were formed), …tum (Atum?) and his Ennead'. (2) Under the overlay's own ms rule the Breasted alternative has the Ennead as a maker, not a parent, and Breasted's verb is 'formed' (p. 49). Proposed: '(or, as a new sentence: The Ennead formed (?) …)'."
    },
    {
      "refId": "MEMP-57",
      "status": "revise",
      "citations": [
        "Erman, SPAW 1911, p. 949 and n. 1",
        "Breasted, ZÄS 39 (1901), p. 49",
        "[PD, not consulted: no scan] K. Sethe, Dramatische Texte (UGAÄ 10, 1928), the standard edition behind the later readings cited here",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "The right-first pairs (loved | hated; life … | death …) are correct and match the order of all translations. The three sw clauses are rendered only as 'It is he (or: it) who …'. That follows Erman p. 949, but Erman himself (n. 1) concedes that classical Egyptian would have ntf and archaic swt here and that he 'sees no other way'. The later standard solution is the particle with a passive ('Thus the kas were made …, thus life is given …'). Proposed: give the alternative at the first sw, e.g. 'It is he (or: it) who made (or: So (?) were made) the kas …', and keep the later clauses as they are with a note."
    },
    {
      "refId": "MEMP-58",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 941",
        "Breasted, ZÄS 39 (1901), p. 48",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Reviewer crop of col. 58 (adj. to Breasted Taf. I–II at x≈3335–3405, y≈1440–1590): D4, X1, U15, then O34 and the scarab of sḫpr, with no A40. Compare col. 55, where U15 is followed by the seated A40. 'The maker of all (?)' is right, and it is also the later standard reading ('He who made all and created the gods', Lichtheim, after Sethe). Erman's Atum (p. 941) is a misreading. A minor point that is not blocking: pw follows Ta…, so 'Ta… (?) is (?) the one who formed the gods' would place pw more exactly than 'Ptah-Ta… (?): he is (?)'."
    },
    {
      "refId": "MEMP-59",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 941, 948–949",
        "Breasted, ZÄS 39 (1901), p. 49",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "sw ḥtp Ptḥ with a noun subject is the particle, and Erman lists this very clause (Cr) among his probable particle cases (p. 948). 'Content (or: came to rest)' covers Erman's 'zufrieden' and the later 'rested'. Breasted's 'he united with Ptah' is rightly rejected. The Thoth clause stays unread, and Erman calls it 'unverständlicher Satz' (p. 949). Housekeeping: the note's page for the secure examples is p. 948."
    },
    {
      "refId": "MEMP-60",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 942, 948",
        "Breasted, ZÄS 39 (1901), p. 48"
      ],
      "reasoning": "Erman cites this column (Cs) among his secure particle examples (p. 948: 'und dann bezogen die Götter ihren Leib'). Breasted's adyta/stone/metal are not supplied."
    },
    {
      "refId": "MEMP-61",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 943",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Stative 'content (?) and joined (?)' instead of Erman's imperatives agrees with the later standard rendering ('content, united with the Lord of the Two Lands')."
    },
    {
      "refId": "MEMP-62",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 944–945",
        "Breasted, ZÄS 39 (1901), p. 50"
      ],
      "reasoning": "Erman's admission about mnḫ is quoted; ptr=sn sw has sw as object."
    },
    {
      "refId": "MEMP-63",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 945, 948"
      ],
      "reasoning": "'So (?) they brought him to land' is one of Erman's secure particle examples (Cu, p. 948). Note housekeeping: p. 948, not 949."
    },
    {
      "refId": "MEMP-64",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 50",
        "Erman, SPAW 1911, p. 945"
      ],
      "reasoning": "Only read words translated; Breasted's closing sentence ('the gods who are before him and behind him') stays in the note."
    }
  ],
  "glossaryReview": [
    {
      "glossary_id": "bracket-convention-egyptian-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), Taf. I–II",
        "Erman, SPAW 1911, p. 918"
      ],
      "reasoning": "The convention is sound and mostly applied. Two lapses are noted under MEMP-24 ('sp[…]') and MEMP-55 (unidentified signs in the bracket with no '…')."
    },
    {
      "glossary_id": "no-restoration-from-reading-aids-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 918, 924–945",
        "Breasted, ZÄS 39 (1901), pp. 41–50"
      ],
      "reasoning": "Spot-checked on 1, 2, 10a, 15c, 30b, 50a, 51b, 52b, 53 and 58. No Breasted or Erman restoration (Shabaka, Seth, Nefertem, '[alle Götter] … [schuf]', 'phallus and hands') enters the English."
    },
    {
      "glossary_id": "refids-and-column-numbering-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), Taf. I–II",
        "Erman, SPAW 1911, p. 919"
      ],
      "reasoning": "Breasted's numbering is the one both references cite."
    },
    {
      "glossary_id": "two-file-reading-order-right-first-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 44, 49–50",
        "Erman, SPAW 1911, pp. 934–940",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Reviewer crops of 53–55 confirm the files and that the birds face right. Right-first gives heart/tongue, Horus/Thoth, teeth/lips, loved/hated and life/death, which is the order of every later translation. 'Inferred' is the right label. F1: agree with option A (re-order the translit at the source stage; 57 is already right-first)."
    },
    {
      "glossary_id": "heart-tongue-horus-thoth-pairing-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 50",
        "Erman, SPAW 1911, p. 937 (checked on page image: 'Thoth entstand aus ihm (dem Herzen), und Horus … aus ihr (der Zunge)')"
      ],
      "reasoning": "Positions verified on the plate: heart and falcon in the right files, tongue and ibis in the left. Leaving the files in parallel without a gloss, and stating both pairings in the note, is the defensible course."
    },
    {
      "glossary_id": "divine-and-royal-names-romanisation-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 924–945"
      ],
      "reasoning": "Conventional English forms; uncertain names keep (?)."
    },
    {
      "glossary_id": "place-names-and-epithets-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 44",
        "Erman, SPAW 1911, p. 924"
      ],
      "reasoning": "'White Wall' and 'South-of-his-Wall' are literal and recognisable."
    },
    {
      "glossary_id": "ntr-god-and-psdt-ennead-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, passim ('Götter', 'Neunheit')",
        "Breasted, ZÄS 39 (1901), passim ('gods', 'ennead')"
      ],
      "reasoning": "'God' and 'Ennead' are standard. The entry explicitly excludes any Elohim rendering."
    },
    {
      "glossary_id": "ka-kau-kas-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 50 ('Kas')"
      ],
      "reasoning": "Standard Egyptological practice."
    },
    {
      "glossary_id": "haty-and-ib-heart-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 45–46",
        "Erman, SPAW 1911, p. 937"
      ],
      "reasoning": "Both references use 'heart' for both words."
    },
    {
      "glossary_id": "ns-tongue-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 44",
        "Erman, SPAW 1911, pp. 934, 937"
      ],
      "reasoning": "Ordinary word for the organ."
    },
    {
      "glossary_id": "sw-particle-and-pronoun-memphite-theology",
      "status": "revise",
      "citations": [
        "Erman, SPAW 1911, pp. 948–949 (checked on page images)",
        "[PD, not consulted: no scan] K. Sethe, Dramatische Texte (UGAÄ 10, 1928), the standard edition behind the later readings cited here",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Rules (1) and (3) are approved. Erman's secure examples (Cs, Cu, Ce) and his probable cases (Ct, Cr, Cw, Cd) are on p. 948, not p. 949, so the entry and the notes at 11b, 59 and 63 should cite p. 948. Rule (2) needs changing. On p. 949 Erman reads 56 (Co) as the particle ('und so (?) bildete sie (?)'), and at 57 he takes the pronoun only for want of an alternative (n. 1). The later standard reading is the particle with a passive. Rule (2) should keep '(or: so (?) … was/were …)' visible in the English at 56 and at the first sw of 57, and the rationale should stop presenting 56 as an Erman pronoun case."
    },
    {
      "glossary_id": "mdw-ntr-divine-word-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 46 n. 2",
        "Erman, SPAW 1911, p. 949"
      ],
      "reasoning": "The literal sense with Breasted's 'hieroglyph' in the note is defensible. Breasted himself (n. 2) allows 'words, whether written or not'."
    },
    {
      "glossary_id": "hmswt-left-untranslated-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 940"
      ],
      "reasoning": "Neither reference translates the word, so leaving it untranslated is correct for this stage."
    },
    {
      "glossary_id": "m-a-f-with-him-memphite-theology",
      "status": "downgrade-claim-type",
      "citations": [
        "Erman, SPAW 1911, p. 938 (type shows the arm)",
        "Breasted, ZÄS 39 (1901), p. 49 ('before him')",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "The sign reading is verified on the plate and in Erman's type. But 'direct' requires either an explicit grammatical reading or scholarly consensus, and here the rendering goes against every published translation known to the reviewer, while Sethe and the TLA are unchecked. Move to 'inferred'. The Egyptologist should rule (see MEMP-55)."
    },
    {
      "glossary_id": "mtwt-seed-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 49 n. 1",
        "Erman, SPAW 1911, p. 938",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "'Seed' is the later standard rendering ('semen'), and both PD references tie the passage to Atum's self-begetting."
    },
    {
      "glossary_id": "ms-bear-and-form-memphite-theology",
      "status": "approve",
      "citations": [
        "Breasted, ZÄS 39 (1901), pp. 46, 48–49 ('former', 'formed')",
        "Erman, SPAW 1911, pp. 938, 949 ('bildete')"
      ],
      "reasoning": "'Formed' for Ptah is the 1901/1911 verb, not a lens choice. Later translators prefer 'gave birth to' (Lichtheim), and the entry should name that alternative in standardEnglish. Apply the entry's own rule to Breasted's alternative at 56 ('The Ennead formed (?)')."
    },
    {
      "glossary_id": "ir-tm-maker-of-all-col-58-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 941",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57",
        "[PD, not consulted: no scan] K. Sethe, Dramatische Texte (UGAÄ 10, 1928), the standard edition behind the later readings cited here"
      ],
      "reasoning": "Verified on the reviewer's own crop: no god determinative, and D4 X1 U15 O34 + scarab. This agrees with the later standard edition, so the label could even rise to 'direct' after the Egyptologist confirms the reading. F2: ship."
    },
    {
      "glossary_id": "htp-content-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 941, 948",
        "[not PD, reviewer's knowledge, page not re-checked] M. Lichtheim, Ancient Egyptian Literature I (1973), pp. 51–57"
      ],
      "reasoning": "Core sense of ḥtp; the 59 alternative covers 'rested'."
    },
    {
      "glossary_id": "ptah-section-syntax-cruxes-kept-visible-memphite-theology",
      "status": "revise",
      "citations": [
        "Breasted, ZÄS 39 (1901), p. 50 n. 1",
        "Erman, SPAW 1911, p. 937"
      ],
      "reasoning": "Add 54 'm Ptḥ' (Breasted 'through Ptah', Erman 'aus Ptah' with doubt, later 'as Ptah') to the cruxes, with '(or: as)' in the English. F4 (55/56): approve as shown, with the ms correction under 56."
    },
    {
      "glossary_id": "dedication-vocabulary-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, p. 925"
      ],
      "reasoning": "'Copied (?)' rests on Erman's explanation of the group."
    },
    {
      "glossary_id": "judgement-and-drama-vocabulary-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 919–933",
        "Breasted, ZÄS 39 (1901), pp. 41–44"
      ],
      "reasoning": "Ordinary senses. The unwritten 1sg is supplied in parentheses only."
    },
    {
      "glossary_id": "ptah-section-vocabulary-memphite-theology",
      "status": "approve",
      "citations": [
        "Erman, SPAW 1911, pp. 934–943",
        "Breasted, ZÄS 39 (1901), pp. 44–50"
      ],
      "reasoning": "Each sense keeps (?) where the sign or the sense is uncertain."
    },
    {
      "glossary_id": "lexical-basis-pending-egyptologist-review-memphite-theology",
      "status": "approve",
      "citations": [
        "source-egy-1.json openChecks"
      ],
      "reasoning": "An honest statement of the limits. Note for the report: Breasted's page numbers can be checked in the OCR, which carries the page headers. The reviewer confirmed pp. 44, 46, 48, 49 and 50 for the passages cited."
    }
  ],
  "lens-leakage-flags": [],
  "lensLeakageCheck": "Done line by line. The English contains no Elohim reading, no canon terminology and no lens paraphrase. 'God', 'the Ennead', 'formed', 'the maker of all' and 'divine word' all have a PD scholarly basis. 'Elohim' appears only in the ntr overlay entry, where it is explicitly excluded.",
  "restorationCheck": "No lost or erased text is restored in the English. There are two minor lapses of convention: 24 renders 'sp[…]' from a single surviving sign, and its label restores '[d mdw]'; at 55, unidentified bracket signs have no '…'.",
  "postEscalationAdjustments": "The escalation report was read after the verdicts were formed. It gave no new information that changed a verdict. Recorded: F1 option A endorsed; F2 approved on the reviewer's own crop; F3 approved; F4 approved, with the ms wording correction under MEMP-56. The report's statement that Breasted's pages could not be checked is answered under lexical-basis-pending."
}
```
