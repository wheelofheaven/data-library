# Chapters 4–6 Editor Report — Enūma eliš IV:93–146, V:1–26, VI:1–44

Editor pass, 2026-12-02. Book `enuma-elish-woh`, 124 lines, 50 editorial questions.

## Status

- `translation.status`: `draft` → `editor-review` (all three chapters)
- `translation.version`: `1.0.0-draft` → `1.0.0-rc1`
- `translation.glossaryVersion`: `6.3.1` → `6.4.0`
- `translation.overlayGlossaryVersion`: new, `1.0.0` (`_translation-glossary.json`, 23 entries: 18 direct, 4 inferred, 1 speculative)
- `editorial_questions[]`: 50 → 0
- `notes.official`: written on 120 of 124 lines (IV 52/54, V 26/26, VI 42/44)
- No `translit`, `fills`, `witness_primary` or source-file field was changed

The status stays at `editor-review` until the speculative entry below is signed off.

`textual_note` is not rendered by the reader, so each note carries the line's witness information in a closing *Witnesses.* paragraph, with the notation converted. The repeated "Copy text BM 93016 …" sentence is kept only at IV:120.

---

## Speculative entries requiring sign-off

### `vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish`

**Source:** Enūma eliš VI:5–8, 13–16, 32–36 (*lubnīma lullâ*; *nišū lippatkū*; *ina dāmēšu ib-[x] amēlūtu*)
**WoH choice:** No English is changed. A labelled paragraph in the VI:33 note reads the passage as a Babylonian memory of the Elohim's creation of humankind. The anchors are the framework identity of the Anunnaki and the Elohim (woh-claim-0002), TBWTT-2:25–27 ('a man like ourselves, artificially'; 'in our image') and ETTMTTP-3:218 ('scientifically').
**Why speculative:** That the gods plan and make humankind is in the text, and the Mesopotamian anthropogony pattern is a scholarly commonplace. Reading this tablet as testimony to the event the canon narrates goes beyond any single source. The note states the differences plainly:
- In the canon no maker is killed or punished.
- The canon's motive is the makers' science, under the restriction to leave humankind primitive (TBWTT-2:25), not relief from toil (VI:8, 36).
- The tablet names only blood, and its verb of making (VI:33) is lost. The reading supplies neither.
**Recommendation:** ship as an apparatus-only speculative entry. This follows the shatapatha-flood-woh precedent (a labelled paragraph, an entry that governs no English).

Not speculative but worth a look: two labelled **Wheel of Heaven notes** that carry no new claim.
- **V:6 (Nēberu).** The note states that Sitchin's 'Nibiru' planet is not in the line and that WoH does not adopt it. It cites the article 'Are the Anunnaki the Elohim?' and TBWTT-5:52. It is governed by a direct entry.
- **VI:20 (Anunnaki).** The note states the framework identity (woh-claim-0002) in direct voice and says that the line itself does not state it.

One further WoH note is inferred, not speculative:
- **V:4 calendar.** A structural parallel with TBWTT-2:17–18. It covers the subject only, and the difference in kind (decree against observation) is stated.

**IV:137–138** has a short labelled note only. It says the canon comments on Genesis 1:6–7 (TBWTT-2:11–12), not on this tablet, and that the project does not read the sky made from Tiamat's body as a physical event. There is no entry, because the note makes no claim.

---

## Rulings requested in the brief

### 1. Fill notation (question at IV:106): **[word], applied throughout**

- The central `lacuna-bracket-convention-…` already defines [word] as "restored from another manuscript witness", which is exactly a labelled fill. Two other overlays (vendidad-woh, gospel-of-thomas-woh) use ⟨ ⟩ for editorial supply with no source wording. Keeping ⟨ ⟩ here would give one mark opposite meanings across books.
- The founder rule (library-sources.md) requires the label to be kept in the data. It does not prescribe ⟨ ⟩. The label is in `fills` and in every note.
- Applied: ⟨ ⟩ → [ ] in the English of 34 lines (37 English changes in all, see below), and in every `textual_note`. […] stays for unfilled gaps; ( ) stays for English supplied for idiom only. Partial names keep the bracket inside the word ('[…]gu', 'Ti[…]').
- Governed by the new overlay entry `fill-notation-witness-filtered-enuma-elish` (60 lines) and the central lacuna entry, which now has an Enūma eliš addendum and appliesTo. `translation.fillConvention` has been rewritten.
- **For the founder:** if the brief's ⟨ ⟩ was a deliberate founder choice, not just the Translator's default, say so and I will revert. The reversal is mechanical.

### 2. Chapter-6 title: **retitled**

