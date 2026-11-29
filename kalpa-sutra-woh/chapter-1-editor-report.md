# Chapter 1 Editor Report

**Book:** The Kalpa Sūtra (Kappasutta / Pajjosavaṇākappa), WoH Translation (KALPA-WOH)
**Chapter:** 1, the fivefold homage and Jinacaritra sūtras 1–30 (KALPA-1:0–30, 31 units)
**Source:** Hermann Jacobi (ed.), *The Kalpasûtra of Bhadrabâhu* (Leipzig 1879), pp. 33–41, in a project transcription (second reading 2026-11-29)
**Editor pass:** 2026-11-29 (claude-opus-5-5)
**Status at end of pass:** `editor-review`, version `0.1.0` → `1.0.0-rc1`. Overlay `_translation-glossary.json` `0.1.0` → `1.0.0`.

---

## Summary

This is the pipeline's first Prakrit text and the first text of the new `jain` tradition.
The Translator produced a careful literal draft but did not consult Jacobi's 1879 Prakrit–Sanskrit glossary and notes or Pischel.
The Editor read both:

- Jacobi's notes on sūtras 1–30 (pp. 99–104) and the relevant glossary entries (pp. 129–173), using the page images of the Wellcome copy b30094483. Tesseract served only as a reading aid; every entry cited below was checked visually on the page image.
- Pischel, *Grammatik der Prakrit-Sprachen* (1900), archive.org `grammatikderprak00pisc`, § 142.
- Jacobi's SBE 22 (1884), for the Kalpa Sūtra §§ 1–30, the *Ācārāṅga* II 15 parallel and the Introduction p. xxxi.

**Counts after the pass**

- Editorial questions: **34 of 34 resolved** and `editorial_questions[]` cleared. None is unresolvable, but four decisions are flagged below for the Reviewer and the founder.
- Overlay: **25 entries**. All 24 Translator entries were ratified; 13 of them were revised (6 with changed renderings, 7 with expanded rationale only) and 1 entry was added. The split is 20 `direct`, 5 `inferred`, **0 `speculative`**.
- English edits: changes in 18 units (1, 2, 5, 6, 7, 8, 10, 11, 12, 14, 16, 18, 19, 21, 22, 25, 27, 29), each one governed by a modified overlay entry:
  - the bracket convention (10 units)
  - the jāva marker (7 units)
  - the asterism gloss (1)
  - vakkaṃtī (2)
  - haya-hiyayā (12)
  - two hymn points and the hymn numerals (16)
  - visuddha-jāi-kula-vaṃsa (18, 21, 22, 25)
- Commentary: **22 of 31 units**. Sūtras 7–9, 11, 13, 20, 23, 24 and 26 have none, because they repeat material that is annotated elsewhere or do not diverge from the reference.
- Wheel of Heaven notes appear in **two units only** (KALPA-1:2 and KALPA-1:28). Each is labelled `inferred` (structural parallel), and each names the identification it does *not* make as `speculative`.
- `_meta.json` now describes a translated pilot: `chapterCount` 1, `paragraphCount` 31, and a description that states the scope honestly, namely what is translated, what is not, and the release-candidate status.

**Lens check.**
The translation line has no Wheel of Heaven vocabulary.
vimāna stays "vimāna", deva stays "deva", and saṃharaṇa stays "transfer".
The line contains no "gods" except in the fixed address "beloved of the gods".
It also contains no "craft", "Elohim" or "extraterrestrial".

---

## Speculative entries requiring sign-off

**No speculative glossary entry was created.**
Two speculative *identifications* are named in commentary only, so that readers can see how far the lens stops.
The commentary explicitly declines to make either of them.
The founder should still confirm the wording of both notes, because they are the accountability surface for this text.

### Commentary note, KALPA-1:2 (vimāna ≠ craft)

**Source:** *mahāvijaya-pupph'uttara-pavara-puṃḍarīyāo mahāvimāṇāo*, "from the great vimāna Pupphuttara".

