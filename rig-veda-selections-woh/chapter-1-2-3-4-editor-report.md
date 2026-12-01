# Chapters 1–4 Editor Report — rig-veda-selections-woh

Editor pass 2026-12-01 (claude-opus-5-5 as woh-editor).
Hymns: RV 1.164 (ch. 1, 52 ṛcs), RV 10.90 (ch. 2, 16), RV 10.121 (ch. 3, 10), RV 10.129 (ch. 4, 7) = 85 units.
All four chapters advanced to `status: editor-review`, `version: 1.0.0-rc1`, `editorial_questions: []`.

## Summary

- Editorial questions: 76/76 resolved into overlay entries (ch. 1: 43, ch. 2: 13, ch. 3: 12, ch. 4: 8). None is left open. The points below are flagged for the Reviewer or the founder; none blocks the Reviewer stage.
- Overlay `_translation-glossary.json` created at v1.0.0: 27 entries (9 `direct`, 18 `inferred`, 0 `speculative`).
- Central glossary: 6.2.0 → **6.3.0**. No new entries. One spelling correction and two appliesTo extensions (see below).
- English edits in 5 units, each governed by an overlay entry:
  - 1:10: masculine *éka* 'the One' → 'the one'.
  - 1:26: 'Savitṛ' → 'Savitar'.
  - 2:8: 'He made it the animals' → 'He made the animals, those of the air, …'.
  - 2:12: class names in lowercase: 'The brahmin … the rājanya … the vaiśya … the śūdra'.
  - 2:15: 'fuel-sticks' → 'kindling-sticks', as at 1:25.
- Notes: 84 of 85 units carry `notes.official`. Only 1:51 has none: the water-cycle verse needs no note. As in the precedent books (agganna-sutta-woh, kalpa-sutra-woh, quran-woh, genesis-woh), verse notes go in `notes.official` and `commentary` stays empty.
- No `text` or `sa` field was touched. The pending image check on a few Sanskrit characters can therefore land without conflict. If a correction changes a word, and not just an accent or a sign, the English and the note for that ṛc need a look.
- `_meta.json` was not touched. It is updated at sign-off, per the pipeline.

## Speculative entries requiring sign-off

None. The overlay has no `speculative` entry, and no Wheel of Heaven reading is written into any wohChoice or any English line. Every identification that would be `speculative` or `framework` is named and declined in the labelled notes listed below.

---

## Points for the founder

### Four labelled Wheel of Heaven notes

All four are labelled "inferred, structural/lexical parallel only". Each one quotes the canon, states the basic differences, and names the identification it does not make. This is the model approved for agganna-sutta-woh (AGG-WOH-1:10, 11, 21).

1. **RVSEL-WOH-1:5 (*devá*).**
   - The note sets *devá*, which is formed from the word for the sky, beside the canon's gloss of *Elohim* as 'those who came from the sky' (TBWTT-2:5, TBWTT-7:33).
   - It declines to identify the Vedic gods with the Elohim, which would be a `framework` claim.
2. **RVSEL-WOH-1:46 (*ékaṃ sád víprā bahudhā́ vadanti*).**
   - The note compares the verse's many names for one referent with TBWTT-5:54: 'almost all the religious books allude to us more or less clearly'.
   - It points out that *ékam* is singular while the Elohim are many, and declines the identification as `speculative`.
3. **RVSEL-WOH-2:3 (Puruṣa: a quarter of him is all beings).**
   - The note compares the verse with the messages' image of the stars and planets as atoms of a gigantic being (ETTMTTP-2:31; TBWTT-5:57).
   - It lists the differences: there is no sacrifice and no making in the canon, and the canon's scale is nested without end.
   - It stays inside the limits of the central Puruṣa-sūkta entry, which rules out a 'memory of the designers' reading.
4. **RVSEL-WOH-4:6 (the gods are on this side of creation).**
   - The note compares the verse with 'we too were created by other men' (TBWTT-5:58), the chain 'to Infinity' (LWTE-1:93) and 'There is neither beginning nor end to matter' (ETTMTTP-2:34).
   - It states that the hymn asks the question and does not deny a beginning.

**Recommendation:** ship all four.
If the founder wants a leaner apparatus, 1:5 is the weakest, because it is a lexical parallel only. It could be cut without loss to the others.

### Canon links considered and declined (no note written)

