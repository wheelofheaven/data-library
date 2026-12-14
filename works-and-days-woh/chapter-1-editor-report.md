# Chapter 1 Editor Report

**Scope:** Works and Days 109–201, the five races (96 line objects, including the papyrus-only fragments 173a–e).
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-14.
**Chapter state after this pass:** `translation.status` = `editor-review`, `translation.version` = `1.0.0-rc1`; `editorial_questions[]` cleared (35 → 0); commentary on 41 lines; `glossaryRefs` on 65 lines.
**Overlay:** new `data-library/works-and-days-woh/_translation-glossary.json` v1.0.0 (25 entries).
**Not modified:** the central glossary (www copy, v2.93.0), the theogony-woh overlay (v1.3.0), `source-grc-1.json`, `_meta.json`, and every other book.

**Surface (`i18n.en`) changes, three, each governed by an entry:**

| Line | Draft | Now | Entry |
|---|---|---|---|
| 126 | and it received this kingly prerogative. | and this kingly prerogative they received. | `number-anomalies-in-c-rendered-by-sense-erga` |
| 165 | it led to Troie, … | it led to Troia, … | `place-name-greek-forms-block-c-theogony` (extension) |
| 173c | … […] thus […] | … […] so […] | `papyrus-only-fragments-preserved-words-only-erga` |

All other English is the Translator's draft, unchanged.

---

## Speculative entries requiring sign-off

**None.** No `claim_type=speculative` entry was created. The overlay has 24 `direct` entries and 1 `inferred` entry (`ethea-custom-abode-erga`, see below). So there is no speculative gate on the status. The founder decisions below still apply before the status moves past `editor-review`.

---

## Items needing a founder decision

### 1. `ERGA-137` — C's *καὶ ἤθεα* (entry `ethea-custom-abode-erga`, `inferred`)

