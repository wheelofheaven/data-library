# Aggañña Sutta, chapter 1 — sign-off package

**Status:** `stable` 1.0.1 (1.0.0 signed off; 1.0.1 = notes erratum, see `translation.revisions`). Signed off by zarazinsfuss on 2026-12-01 ("sign-off ok", confirmed "yes": all as recommended, given in advance of the review on the condition that anything needing a human ruling comes back; nothing did).
**Text:** the whole Aggañña Sutta (Dīgha Nikāya 27): the opening formula, §§1–32 and the closing formula with the colophon, 34 units, from the Pali Text Society edition (Carpenter 1911, pp. 80–98; PD).
**Source:** two blind transcriptions from the page images (reader A front to back, reader B back to front), diffed word by word; 15 disagreements in about 3,500 words, each settled against the image. The SuttaCentral Mahāsaṅgīti text is a collation witness only (its licence is unconfirmed).
**Glossary:** per-book overlay v1.0.2 (1.0.2: the bandhu entry's commentary attribution corrected), 25 entries (6 direct, 19 inferred, 0 speculative). The central glossary (6.0.0) is untouched.

## Summary

| Metric | Value |
|---|---|
| Units | 34; `text` byte-identical to `source-pli-1.json` |
| Editorial questions | 42 raised by the Translator, 42 resolved by the Editor |
| Reviewer verdicts | 31 approve / 3 revise / 0 flag (all 3 applied) |
| Glossary review | 23 approve / 2 revise (both applied) |
| Notes (`notes.official`) | 31 paragraphs |
| Lens leakage in lines | 0 (Ābhassara, deva and the five epithets as in the reference translations) |
| Wheel of Heaven comparison notes | 3 (1:10, 1:11, 1:21), all inferred, identification declined |

## Rulings applied (2026-12-01)
- **dhamma** stays untranslated in its normative sense (replacing Rhys Davids' "the Norm"): the word is what the brahmins and the Buddha contest.
- **Copy-text policy:** PTS binds. Rhys Davids is the default only where the printed Pāli allows more than one reading; where his English follows another recension, the line keeps PTS and the note names his reading (§§8, 10, 12, 15, 16, 17, 24).
- **1:4 note:** *brahmānaṃ* is the accusative singular of *brahmā* in both editions; "the brahmins" would need *brāhmaṇe*.
- **1:20:** the line follows PTS *Ehi kho satta*: "Come, being", without the "good" that renders the Mahāsaṅgīti *bho*.
- **1:24 note:** p. 95 prints *vissuta-kammante*; Carpenter's apparatus gives the Burmese readings *visu*/*vissu*/*visuṃ*. *vissuta* is "well-known".
- **Recension absences translated as absent, with notes:** §16 *suddho*, §25 *khuddâcārā*, §29 *diṭṭhi-*, §31 *vusitavā* (each recorded in Carpenter's apparatus).
- **Printed variants read for sense, with notes:** §20 *khīyi … garahi* as imperatives; §22 *paṇṇa-musalā* as *panna-musalā*, "with pestles laid down".
- **Wheel of Heaven notes kept** at 1:10 (the Ābhassara beings), 1:11 (the water-world, image only) and 1:21 (the first king: compared with geniocracy and explicitly not a precedent for it). Each says the canon does not discuss this sutta.
- **Glossary:** `brahmin-claim-orasa-and-brahma-compounds` and `four-classes-names-and-folk-etymologies` rationales revised (overlay 1.0.1).
- Chapter title aligned with `_meta.json`: "What is primary".

## Checks done after the review
- PED *Chādeti* 2, "to seem good, to please" (the reading of §12 *acchādesi*): verified, PED p. 276 (DSAL).

## Open checks carried forward
1. Gombrich 1992 (*IIJ* 35), on the refrain answering *BĀU* 1.4.14: cited as an attribution, article not opened.
2. ~~The Pāli commentary glosses~~ — checked at source 2026-12-01 (Chaṭṭha Saṅgāyana text): *acchādesi* and *seṭṭhi* = ash confirmed; *bandhu* was misattributed (the commentary reads Māra's kinsmen) and is corrected in version 1.0.1 (notes only); *liṅga* incl. beard stays attributed to the Vinaya commentary via Sujato.
3. ~~Tradition icon~~ — done at publish (`faith-dharma-wheel`).

## Files
- `source-pli-1.json` (copy text, print notes, page map, witnesses)
- `collation-ms-1.txt` (PTS vs Mahāsaṅgīti, section by section)
- `chapter-1.json` (translation, notes, reviewer report, human ruling)
- `_translation-glossary.json` (overlay 1.0.2)
- `chapter-1-editor-report.md`