**Label as written:** structural parallel (cyclical ages; a teacher who comes down from a celestial dwelling), labelled `inferred`.
The identification of Pupphuttara, or of vimānas generally, with the "flying craft" of TBWTT is labelled `speculative`, and the note says this text gives it no support.

**Why speculative:** In Jain cosmology a vimāna is a fixed palace-world in the upper tiers, where devas are reborn by karma.
In sūtras 0–30 no vimāna moves.
The Sanskrit-epic sense "aerial car" does not appear in this text.
The dictated canon does not mention Jainism, so a `framework` label is impossible.

**Recommendation:** ship the note as written.
Do not create an overlay entry.

### Commentary note, KALPA-1:28 (Hariṇegamesi and the transfer)

**Source:** sūtras 26–30, in which Hariṇegamesi transfers the embryo from Devāṇaṃdā to Tisalā on Sakka's order.

**Label as written:** structural parallel with TBWTT-4:3, labelled `inferred`.
The note quotes TBWTT-4:3 verbatim from `data-library/the-book-which-tells-the-truth/chapter-4.json`: "The creators therefore decide to bring forth a child issued from a woman and from one of their own".
It states the basic differences: paternity in TBWTT versus moving an already-conceived embryo here, and devas as mortal, karma-bound non-creators in a tradition that denies a creator.
Reading the procedure as a technical or medical operation by visitors, or identifying Hariṇegamesi with the Elohim, is labelled `speculative` and declined.

**Recommendation:** ship as written.
If the founder prefers the Oomoto-style ruling (no Raëlian reference in any note of a non-Raëlian text; see the 2026-07-03 ruling recorded in `oomoto-shinyu-woh/chapter-1.json`), delete the two "Wheel of Heaven note" paragraphs.
The rest of the commentary does not depend on them.

---

## Decisions flagged for Reviewer and founder attention

These were resolved by the Editor and are not open, but each changes the Translator's draft on a point where a specialist could disagree.

### `KALPA-1:2`: āhāra-/bhava-/sarīra-vakkaṃtīe

**Issue:** The draft read "passing over into [a new] nourishment, existence and body", taking vakkaṃtī in the sense vyutkrānti, "origination".

**Decision:** "with the departure from [divine] nourishment, [divine] existence and [the divine] body". This follows three sources:

- Jacobi's 1879 glossary, which gives vakkaṃtī = apakrānti at sūtra 2.
- Pischel § 142, which gives AMg. vakkanti = apakrānti and cites the Kappasutta.
- Jacobi's SBE 22, which renders the triad as cessation.

**Why flagged:** The vyutkrānti reading is current in later Jain technical usage.
The Editor did not have the Śvetāmbara commentaries in a PD edition to confirm the traditional gloss on this compound.

### `KALPA-1:16`: dīvo = "the lamp"

**Issue:** The Prakrit *dīva* can stand for either dīpa ("lamp") or dvīpa ("island").
The draft had "island". Jacobi's glossary assigns this occurrence to *dīpa*, and his SBE has "the light".

**Decision:** "the lamp", with "island" given as the alternative in commentary.

**Why flagged:** The Śakrastava's own commentarial tradition (Haribhadra's *Lalitavistarā*) also discusses the island reading.
The Editor did not consult it.

### `KALPA-1:12`: haya-hiyayā

**Decision:** The phrase is treated as the end of the jāva span ("… and so on as above … in heart"), matching sūtras 8 and 27 and Jacobi's "&c. (see § 5)".
The draft's "her heart struck [with joy]" is dropped.

**Why flagged:** *haya* may be a misprint or a genuine variant, and only a manuscript check would settle it.

### `KALPA-1:18` (also 21, 22 and 25): visuddha-jāi-kula-vaṃsa

**Decision:** "of pure birth, family and lineage", replacing the draft's "of pure caste, lineage and descent".
The commentary quoted by Jacobi glosses jāti as mother's line and kula as father's line, and Jacobi renders "pure descent on both sides".