- **The wheel of RV 1.164 (11, 48) and precession.**
  - The hymn's wheel is the year. The usual reading is 12 months, 360 days and 360 nights, and the line keeps it a plain wheel.
  - The note at 1:11 says in one sentence that the project's name refers to the precessional cycle and that no precessional sense is read into this wheel. This is a disclaimer, not a canon link.
  - The canon's emblem ('everything is cyclical', TBWTT-3:288) is not cited, because the hymn has no such symbol.
- **RV 10.129.3 (the undivided flood) and TBWTT-2:7 ('The Earth was then entirely covered with water').**
  - Not used, although the Aggañña note at AGG-WOH-1:11 used the same canon line.
  - The Nāsadīya's water comes before heaven and earth exist. TBWTT-2:7 describes the surface of an existing Earth. The parallel would be verbal only.
- **RV 10.121 (the golden embryo, the 'one god above the gods').** The canon says nothing that bears on these hymns. Ancient-astronaut readings of the golden embryo as a craft are not canon and are not mentioned.
- **LWTE-4:104** lists 'Vedas' among the myths that preserve traces of contact. That paragraph belongs to Marcel Terrusse's testimony in the 'Commentaires et Témoignages de Raëliens' section, not to the messages, so it is not cited as canon anywhere.

### Cross-book conventions to confirm

- **'gods' for *devá* here, against 'deva' kept in kalpa-sutra-woh and agganna-sutta-woh.**
  - In the Jain and Buddhist books, devas are one class of beings inside a rebirth cosmology.
  - In the Vedic cult, *devá* names the beings worshipped with oblation, and every standard translation says 'gods'.
  - The overlay entry `deva-gods-…` records this as consistent, not contradictory. Please confirm.
- **Class names.** 'brahmin' plus lowercase *rājanya*, *vaiśya*, *śūdra* at RV 10.90.12, matching the Aggañña overlay (*khattiya*, *vessa*, *sudda*; 'brahmin'). The draft had capitalised IAST titles.
- **ṛta = 'order'.** 'Truth' (Lüders; Jamison–Brereton) is a serious alternative and is given in the notes. If the founder prefers 'truth', that would be a change to one overlay entry and four lines (1:8, 11, 37, 47).

---

## Unresolved editorial questions

None are unresolved. These choices are still open to honest disagreement, and the Reviewer should test them:

### `RVSEL-WOH-1:48`

**Issue:** *triśatā́ ná śaṅkávo 'rpitā́ḥ ṣaṣṭír ná calācalā́saḥ*. The particle *ná* can be either the comparison particle or the negation.

**Options considered:**
- (A) Both comparisons: 'like pegs … like ones that move to and fro'. This is the draft, and it is kept.
- (B) Both negative (Griffith: 'which in nowise can be loosened').
- (C) Mixed: 'like pegs … that do not move to and fro'.

**Why flagged:** A keeps the hymn's paradox of the fixed and the moving (cf. 30 *éjad dhruvám*). C is semantically the smoothest. The print's accents do not decide. All three readings are in the note.

### `RVSEL-WOH-4:1`

**Issue:** *kím ā́varīvaḥ*: 'What stirred?' (intensive of *vṛt*, linked with 1.164.31 *ā́ varīvarti*) or 'What covered [it]?' (*vṛ*, Griffith).

**Why flagged:** The form allows both roots. The Editor kept the more usual modern reading and reported Griffith's.

### `RVSEL-WOH-4:7`

**Issue:** *yádi vā dadhé yádi vā ná*: passive, with the agent unexpressed ('whether it was set in place or not'), or with the overseer as subject (Griffith: 'whether he formed it').

**Why flagged:** The choice is theologically loaded, because the second reading makes the overseer a maker. The passive is kept and the alternative is given.

### Minor points

- **1:19.** '[the chariot]' is supplied as the object. *Rájasaḥ* can instead depend on *dhurā́* 'the pole of the airy realm' (Griffith). The draft is kept and the note gives both.
- **1:17/18 against 1:43.** The same phrase *pará enā́vareṇa* is 'above this lower one' at 17–18 and 'beyond this lower one' at 43. It is left as drafted (Rule 8), but the Reviewer may want one rendering.
- **4:2.** Adverbial *svadháyā* is 'by its own power', while the noun is 'self-power' at 1:30, 38 and 4:5. This contextual split is documented in the `svadha-self-power` entry.

---

## Scholarship and reference checks

- **Checked as text:**
  - Griffith, from the files named in `referenceTranslation`. Every quotation of Griffith in the notes was checked against those files.
  - The padapāṭha, from source-sa-1..4.json.
  - The canon passages quoted. All were checked in data-library EN (TBWTT, ETTMTTP, LWTE).