- The old title was "humankind made from the blood of Qingu". On the public-domain copy text the name is not legible (VI:29 {d}⸢x⸣-gu) and the verb of VI:33 is lost (ib-[x]).
- What the tablet does show is "the one who made war" (VI:23, 25, 29), the god bound and his blood severed (VI:31–32), "from his blood … humankind" (VI:33), and the plan that the people be fashioned (VI:14).
- New title: **"Tablet VI:1–44 — humankind from the blood of the god who made war"**. This is applied in `_meta.json`, the chapter `title` and the segment label.
- The `_meta` English subtitle and description were revised to match. The description now says the name (Qingu in the standard text) and the verb are damaged on the oldest public-domain tablet, and "Draft" became "Editor review".

### 3. imḫullu misquotation: **corrected in the central glossary**

- The rationale of `im-hul-imhullu-…` now quotes EE IV:96 as on K.3437+Rm.641 rev. 13: *imḫullu ṣābit arkati pānuššu umdaššir*. It adds IV:98 and records the correction. It also drops the unsupported "one of the seven weapons".
- appliesTo += IV:96, IV:98. wohChoice is unchanged.
- The same kind of error was found and corrected in two more entries:
  - `du-lum-dullu-…` misquoted EE VI:5 ("*lublum dāmī ešmeṣṣina eṭemmu*").
  - `shutu-cardinal-winds-…` cited "EE IV.96–104: Marduk's seven winds".

---

## Unresolved items for human judgement (none blocks rc1)

### `ENUM-WOH-IV:93`
**Issue:** NUN.ME (*apkal* 'sage') is not certain on CT 13 pl. 21.
**Options considered:** (A) translate 'the sage of the gods' and flag it; (B) […].
**Why escalating:** this is a sign-reading check, not a lexical one. A was taken. The older witness SU-1951.58 (STT I, 1957, not public domain) is better preserved here and stays an open check (source file).

### `ENUM-WOH-V:8`
**Issue:** {d}EN is read Bēl as written. In context it most likely denotes Enlil.
**Options considered:** (A) Bēl with a note; (B) Enlil; (C) 'the Lord'.
**Why escalating:** A was taken, keeping what the tablet writes. Confirm that a note is enough, rather than putting Enlil in the English.

### Central entry `anunnaki-igigi-mesopotamian-divine-classes-popular-fringe-acknowledgment-cross-corpus` (not modified)
**Issue:** The rationale says there is "No Raëlian-canon pre-resolution". This conflicts with the founder ruling of 2026-07-18 that the Anunnaki are the Elohim (framework claim woh-claim-0002, stated directly on /articles/anunnaki-and-the-elohim/ and in the VI:20 note).
The entry also lists "the Raëlian canon" among the cultural effects of Sitchin's *The 12th Planet* (1976). That is a chronology error: Le Livre qui dit la vérité appeared in 1974.
**Why escalating:** rewriting a central entry's framing is beyond this pass. Only appliesTo was extended (VI:20, 40). I recommend a separate revision.

### atrahasis-woh overlay `lullu-primeval-human-anthropogonic-keyword-atrahasis`
**Issue:** lullû is now used in two books and was promoted to central with the same wohChoice. The central appliesTo includes ATRA-WOH-I:192, 199.
**Why escalating:** atrahasis-woh files were not touched. Its overlay entry and chapter glossaryRefs should be pointed at the central id at that book's next pass, to remove the duplicate.

### Version number
The Editor charter calls for a semver-major bump when existing entries are modified. Project practice (6.3.0, 6.3.1) has used minor or patch for corrections that leave wohChoice and claim_type unchanged.
This pass uses **6.4.0**:
- Three additions.
- Three rationale corrections.
- One added conditional rule (`shutu-…`, undivinised winds).
- Three short scope addenda.
The orchestrator may prefer 7.0.0.

---

## English changes (each governed by a glossary entry)

| Lines | Change | Entry |
|---|---|---|
| 34 lines with fills | ⟨ ⟩ → [ ] | overlay `fill-notation-witness-filtered-enuma-elish`; central lacuna entry |
| IV:132 | 'the North Wind (Iltānu)' → 'the north wind' (no determinative; apposition to *šāru*) | central `shutu-cardinal-winds-…` (new undivinised rule) |
| IV:142, 143 | 'the abzu' → 'the Apsû' (Akkadian text; atrahasis-woh precedent) | overlay `apsu-akkadian-form-not-sumerian-abzu-enuma-elish` (central abzu ref removed from these lines) |

All other English is the Translator's. It was judged a defensible rendering of the copy text and its labelled fills; no word stands in the English that the tablets used do not have.

---

## Resolution of the 50 editorial questions

