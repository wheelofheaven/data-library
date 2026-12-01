# Chapter 1 Editor Report

**Book:** Śatapatha Brāhmaṇa: Manu and the Flood, WoH Translation (SBFL-WOH)
**Chapter:** 1, ŚB 1.8.1.1–11 (SBFL-WOH-1:1–11, eleven kaṇḍikās)
**Source:** A. Weber (ed.), *The Çatapatha-Brâhmaṇa in the Mâdhyandina-Çâkhâ* (Berlin/London 1855), pp. 75–76, the editio princeps, read twice blind from two scans and refereed on the images (2026-12-01)
**Reference translation:** J. Eggeling, *The Satapatha-Brahmana* I (SBE 12, 1882), pp. 216–219, read from the archive.org OCR
**Editor pass:** 2026-12-01 (claude-opus-5-5)
**Status at end of pass:** `editor-review`, version `1.0.0-draft` → `1.0.0-rc1`. New overlay `_translation-glossary.json` `1.0.0`. Central glossary `6.1.0` → `6.2.0` (one addition).

---

## Summary

This is the program's first Vedic prose text.
The Translator's draft followed Eggeling closely and flagged 33 editorial questions, each with options and a default.
The Editor checked every default against Eggeling's text and footnotes, the renderings Eggeling quotes from Weber (1850), Max Müller (1859) and Muir (OST I), the revised `printNotes`, and the referee rulings in `work/sb-referee.json`.

**Counts after the pass**

- Editorial questions: **33 of 33 resolved** into glossary entries. `editorial_questions[]` is cleared. One print question (Q28, k9 *yām amuyā*) is resolved for the line but stays an open check (below).
- Overlay: **23 entries**, all new: **18 `direct`, 4 `inferred`, 1 `speculative`**.
- Central: **1 entry added**, `manu-vedic-ancestor-first-sacrificer-flood-survivor-cross-corpus` (`direct`). `sa` added to `sourceLanguages`. No existing central entry modified.
- English edits: **4 units**, each governed by an overlay entry:
  - k7: "a pāka-sacrifice **[a domestic offering]**" (`pakayajna-domestic-offering`).
  - k9: "Whatever blessing you invoke **thereby**", for Eggeling's "through me" (`copy-text-and-print-readings`, printed *yām amuyā*).
  - k10, k11: "**progeny**" for Eggeling's "race" (`praja-prajati-prajakama`).
  - No `text` field changed (checked against the pre-edit copy).
- Notes: `notes.official` written for **all 11 kaṇḍikās**. The reader template renders `notes.official`. The legacy `commentary` field is left empty, as in agganna-sutta-woh and vendidad-woh.
- `glossaryRefs[]`: populated on all 11 units from the `appliesTo` lists (4–11 refs per unit).
- `_meta.json`: only the last sentence of the English description changed, from "Draft — not yet reviewed." to a release-candidate statement.

**Lens check.**
The line contains no Wheel of Heaven vocabulary.

- The fish is "a fish" and "a jhaṣa [a great fish]". It is never capitalised, named or identified.
- *Upa-ās* is "attend on me", not Max Müller's "worship me".
- *Nāvam upakalpya* is "make ready a ship", not "build".
- The mountain is "this northern mountain". The Himālaya appears only in the notes, attributed to the Mahābhārata and to the Atharvaveda passage Weber cited.
- The flood is "a flood", lowercase.

The one Wheel of Heaven reading is a labelled paragraph in the note on k5, governed by the speculative entry below.

---

## Speculative entries requiring sign-off

### `sb-flood-as-witness-to-the-forewarned-survival-woh-reading-shatapatha-flood-woh`

**Source:** ŚB 1.8.1.2–6 (*augha imāḥ sarvāḥ prajā nirvoḍhā*; *nāvam upakalpyopāsāsai*; *tasya śṛṅge nāvaḥ pāśaṃ pratimumoca*; *apīparaṃ vai tvā*).

**WoH choice:** no change to any line. The entry records, as an apparatus-only reading, that the project reads §§2–6 as an Indian witness to the Flood the canon narrates. One man is forewarned of a flood, told when it will come and told to make ready a vessel. The being that warned him brings him through to a mountain. The speaking fish is read as the narrative's figure for the forewarning agency.

**Canon anchors quoted:**

- TBWTT-2:58–62. The Flood was engineered. The exiled creators, forewarned, had Noah build a vessel in which life was kept safe while the continent was submerged. This is stated directly, not hedged.
- TBWTT-5:54. "almost all the religious books allude to us … especially in the countries where the creators had bases", with the Himalayas named among them.