**Issue:** C reads *ἣ θέμις ἀνθρώποισι καὶ ἤθεα* on a clear image. Rzach reports no variant, which implies *κατ' ἤθεα* in every manuscript, C included. The translation follows C ('which is right for humans, and customary'), with *ἤθεα* taken as a second predicate meaning 'custom'. That sense is Hesiodic (WD 67, 78; Th. 66). No edition prints *καί*.
**Options considered:** (A) C's *καί*, as translated; (B) *κατ' ἤθεα* 'in their dwellings' (Evelyn-White's sense); (C) *κατ' ἤθεα* 'according to their customs'.
**Why escalating:** this is the only construal in the chapter that no edition supports, and the reading conflicts with Rzach's report. *Καί* and *κατ'* can look alike in minuscule abbreviation. **Recommendation:** check the Gallica image for a compendium before sign-off. If C plainly has *καί*, ship (A) as `inferred`. If the stroke is ambiguous, switch to (B) and record C as a variant.

### 2. `ERGA-109 / 143 / 180` — *μερόπων ἀνθρώπων* (entry `meropes-anthropoi-mortal-men-erga`)

**Issue:** 'mortal men' is kept, following convention (Evelyn-White). But the same English stands for *θνητῶν ἀνθρώπων* at 123 and 201, so a reader of the English cannot tell the two formulas apart.
**Options considered:** 'mortal men' (kept); 'articulate-speaking men' / 'speech-endowed' (the ancient etymology); epithet left out; transliterated.
**Why escalating:** this is a choice of house style with no right answer in philology. **Recommendation:** keep 'mortal men' and leave the distinction to the commentary.

### 3. `ERGA-122` — *δαίμονες* 'spirits' vs 'daimones' (entry `daimones-spirits-golden-race-erga`)

**Issue:** 'spirits' matches Evelyn-White and the Theogony translation (THEO-991). But it can suggest disembodied souls, which the Greek does not say. The site is salient for Wheel of Heaven (beings who watch over humans).
**Options considered:** spirits (kept); daimones (transliterated); divinities; guardian spirits.
**Why escalating:** the choice will become the precedent for every later Greek text in the corpus. **Recommendation:** keep 'spirits' for consistency with the signed-off Theogony translation, and leave the note on its sense in the commentary.

### 4. `ERGA-134` — C's *ἐδύνατο* (entry `number-anomalies-in-c-rendered-by-sense-erga`)

**Issue:** the singular does not scan (the sixth foot needs *-ναν-*), so it is a scribal slip, and the English translates the plural. The form may also be a misread transcription, if a nasal suspension stroke was missed on the microfilm.
**Why escalating:** this needs an image check only, not a translation decision. **Recommendation:** recheck the image. Either way the English stands. If a stroke is visible, correct `source-grc-1.json` to *ἐδύναντο* and shorten the commentary.

### 5. `ERGA-126` — surface change to the plural (same entry)

**Issue:** C's *ἔσχεν* is an open check (it may be *ἔσχον*). The draft translated it literally as 'it received'. Every subject from 122 to 125 is plural, so the English now reads 'this kingly prerogative they received'.
**Recommendation:** ship, and keep the open check on the image list.

### 6. `ERGA-165` — 'Troia' (extension of `place-name-greek-forms-block-c-theogony`)

**Issue:** the Theogony convention normalizes Ionic and epic spellings to the standard Greek form (Hestia for *Ἱστίην*, Parnassos for *Παρνησ-*). So the Ionic *Τροίην* becomes 'Troia', not the draft's 'Troie' and not the exonym 'Troy'. Helen stays 'Helen' on the precedent of 'Achilles' in the Theogony translation.
**Recommendation:** ship 'Troia'. 'Troy' would breach the signed-off rule against exonyms (Krete, Neilos).

### 7. `ERGA-166` — surface marking of the line absent from P.Berol. 21107

**Issue:** the founder ruling of 2026-12-14 keeps the line. The open point is whether the reading surface should also mark it visually. It is now unmarked, with the omission stated in commentary, following the Theogony athetized-lines precedent.
**Recommendation:** leave it unmarked. A visual marker belongs to the reader UI, not to this file.

### 8. `ERGA-173c` — *ως* rendered 'so'

**Issue:** the DCLP text prints *ὣς* 'thus'. If the accent is editorial, the word could also be *ὡς* 'as, so that'. 'So' does not decide between them.
**Recommendation:** check on the papyrus image whether an accent is written. If *ὣς* is written, 'thus' may return.

### 9. Overlay mechanism — extension entries keep their home ids

**Issue:** the brief asked for the extensions of reused entries to go in this overlay. Five entries therefore keep their home ids, so that one decision keeps one id across the corpus: `theogony-name-and-title-conventions`, `place-name-greek-forms-block-c-theogony`, `dialectal-theonym-normalization-theogony`, `time-geras-moira-honor-vocabulary-theogony`, and the central `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus`. Each carries an `extends` pointer (file, version, id) and lists ERGA refIds only. `build_translation_datasets.py` reads only the book's own overlay, so the ERGA `glossaryRefs` now resolve. A tool that merges all overlays by id would see duplicate ids.
**Options considered:** (A) same ids with `extends` (done); (B) new `-erga` ids that adopt the decision by reference; (C) promote the ERGA refIds into the home files (not allowed this round).
**Recommendation:** keep (A). Later, promote the paradise-by-negation refIds (ERGA-112–116) into the central entry's `appliesTo`, and the four Hesiodic conventions into a shared Hesiod scope.

---

## Unresolved editorial questions

**None remain in the chapter file.** All 35 were resolved into entries (mapping below); the founder items above are the ones resolved with a recommendation that needs confirmation.

| # | refId | Resolution | Entry |
|---|---|---|---|
| 0 | 109 | New overlay opened; reused conventions extended by id | five extension entries |
| 1 | 109 | 'mortal men' kept; founder item 2 | `meropes-anthropoi-mortal-men-erga` |
| 2 | 109 | race / generation | `genos-genee-race-generation-erga` |
| 3 | 110 | 'made' | `poieo-made-races-erga` |
| 4 | 111 | 'in the time of Kronos, when he was king in heaven' | `kronos-golden-race-time-erga` |
| 5 | 119 | 'dwelt upon their lands'; 120 absent from C | `erga-works-fields-erga`, `copy-text-witness-apparatus-convention-erga` |
| 6 | 122 | 'spirits'; founder item 3 | `daimones-spirits-golden-race-erga` |
| 7 | 125 | 'clothed in mist' | `aer-mist-erga` |
| 8 | 126 | plural sense, surface change; founder item 5 | `number-anomalies-in-c-rendered-by-sense-erga` |
| 9 | 134 | 'outrage' throughout; *ἐδύνατο* = slip; founder item 4 | `hybris-outrage-erga`, `number-anomalies-in-c-rendered-by-sense-erga` |
| 10 | 136 | 'blessed' throughout; islands lower case | `makares-blessed-erga` |
| 11 | 137 | C's *καί* translated; founder item 1 | `ethea-custom-abode-erga` |
| 12 | 141 | C's *θνητοί* translated | `makares-blessed-erga`, apparatus convention |
| 13 | 145 | 'from ash-trees' | `ek-melian-ash-trees-erga` |
| 14 | 146 | papyrus *ὕβριος* | apparatus convention, `hybris-outrage-erga` |
| 15 | 148 | 'unapproachable'; fill noted | `aplatoi-unapproachable-erga`, apparatus convention |
| 16 | 150 | no English change | apparatus convention |
| 17 | 159 | 'divine … heroes … demigods' | `heroes-hemitheoi-erga` |
| 18 | 160 | C's dative 'in the former generation' | `genos-genee-race-generation-erga`, apparatus convention |
| 19 | 162 | Thebe, Kadmeian, Oidipous, Troia, Helen; founder item 6 | name and place-name extensions |
| 20 | 166 | unmarked; founder item 7 | apparatus convention |
| 21 | 168 | papyrus *ἐν πείρασι* | apparatus convention |
| 22–26 | 173a–e | preserved whole words only; 173c 'so'; founder item 8 | `papyrus-only-fragments-preserved-words-only-erga` |
| 27 | 174 | no English change | apparatus convention |
| 28 | 177 | C's future kept | `iron-race-prophetic-tenses-erga` |
| 29 | 181 | birth sense | `geinomenoi-grey-at-birth-erga` |
| 30 | 187 | 'watchful regard'; *οὔτε* noted | `opis-divine-regard-erga` |
| 31 | 192 | 'reverence' / 'Aidos and Nemesis' | `personified-abstractions-iron-race-erga` |
| 32 | 195 | 'Envy' | `personified-abstractions-iron-race-erga` |
| 33 | 199 | future 'will go' | `iron-race-prophetic-tenses-erga` |
| 34 | 135 | open checks, no English change | apparatus convention |

---

## Open image checks (no decision needed; do before sign-off where marked)

- **C (Gallica, higher resolution):** 134 (nasal stroke), 137 (*καί* vs *κατ'* compendium, **before sign-off**), 126 *ἔσχεν*, 121 final ν, 135 *ἀθανάτοις*, 142 *ὀπηδῆ*, 111 *ἐβασίλευεν*.
- **P.Genav. 94 (Geneva images):** 113, 160 *γενεή*, 177 *[π]αύονται*, and the accent at 173c.
- **P.Oxy. 3222:** one reader only (146, 148, 150).

---

## Glossary changes for review

### Central glossary

- No changes made. **Recommendation for the orchestrator:** add ERGA-112, 113, 114, 115 and 116 to `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus` `appliesTo` in the next central bump. This is a minor bump with no change to any semantic field.

### Theogony overlay

- No changes made.

### Per-translation overlay (`works-and-days-woh/_translation-glossary.json` v1.0.0, new)

Added, new decisions:
- `copy-text-witness-apparatus-convention-erga` (claim_type: `direct`)
- `papyrus-only-fragments-preserved-words-only-erga` (claim_type: `direct`)
- `number-anomalies-in-c-rendered-by-sense-erga` (claim_type: `direct`)
- `meropes-anthropoi-mortal-men-erga` (claim_type: `direct`)
- `genos-genee-race-generation-erga` (claim_type: `direct`)
- `poieo-made-races-erga` (claim_type: `direct`)
- `kronos-golden-race-time-erga` (claim_type: `direct`)
- `erga-works-fields-erga` (claim_type: `direct`)
- `daimones-spirits-golden-race-erga` (claim_type: `direct`)
- `aer-mist-erga` (claim_type: `direct`)
- `hybris-outrage-erga` (claim_type: `direct`)
- `makares-blessed-erga` (claim_type: `direct`)
- `ethea-custom-abode-erga` (claim_type: `inferred`)
- `ek-melian-ash-trees-erga` (claim_type: `direct`)
- `aplatoi-unapproachable-erga` (claim_type: `direct`)
- `heroes-hemitheoi-erga` (claim_type: `direct`)
- `iron-race-prophetic-tenses-erga` (claim_type: `direct`)
- `geinomenoi-grey-at-birth-erga` (claim_type: `direct`)
- `opis-divine-regard-erga` (claim_type: `direct`)
- `personified-abstractions-iron-race-erga` (claim_type: `direct`; applies the principle of `personified-abstractions-nyx-eris-brood-theogony` without extending it, so ERGA-200 no longer cites the Theogony entry)

Added, extensions of reused decisions (same id, `extends` pointer, ERGA refIds only):
- `theogony-name-and-title-conventions` (`direct`): 111, 138, 145, 158, 163, 165, 168, 171
- `place-name-greek-forms-block-c-theogony` (`direct`): 110, 128, 139, 162, 165, 197; new case Τροίη → Troia
- `dialectal-theonym-normalization-theogony` (`direct`): 153
- `time-geras-moira-honor-vocabulary-theogony` (`direct`): 126, 138, 142, 185, 192, 173c
- `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus` (central; `direct`): 112–116