| Q | refId | Resolution |
|---|---|---|
| 4.0 | IV:93 | Tiamat, name only → **central** `tiamat-…` (new) |
| 4.1 | IV:93 | 'the sage of the gods' → overlay `apkal-ilani-…`; sign doubt escalated |
| 4.2 | IV:95 | net / snare → overlay `battle-weapons-and-bonds-…` |
| 4.3 | IV:96 | imḫullu: extension confirmed, quotation corrected (central); IV:99 plain 'fierce winds'; kept as a common noun |
| 4.4 | IV:96 | 'in her face' / 'swallow him' / 'her lips' → overlay `masculine-suffix-…` (inferred) |
| 4.5 | IV:97 | laʾātu 'to swallow' → same entry |
| 4.6 | IV:100 | 'her heart was seized' kept → overlay `body-of-tiamat-…`; alternatives in the note |
| 4.7 | IV:101 | 'He shot the arrow' → `battle-weapons-…` |
| 4.8 | IV:103 | kamû 'bind' throughout → `battle-weapons-…` |
| 4.9 | IV:116 | 'demons' → overlay `host-of-tiamat-…` |
| 4.10 | IV:117 | 'lead-ropes' → `battle-weapons-…` |
| 4.11 | IV:119 | Qingu (Kingu in the note) → overlay `qingu-kingu-name-…` |
| 4.12 | IV:121 | 'the Tablet of Destinies' → central `nam-…` (appliesTo += IV:121) |
| 4.13 | IV:124 | šūrišam(?) kept → overlay `surisam-crux-…` |
| 4.14 | IV:125 | anglicised sh/h; macrons only for Bēl, Nēberu → overlay `divine-and-temple-names-…` + central names addendum |
| 4.15 | IV:132 | 'the north wind' (English changed) → central `shutu-…` rule |
| 4.16 | IV:136 | kuppu(?) kept → overlay `kuppu-and-nun-masde-…` |
| 4.17 | IV:137 | 'like a fish for drying' → same entry |
| 4.18 | IV:139 | 'bolt', 'watchmen' kept → overlay `sky-structures-…` |
| 4.19 | IV:142 | 'the Apsû' (English changed) → overlay `apsu-…` |
| 4.20 | IV:144 | 'great shrine' (common noun) → `sky-structures-…` |
| 4.21 | IV:146 | Anu (Akkadian form) → `divine-and-temple-names-…` + central triad addendum |
| 4.22 | IV:146 | 'sanctuaries' → `sky-structures-…` |
| 4.23 | IV:106 | Ruling 1: [word] → `fill-notation-…` |
| 5.0 | V:1 | 'stations' → overlay `stations-stars-and-year-…` |
| 5.1 | V:2 | 'the constellations' → same |
| 5.2 | V:3 | […]; King's 'boundaries' in the note → `fill-notation-…` |
| 5.3 | V:4 | 'three [each]' → `stations-stars-and-year-…` |
| 5.4 | V:6 | Nēberu; 'bonds' → overlay `neberu-…` (with the labelled Sitchin note) |
| 5.5 | V:8 | Bēl, Enlil explained in the note → `stations-…`; escalated |
| 5.6 | V:9 | 'on both sides' → `stations-…` |
| 5.7 | V:11 | 'In her midst' → `body-of-tiamat-…` |
| 5.8 | V:12 | Nannaru → `divine-and-temple-names-…` |
| 5.9 | V:13 | 'a being of the night' → overlay `moon-phase-vocabulary-…` |
| 5.10 | V:14 | 'marked (him) out with a [crown]' → same |
| 5.11 | V:15 | phase terms kept; quotation opens at V:15 → same |
| 5.12 | V:19 | Shamash → `divine-and-temple-names-…` |
| 6.0 | VI:5 | 'Blood let me bind together' → overlay `blood-of-the-god-…` |
| 6.1 | VI:6 | 'a lullû' → **central** `lullu-…` (promoted); man/people/humankind → overlay `amelu-amelutu-nisu-…` |
| 6.2 | VI:8 | 'toil' (central dullu, appliesTo += VI:8, 36, quotation corrected); rest / relief → overlay `pasahu-…` |
| 6.3 | VI:9 | 'alter' at VI:9, 'Moreover' at VI:43 → overlay `sanu-alkakat-ersetu-…` (inferred) |
| 6.4 | VI:16 | 'the guilty one', 'the penalty' → overlay `the-guilty-god-…` (inferred) |
| 6.5 | VI:22 | 'under oath(?)' → overlay `inimma-crux-…` |
| 6.6 | VI:27 | […]; Igigi in notes only → `fill-notation-…`; central anunnaki appliesTo += VI:20, 40 |
| 6.7 | VI:28 | Lugaldimmerankia (meaning in the note) → `divine-and-temple-names-…` |
| 6.8 | VI:29 | '[…]gu', 'Ti[…]' → `fill-notation-…`, `qingu-kingu-name-…`; Ruling 2 |
| 6.9 | VI:32 | 'severed his blood' (literal) → `blood-of-the-god-…` |
| 6.10 | VI:33 | 'he […]'; both restorations in the note → `fill-notation-…`; Ruling 2 |
| 6.11 | VI:34 | 'from the […] of the gods'; dullu not applied → `fill-notation-…`, `pasahu-…` |
| 6.12 | VI:43 | 'the earth' → `sanu-alkakat-ersetu-…` |