**Why speculative:** The structural parallel with the Mesopotamian and Hebrew flood stories is an observation in print since Weber (1850). Reading the Indian account as testimony to the same engineered event, and the fish as a figure for the forewarners, is a synthesis that no single source states and that mainstream scholarship does not hold.

**What the note keeps apart:** The Brāhmaṇa never calls the fish anything but a fish. The Mahābhārata identifies it with Prajāpati-Brahmā and the Purāṇas with Viṣṇu. The text also says nothing of the following:

- a cause, decree or punishment for the flood;
- any cargo in the ship besides Manu (no seed, no animals);
- the name of the mountain.

For the same reason, the central speculative entry `vara-as-designed-preservation-habitat-woh-reading` was **not** extended to this text.
The Himālaya link to TBWTT-5:54 passes through later tradition, and the note says so rather than using it as evidence.

**Recommendation:** ship as written, apparatus-only. This is the same pattern as the Vendidad entry ratified on 2026-10-31.

**Alternatives:**

- (a) Downgrade to an Agganna-style note: state the structural parallel as `inferred`, then name the identification of the fish and decline it. To do this, delete the entry and rewrite the last paragraph of the k5 note.
- (b) Drop the paragraph under the Oomoto ruling of 2026-07-03. Nothing else in the notes depends on it.

---

## Unresolved editorial questions

None of these blocks `editor-review`. Each should be done or waived before the status passes `reviewed`.

### `SBFL-WOH-1:9` (Q28): printed या॒ममु॒या

**Issue:** Weber prints *yām amuyā*, and both readers agree. Eggeling's "through me" presupposes a first-person pronoun, perhaps *yām u mayā*, which matches *yām v enayā* in k10–11. The printed letters (या-म-मु-या against या-मु-म-या) could be a transposition.

**Options considered:**

- A. Translate the print: *amuyā* used adverbially, "thereby". **Adopted under the copy-text rule.**
- B. Keep Eggeling's "through me" as a silent emendation.
- C. Emend the `text`.

**Why escalating:** The point can only be settled against the manuscripts, Weber's own *variae lectiones* (if the 1855 volume has them), or a later edition (Kāṇva recension, Caland, Sāyaṇa's gloss). None was opened in this pass. If the check shows *yām u mayā*, the line goes back to "through me", and the copy-text entry and the k9 note change with it.

### English changes for the founder's attention (resolved, flagged)

- **"progeny" for "race" (k10, k11).** This departs from the reference translation for a reason of English, not of Sanskrit. "Race" would also invite a misreading against the canon's "each human race" (TBWTT-2:62, 2:68). Marked `inferred`.
- **"thereby" (k9).** See above.
- **"[a domestic offering]" (k7).** A gloss only. Eggeling himself calls the iḍā "the domestic offering" at 1.8.1.16.

### Translator–printNote disagreements, now settled

Q10 *bhṛtvā* and Q11 *taṃ* are correct as printed (the printNotes were revised 2026-12-01) and are translated as printed. The referee crops in `work/sb-referee.json` (ids 6, 7) still say "misprint". Bring their wording into line with the revised printNotes when the work folder is next touched.

### Low-priority image rechecks

- k8 जज्ञाव॒ति (one *i*): both readers transcribed it so. Reader A asked for verification at higher resolution. B confirms the word division.
- k7 जुहवां (referee, medium confidence): the meaning is unaffected.

### Secondary literature stated from general knowledge (verify or trim)

The following were **not** checked against a page image in this pass. Each is worded as an attribution.