**Why flagged:** The change removes the word "caste" from the line.
The status hierarchy itself is still stated in full in the line, and KALPA-1:17's commentary discusses it openly: the brahmin family is listed with low and beggars' families, poverty also disqualifies, the comparison with the Buddhist rule in Jātaka I 49 is drawn, and the Digambara rejection is noted.
The Reviewer should confirm that the line does not soften the passage.

---

## Resolution of the 34 editorial questions

| # | refId | Question | Resolution |
|---|---|---|---|
| 1 | 0 | name convention | Ratified as drafted: Prakrit names with ṃ as printed and Skt. on first use; technical terms in Skt. form. |
| 2 | 0 | namokkāra renderings | Ratified: teachers / preceptors / monks. Jacobi's renderings are noted in commentary. |
| 3 | 1 | bhagavaṃ | Ratified: "the Venerable Ascetic Mahāvīra", which is Jacobi's form and neutral. "Lord" would be theistic and "Blessed One" Buddhist in colour. |
| 4 | 1 | paṃca-hatthuttare | **Changed** to "five [auspicious events]", the commentary's *pañca kalyāṇakāni* (Jacobi's note 1). First use now reads "Hatthuttarā (Skt. Hastottarā, i.e. Uttaraphalgunī)", per Jacobi's glossary. |
| 5 | 1 | nāṇa-daṃsaṇa; parinivvue | Ratified: "knowledge and perception" (commentary: particular vs. general cognition) and "attained final nirvāṇa". |
| 6 | 2 | Pupphuttara epithets | Ratified. The commentary in Jacobi's note 2 supports reading Pupphuttara as the name with epithets; his glossary has "Pupphuttara, name of a vimāna". |
| 7 | 2 | 75 vs 72 years | Follow the Prakrit (75), on three grounds: Jacobi's own glossary gives *paṃcahattarī* = pañcasaptati; Kalpa Sūtra 147 leaves 3 y 8½ m after a 72-year life; and Jacobi's *Ācārāṅga* translation has 75. New overlay entry `prakrit-over-sbe22-divergences`. |
| 8 | 2 | vakkaṃtī triad | **Changed** to "departure from …". See the flagged decisions above. |
| 9 | 2 | two Kuṃḍaggāmas | Ratified: "the brahmin town / the kṣatriya town of Kuṃḍaggāma" renders the compound. Jacobi's "part of the town" is interpretive; the *Ācārāṅga* calls them southern and northern settlements. |
| 10 | 2 | Jālaṃdhara | Ratified: "Jālaṃdhara (Skt. Jālandhara)". Jacobi's patronymic *Jālandharāyaṇa* is not the form printed in this text. |
| 11 | 4 | vimāṇa / bhavaṇa | Ratified as one dream, "a vimāna or palace". Jacobi's glossary lemmatises *vimāṇa-bhavaṇa* at 4, and the commentary in his note 4 states the either/or rule. This settles the second reader's open query: whatever the stray mark is, the reading is one item. |
| 12 | 6 | jāva display | Kept visible and changed to an **unbracketed** "… and so on as above …", because jāva is a source word. The omitted passages are not expanded. |
| 13 | 6 | numerals and brackets | **New convention:** [ ] for translator supplements only; { } for Jacobi's manuscript brackets and parentheses; ( ) for Skt. name glosses and the hymn numerals (1)–(9). The reduplication renderings are ratified. |
| 14 | 5 | oggaha / īhā | Ratified as drafted: "grasped … / entered upon deliberation / grasped the meaning". |
| 15 | 5 | split parentheses | Ratified, now in braces: "{she saw those dreams;} having seen {those dreams}". |
| 16 | 8 | kayaṃbuya / kalaṃbuya / nīpa | Ratified: kadamba in 5 and 8, nīpa in 15. |
| 17 | 10 | Saṭṭhitanta | Ratified as a title. The commentary's identification with Sāṃkhya and Jacobi's "sixty categories" are given in commentary. |
| 18 | 12 | haya-hiyayā | **Changed** to the end of the jāva span. See the flagged decisions above. |
| 19 | 14 | numbers in Sakka's court | Follow the Prakrit in all three places (32 lakh vimānas, 33 trāyastriṃśas, 4 × 84,000 bodyguards). Covered by the new overlay entry. |
| 20 | 14 | 'haya; aray'-aṃbara | Ratified: "continuous" (one of the commentary's two glosses) and "spotless" (Jacobi's glossary: *araya* = a-rajas). The alternatives are in commentary. |
| 21 | 14 | kappa vs heaven | Ratified "heaven", stays `inferred`. It also avoids confusion with the *kappa* ("rule") of the book title and the *kevala-kappa* ("entire") of sūtra 15. |
| 22 | 14 | deva vs god | Ratified "deva", stays `inferred`. Proposed as a central policy entry (see below). |
| 23 | 2 | vimāna kept | Ratified. Proposed as a central entry (see below). |
| 24 | 16 | four hymn points | (a) "givers of life" ratified; (b) **changed** to "the lamp"; (c) "cast off the veil" ratified; (d) **changed** to "those who make [others] conquer", following Jacobi's glossary entry on *jāvaya*, "from the causative of √ji". |
| 25 | 16 | nāmadheya | Read as one word, which Jacobi's glossary lemmatises at 16. The open query is closed. |
| 26 | 19 | grantha mark | Ratified: omitted from the English, kept in `text`, explained in commentary. |
| 27 | 19 | nāma-gotta | Ratified: "the karma of name and gotra". Jacobi's glossary gives nāma = nāman at 19, and Kalpa Sūtra 147 lists "name and family" karma. |
| 28 | 19 | joṇī-jammaṇa-nikkhamaṇa | Ratified: "by issuing in birth from the yoni", matching the commentary's "going out through the yoni for birth". |
| 29 | 19 | (māhaṇa-kulesu vā) | Kept, now in braces: "{or brahmin}". |
| 30 | 27 | gem names | Ratified in mixed form. The commentary's two views (simile vs. actual gem particles) are given in commentary. |
| 31 | 27 | samugghāya; "as the deva commands" | Ratified. Jacobi's glossary gives samugghāya = samudghāta, and the commentary's description of the daṇḍa is in commentary. |
| 32 | 28 | adjective chain | Ratified: *cheya* = cheka, "skilful", *uddhuya* = uddhūta, per Jacobi's glossary. |
| 33 | 26 | print variants | Ratified: levelled in the English, kept as printed in `text`. |
| 34 | 30 | hiyāṇukaṃpaya | Ratified: "benevolent and compassionate". Jacobi's glossary has anukaṃpaya = anukampa(ka) at 30. |