- **Not opened in this pass; cited from general knowledge for positions only, never for wording:**
  - Geldner; Renou; Jamison–Brereton (2014); Doniger (1981) for 'the Man'; Lüders for *ṛta* = truth.
  - W. N. Brown (1931, JAOS 51, on the Puruṣa-sūkta; 1968, JAOS 88, on RV 1.164).
  - Houben (2000, JAOS 120, Pravargya).
  - Brereton (1999, JAOS 119, 'Edifying Puzzlement', on 10.129).
  - Mayrhofer EWAia; Monier-Williams.
  - The Anukramaṇī ascription to Dīrghatamas; Yāska on 1.164.32; Patañjali (Mahābhāṣya) on 1.164.45; Muṇḍaka Up. 3.1.1, Śvetāśvatara Up. 4.6 and 4.8; AVŚ 19.6 and VS 31 for the Puruṣa-sūkta.
  - The Reviewer should spot-check these, especially Doniger's and Jamison–Brereton's 'the Man' and the Upaniṣad verse numbers.
- **Griffith 1.164.44:** the Wikisource text reads 'Of one, the sweep is seen, but his figure'. 'not' is evidently missing, and the note says so. It may be a Wikisource transcription fault or a misprint in the 1889 edition; the 1889 print was not checked.
- **Sāyaṇa** is printed in Müller's edition but was not re-read. The notes at 1:1 and 3:1 attribute positions to the commentarial tradition only in general terms.

---

## Glossary changes for review

### Central glossary (`content-pub/i18n/translation-glossary.json`)

**Version:** 6.2.0 → 6.3.0, released 2026-12-01, scopeNote prepended.

**Sequencing caution:**
- The working copy already held an uncommitted 6.2.0 from the shatapatha-flood-woh Editor pass (sourceLanguages `sa`, new entry `manu-vedic-ancestor-first-sacrificer-flood-survivor-cross-corpus`).
- 6.3.0 was layered on top and leaves that work intact. Commit the two in that order.
- If the other pass rewrites the file from an older load, re-apply the three changes below. The script `scratchpad/rvsel_editor_apply.py` does this; it asserts version 6.2.0 before writing.

**Changes:**
- **Modified (spelling only):** `purusha-sukta-rv-10-90-cosmic-body-comparative-mythology-shiur-qomah-vedic-hebrew-bible`.
  - wohChoice was 'Puruṣa-sukta (preserved untranslated as proper-name title)' and is now 'Puruṣa-sūkta (…)'.
  - Reason: it matches the entry's own `translit` and the book title. The Editor agrees with the Translator that this was a slip.
  - Treated as a patch-level correction inside the minor bump, not as a major modification, because the decision is unchanged.
- **appliesTo extended:**
  - `purusha-sukta-…` += RVSEL-WOH-2:1. It still governs the title only.
  - `yima-yama-son-of-vivanghat-vivasvant-first-mortal-king-indo-iranian-cross-corpus` += RVSEL-WOH-1:46.
- **Flagged, not changed (needs verification before any edit):**
  - The Puruṣa entry's `standardEnglish` attributes the form 'Puruṣa-sukta' to Doniger 1981. Her spelling was not checked, so it is left as is.
  - The entry's rationale cites "J. Brereton, 'The Ṛgvedic Puruṣa-sūkta', *JAOS* 119 (1999)". As far as the Editor knows, Brereton's article in JAOS 119 (1999) is 'Edifying Puzzlement: Ṛgveda 10.129 and the Uses of Enigma'. The citation may conflate the two. The classic study of the hymn is W. N. Brown, 'The Sources and Nature of *puruṣa* in the Puruṣasūkta (Rigveda 10.90)', JAOS 51 (1931).
  - Correcting the rationale would be a modification of an existing entry and should follow verification.
- **Proposals for later promotion to central (not done now; overlay first):** `deva-gods`, `rta-order` (with an Avestan *aṣ̌a* cross-reference) and `sat-asat` should move to central once a second Sanskrit book (e.g. shatapatha-flood-woh) uses the same lemma.

### Per-translation overlay (`rig-veda-selections-woh/_translation-glossary.json` v1.0.0, new)