- ŚB 13.4.3.3 for "Manu Vaivasvata" (central Manu entry).
- Lincoln, "The Indo-European Myth of Creation", *History of Religions* 15 (1975), for the *Manu-/*Yemo- reconstruction (central Manu entry).
- RV 10.95.18, where Purūravas is called *Aiḷa* (k10 note). The later Ilā/Purūravas genealogy is stated as later tradition.
- The Mahābhārata identification of the fish with Prajāpati-Brahmā and the Purāṇic identification with Viṣṇu (k5 note, `matsya-jhasa-fish`, speculative entry, central Manu entry).
- *Matsyanyāya*, "the law of the fishes", as a later political term (k3 note).
- The formula *arcan śrāmyan carati* used of Prajāpati desiring offspring (`arcan-chramyan-worship-austerity`).

The renderings of Weber 1850, Max Müller 1859 and Muir are cited **as Eggeling quotes them**. Their volumes were not opened. Eggeling's own statements (the Kāṇva *abhi-dudrāva*, the Mahābhārata *naubandhana*, AV 19.39.8, ŚB 14.9.4.27 *maitrāvaruṇī*, the Taittirīya cow-version, the commentator's readings) were checked against the OCR in `work/eggeling-sb1.8.1-ocr.txt`.

The brief named Lincoln/Doniger and Witzel on flood myths.
Only Lincoln is cited, for a point stated as his position.
Nothing is attributed to Doniger or Witzel, because the Editor could not confirm a specific statement of theirs on ŚB 1.8.1 from a source available in this pass.

---

## Question-to-entry map

| Q | refId | Resolved in |
|---|---|---|
| 1 | 1:2 | `paraya-causative-of-pr-save` (kept "save") |
| 2 | 1:2 | `augha-flood` |
| 3 | 1:2 | `praja-prajati-prajakama` (kept "creatures"; these/those kept) |
| 4 | 1:3 | `nastra-destruction` |
| 5, 6 | 1:4 | `matsya-jhasa-fish` |
| 7 | 1:4 | `rendering-conventions` ([it said]); `augha-flood` (tad = "that") |
| 8 | 1:4 | `upa-as-attend-on-me` (inferred; kept "attend on me") |
| 9 | 1:4 | `nav-upakalpya-ship` |
| 10, 11 | 1:5 | `copy-text-and-print-readings` (as printed) |
| 12, 13 | 1:5 | `ati-dudrava-uttara-giri-northern-mountain` (inferred) |
| 14 | 1:6 | `antas-chid-cut-off` |
| 15 | 1:6 | `manor-avasarpana-manus-descent`; `copy-text-and-print-readings` (tad apy etad) |
| 16 | 1:7 | `arcan-chramyan-worship-austerity` |
| 17 | 1:7 | `pakayajna-domestic-offering` (gloss added) |
| 18 | 1:7 | `four-dairy-offerings` |
| 19 | 1:7 | `copy-text-and-print-readings` (juhavāṃ) |
| 20, 21 | 1:7 | `yosit-sambabhuva-pibdamana` |
| 22, 24, 25 | 1:7–8 | `mitra-varuna-claim-on-ida`; print of Q25 in `copy-text-and-print-readings` |
| 23 | 1:8 | `ida-woman-and-offering` (inferred); central `manu-…` |
| 26 | 1:9 | `bhagavati-illustrious-one` |
| 27 | 1:9 | `asis-blessing` (lowercase) |
| 28 | 1:9 | `copy-text-and-print-readings` ("thereby"; open check); `asis-blessing` |
| 29 | 1:9 | `avakalpaya-make-use-of` |
| 30 | 1:9 | `prayaja-anuyaja-fore-and-after-offerings` |
| 31 | 1:10 | `praja-prajati-prajakama` ("progeny") |
| 32, 33 | 1:11 | `ida-woman-and-offering` |

All overlay ids carry the suffix `-shatapatha-flood-woh`.

---

## Glossary changes for review

### Central glossary (6.1.0 → 6.2.0)

- Added: `manu-vedic-ancestor-first-sacrificer-flood-survivor-cross-corpus` (claim_type: `direct`). Reason for central placement: the name recurs in the Rigveda (RV10 library: 10.53.6, 10.62, 10.63.7, 10.69.3, 10.100.5) and in the planned epic, Purāṇic and dharmaśāstra texts. It cross-references the `ziusudra-…-name-cluster` and `yima-yama-…` entries. Neither of those was modified.
- `sourceLanguages`: `sa` appended.
- `scopeNote`: a v6.2.0 paragraph prepended.
- Coordination: the file was re-read immediately before the write, checked for byte-identical round-trip, and checked again for changes between read and write. Only the version, `sourceLanguages`, `scopeNote` and the new entry changed. The diff is 25 insertions and 3 deletions.

### Per-translation overlay (new, 1.0.0)

- Added (`direct`): `copy-text-and-print-readings`, `rendering-conventions`, `paraya-causative-of-pr-save`, `augha-flood`, `nastra-destruction`, `matsya-jhasa-fish`, `nav-upakalpya-ship`, `manor-avasarpana-manus-descent`, `antas-chid-cut-off`, `arcan-chramyan-worship-austerity`, `pakayajna-domestic-offering`, `four-dairy-offerings`, `yosit-sambabhuva-pibdamana`, `mitra-varuna-claim-on-ida`, `bhagavati-illustrious-one`, `asis-blessing`, `avakalpaya-make-use-of`, `prayaja-anuyaja-fore-and-after-offerings`.
- Added (`inferred`): `praja-prajati-prajakama`, `upa-as-attend-on-me`, `ati-dudrava-uttara-giri-northern-mountain`, `ida-woman-and-offering`.
- Added (`speculative`): `sb-flood-as-witness-to-the-forewarned-survival-woh-reading`.

Iḍā stays in the overlay for now. Promote it to central if the Rigveda selections add an āprī hymn, where Iḷā is invoked with Sarasvatī and Bhāratī.