---

## Glossary changes for review

### Central glossary (`data-content/i18n/translation-glossary.json`, 6.3.1 → 6.4.0)

- Added: `tiamat-akkadian-primordial-sea-goddess-enuma-elish-cross-corpus` (claim_type: `direct`)
- Added: `marduk-babylonian-chief-god-amar-utu-merodach-cross-corpus` (claim_type: `direct`; Merodach H4781, Bēl H1078)
- Added: `lullu-primeval-human-akkadian-anthropogony-cross-corpus` (claim_type: `direct`; promoted unchanged from atrahasis-woh)
- Modified: `im-hul-imhullu-…`
  - was: misquotation of EE IV:96 and 'seven weapons'
  - now: the tablet's text, IV:96 and IV:98
  - wohChoice unchanged; appliesTo += IV:96, 98
- Modified: `du-lum-dullu-…`
  - was: misquotation of EE VI:5
  - now: the KAR 164 / BM 92629 text, with Qingu's name marked as damaged on the PD copy
  - appliesTo += VI:8, 36
- Modified: `shutu-cardinal-winds-…`
  - EE reference corrected
  - new rule: undivinised winds rendered plainly
  - appliesTo += IV:132
- Scope addenda + appliesTo: `lacuna-bracket-convention-…` (84 ENUM refs), `sumerian-proper-name-transliteration-convention`, `an-enlil-nudimmud-cosmic-triad-cross-corpus`
- appliesTo only: `dingir-prefix-prose-drop-convention`, `digir-sumerian-divine-lexeme-cross-corpus`, `nam-sumerian-destiny-fate-cross-corpus` (IV:121), `anunnaki-igigi-…` (VI:20, 40)
- `scopeNote` prefixed with the v6.4.0 summary; `released` 2026-12-02

### Per-translation overlay (`enuma-elish-woh/_translation-glossary.json`, new, 1.0.0)

- Added (direct):
  - `fill-notation-witness-filtered-enuma-elish`
  - `apkal-ilani-sage-of-the-gods-marduk-epithet-enuma-elish`
  - `battle-weapons-and-bonds-enuma-elish`
  - `body-of-tiamat-anatomical-vocabulary-enuma-elish`
  - `kuppu-and-nun-masde-cruxes-iv-136-137-enuma-elish`
  - `host-of-tiamat-enuma-elish`
  - `qingu-kingu-name-enuma-elish`
  - `surisam-crux-iv-124-enuma-elish`
  - `divine-and-temple-names-akkadian-romanisation-enuma-elish`
  - `apsu-akkadian-form-not-sumerian-abzu-enuma-elish`
  - `sky-structures-parku-esgallu-mahazu-enuma-elish`
  - `stations-stars-and-year-tablet-v-vocabulary-enuma-elish`
  - `moon-phase-vocabulary-v-12-24-enuma-elish`
  - `neberu-crossing-star-not-sitchin-nibiru-enuma-elish`
  - `amelu-amelutu-nisu-human-vocabulary-enuma-elish`
  - `pasahu-tapsuhtu-mussuru-rest-and-relief-enuma-elish`
  - `inimma-crux-vi-22-enuma-elish`
  - `blood-of-the-god-dami-vocabulary-enuma-elish`
- Added (inferred):
  - `masculine-suffix-for-tiamat-and-laatu-swallow-iv-96-98-enuma-elish`
  - `sanu-alkakat-ersetu-change-the-ways-vi-9-43-enuma-elish`
  - `the-guilty-god-annu-arnu-tuqunta-enuma-elish`
  - `v-stars-and-calendar-structural-parallel-woh-note-enuma-elish`
- Added (speculative): `vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish`

---

## Citation discipline

- Dictionary references are given as "CAD [volume] s.v. [lemma]" (and AHw s.v.) without page numbers. The lullû entry keeps the page numbers already reviewed in atrahasis-woh.
- King 1902 and Langdon 1923 readings are cited only as the Translator recorded them from the reading aids (source files, textual notes, questions).
- Luckenbill 1921 and Dhorme are not cited in the notes, because their renderings were not checked in this pass.
- Gunkel 1895, Heidel 1942 and Tsumura 2005 are cited by title only, for the well-known Genesis comparison.
- Ebeling's *ib-[lul]* (VI:33) is cited as the Translator reported it.