| Entry | claim_type |
|---|---|
| `romanization-name-and-rendering-convention-rig-veda-selections-woh` | `direct` |
| `bracket-and-supplement-convention-rig-veda-selections-woh` | `direct` |
| `first-printing-copy-text-and-reference-translation-policy-rig-veda-selections-woh` | `direct` |
| `deva-gods-rig-veda-selections-woh` | `direct` |
| `rta-order-rig-veda-selections-woh` | `inferred` |
| `vyoman-heaven-rig-veda-selections-woh` | `direct` |
| `svadha-self-power-rig-veda-selections-woh` | `inferred` |
| `purusa-the-purusa-rig-veda-selections-woh` | `inferred` |
| `sat-asat-being-non-being-rig-veda-selections-woh` | `inferred` |
| `ekam-that-one-rig-veda-selections-woh` | `inferred` |
| `kasmai-devaya-refrain-interrogative-rig-veda-selections-woh` | `direct` |
| `wheel-and-chariot-vocabulary-no-calendrical-gloss-rv-1-164-rig-veda-selections-woh` | `direct` |
| `pada-track-foot-quarter-rig-veda-selections-woh` | `inferred` |
| `vac-speech-lowercase-rig-veda-selections-woh` | `inferred` |
| `akshara-syllable-rig-veda-selections-woh` | `inferred` |
| `vedic-ritual-terms-kept-or-translated-rig-veda-selections-woh` | `inferred` |
| `kavi-rsi-vipra-poet-seer-rig-veda-selections-woh` | `inferred` |
| `asu-atman-prana-breath-self-rig-veda-selections-woh` | `inferred` |
| `names-kept-and-names-translated-rig-veda-selections-woh` | `inferred` |
| `varna-class-names-brahmin-rajanya-vaishya-shudra-rig-veda-selections-woh` | `inferred` |
| `dharman-mahiman-naka-first-ordinances-rig-veda-selections-woh` | `inferred` |
| `pashun-tan-cakre-rv-10-90-8-rig-veda-selections-woh` | `direct` |
| `tapas-kama-salila-abhu-nasadiya-rig-veda-selections-woh` | `inferred` |
| `visrsti-dadhe-adhyaksa-creation-overseer-rv-10-129-6-7-rig-veda-selections-woh` | `inferred` |
| `avarivah-rajas-stirred-airy-realm-rig-veda-selections-woh` | `inferred` |
| `suparna-pippala-fair-winged-berry-rig-veda-selections-woh` | `inferred` |
| `aghnya-inviolable-cow-rig-veda-selections-woh` | `direct` |

### Book-wide conventions settled (the Translator's one-time questions)

- **IAST names:** stem forms, except that agent nouns in *-ṛ* take *-ar* (Hotar, Savitar).
- **Brackets:** `[ ]` only for supplied words. There are no parentheses in the line.
- **devá:** 'gods', lowercase.
- **ṛta:** 'order'.
- **vyòman:** 'heaven'; *paramá vyòman* 'the highest heaven'.
- **svadhā́:** 'self-power'.
- **púruṣa:** 'the Puruṣa'.
- **sat / asat:** 'being / non-being'; 'what is one' at 1.164.46.
- **The One:** capital only for the neuter first principle.
- **10.121 refrain:** interrogative, 'Which god shall we worship with oblation?'.

---

## Addendum — post-review revision (2026-12-01)

The Reviewer returned 81 approve / 4 revise / 0 flag. The founder gave advance sign-off ("all as recommended"). Applied:

- **2:12.** *kṛtáḥ* agrees with *rājanyàḥ*. English is now 'the rājanya was made his two arms'. The note and the varṇa overlay entry are updated to match.
- **1:48.** English is now 'In it, together, three hundred are fixed like pegs, and sixty that do not move to and fro'. The second *ná* is read as the negation; Griffith supports this. The double comparison moves to the note as an alternative. The wheel overlay entry is updated to match.
- **1:43.** English is now 'above this lower one', as at 17–18, and the note is updated.
- **2:3 WoH note.** 'and that being is in turn part of another, without end' is replaced. The note now quotes 'all is in all' (ETTMTTP-2:31) and 'the infinitely large and the infinitely small' (ETTMTTP-2:32); both quotations were verified in data-library EN.
- **4:7 note.** Adds the reflexive reading of *dadhé* ('whether it established itself or not'), attributed generally.
- **Central Puruṣa-sūkta entry (6.3.0 → 6.3.1, patch).**
  - The Brereton 1999 citation is replaced by W. N. Brown, *JAOS* 51 (1931), on the Puruṣa-sūkta.
  - Witzel's chapter is dated 2003, in both rationale and standardEnglish.
  - `literal` is now 'the Hymn of the Man (Puruṣa)'.
- **Kept unchanged:** the four WoH notes, 'gods' for *devá*, and 'order' for *ṛta*.
- **Versions:** overlay 1.0.0 → 1.0.1. Chapter statuses are unchanged.