---

## Glossary changes for review

### Central glossary

No changes; the brief forbids editing the central glossary this round.
The central glossary (v6.0.0) has no *vimāna* or *deva* lemma.
The Editor proposes two entries:

- **Proposed `vimana`** (claim_type `direct`), wohChoice "vimāna" kept untranslated, glossed "celestial palace / dwelling".
  - It would apply to the Kalpa Sūtra and to future Sanskrit and Pali texts (the Buddhist pilot candidates on the roadmap; the epics if added).
  - The rationale should state the text-dependent sense: an abode in Jain and Buddhist cosmology, a palace or aerial car in the Sanskrit epic.
  - Any "craft" reading should be confined to labelled commentary, never placed in the line.
  - This is cross-corpus by design, so the decision should be made once.
- **Proposed `deva-policy`** (claim_type `inferred`), a project-wide convention.
  - Keep *deva*/*devī* (and Pali *deva*) untranslated in Indic texts.
  - Do not render them as "god(s)" and do not map them onto "Elohim".
  - Fixed idioms such as *devānuppiya* / *devānaṃpiya* ("beloved of the gods") are the exception.
  - Rationale: the Indic devas are mortal, karma-bound beings within the world. Rendering them "gods" invites a confusion with the creator vocabulary that the Wheel of Heaven glossary keeps for Elohim/Yahweh.

### Per-translation overlay (`kalpa-sutra-woh/_translation-glossary.json`, 0.1.0 → 1.0.0)

- Added: `prakrit-over-sbe22-divergences-kalpa-sutra-woh` (claim_type: `direct`)
- Modified: `stock-formula-abbreviation-and-bracket-convention-kalpa-sutra-woh`. Was: one bracket type for supplements and manuscript marks, with jāva as "[and so on, as above]". Now: [ ] / { } / ( ) split, jāva unbracketed, and 12 haya-hiyayā as the end of the span. Reason: auditability.
- Modified: `nakkhatta-and-calendar-kalpa-sutra-woh`. Was: "five [events]" with the Hatthuttarā gloss only. Now: "five [auspicious events]", with "i.e. Uttaraphalgunī" at first use. Reason: Jacobi's note 1 and his glossary.
- Modified: `descent-womb-entry-and-transfer-kalpa-sutra-woh`. Was: vakkaṃtī = "passing over into [a new] …". Now: "departure from [divine] …". Reason: Jacobi's glossary and Pischel § 142.
- Modified: `namokkara-and-namotthunam-kalpa-sutra-woh`. Was: island; makers of Jinas; numerals [1]–[9]. Now: lamp; "those who make [others] conquer"; (1)–(9). Reason: Jacobi's glossary.
- Modified: `jina-kalpa-sutra-woh`. *jāvaya* changed as above.
- Modified: `kula-gotta-family-and-gotra-kalpa-sutra-woh`. Was: "pure caste, lineage and descent". Now: "pure birth, family and lineage". Reason: the commentary's jāti/kula gloss.
- Rationale-only changes, with no wohChoice change: `fourteen-great-dreams` (commentary rule quoted), `vimana-celestial-palace` (Jacobi glossary; nothing moves in 0–30), `deva-devi-and-celestial-ranks` (figures in 14; lens neutrality), `kappa-heaven` (three senses of kappa), `harinegamesi-harinaigamesin` (commentary etymology), `poggala-and-transformation-body` (the commentary's daṇḍa and gem views), `anjali-salutation-formula` (Jacobi's vatta = vyāpta alternative).
- Ratified unchanged (11): `romanization-name-and-rendering-convention`, `sakka-sakra`, `titthayara-tirthankara`, `arahanta-arhat-bhagavanta`, `samana-bhagavam-mahavira-epithet`, `osappini-ussappini-and-era-names`, `measures-sagaropama-kodakodi-yojana`, `devanuppiya-beloved-of-the-gods`, `salaka-purisa-classes`, `knowledge-and-cognition-terms`, `mahana-khattiya-and-the-two-kundaggamas`.

---

## Notes for the Reviewer

- **Jacobi's "S."** is the commentary he quotes throughout his notes. His note 1 names the *Saṃdehaviṣauṣadhi*, and the commentary prose refers to it as "the commentary quoted by Jacobi".
- **Secondary-literature points stated from general scholarship, not checked against a PD source this pass.** The commentary states each of these with a hedge ("generally", "later"):
  - the Kharatara/Tapā dispute over counting the transfer as a kalyāṇaka (KALPA-1:1)
  - the ten "wonders" (*accheraya*) of the present half-cycle (KALPA-1:19)
  - the Marīci origin of the low-gotra karma (KALPA-1:19)
  - the Mathurā *Bhagavā Nemeso* relief (KALPA-1:28)
  - the Balarāma correction to Jacobi's "embryo of Kṛṣṇa" (KALPA-1:28)

  Verify or trim them.
- **Jacobi's later emendation.** In SBE 22 (219 n. 3) Jacobi asks for *asaṃbhaṃtāe* to be added after *avilaṃbiyāe* in sūtra 5. It is not in the 1879 text and is not translated (noted in KALPA-1:5).
- **Reading aids.** The scratchpad build scripts (`kalpa-build/`) no longer reflect the files and must not be re-run over them. The Editor's scripts are in `library-round/scripts-ed-kalpa/`, and the pre-edit copies of the three files are kept there.
