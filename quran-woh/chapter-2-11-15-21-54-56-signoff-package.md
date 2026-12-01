# Qur'an selection (quran-woh) 2.0.0 — sign-off package

**Status:** `stable` 2.0.0 in all six chapter files. Signed off by zarazinsfuss on 2026-12-01 ("Sign off, all as recommended").
**Scope:** 70 ayahs. Q 2:30–39 (Adam, the angels, Iblīs), 11:25–49 (Noah and the flood), 15:26–44 (the human made from clay, Iblīs's refusal), and the three passages the Raëlian canon quotes: 21:1–5, 54:1 and 56:15–24.
**Why 2.0.0:** the 1.0.0 book (2026-06) claimed early manuscripts as its copy text, but its Arabic was a modern received text, with two errors. Under the founder's oldest-witness rule (2026-12-01), the copy text was re-established from the manuscripts themselves. The 1.0.0 chapters are kept in `translation.revisions[0]` of chapters 21, 54 and 56.

## Copy text

- **Witnesses:** the project's own diplomatic transcription of the oldest reachable manuscript of each ayah, read from the page images (via Corpus Coranicum):
  - BnF Arabe 328(c): 21:1–5 and 11:25–49. Tübingen Ma VI 165 is the firmly dated co-witness for 21:1–5; the choice is recorded in `source-ar-21.json`.
  - BnF Arabe 328(a), the Codex Parisino-petropolitanus: 15:26–44.
  - Berlin Wetzstein II 1913: 2:31–39, 54:1 and 56:15–24.
  - Topkapı Emanet 13: the part of 2:30 that the Wetzstein leaf lacks, as a labelled fill.
- **How it was read:**
  - Two blind readers worked independently, one in reverse order.
  - 54 of 71 entries agreed letter for letter after folding encoding conventions.
  - A referee settled the 15 disagreements on the images, and the editor confirmed 15:28.
  - At review, 11:48 was settled as ڡل.
  - Three points remain uncertain: ⟦…⟧ at 2:31, 11:31 and 15:44.
- **Reading layer:** the vocalised Ḥafṣ text of the 1924 Cairo print (al-Maṭbaʿa al-Amīriyya, 1342 AH; public-domain scan on Wikimedia Commons), keyed by hand. Tanzil served only as a keying aid; 6 pause signs differ from it, and 21:4 was corrected to the print's قَـٰلَ.
- **Reference translation:** Pickthall 1930 (US public domain since 2026), used from the OCR of a 1930 London printing.

## Results

| | |
|---|---|
| Ayahs | 70 (2: 10, 11: 25, 15: 19, 21: 5, 54: 1, 56: 10) |
| Editorial questions | 47 raised, 47 resolved |
| Reviewer, ayahs | 63 approve / 6 revise / 1 flag (all applied; flag ruled) |
| Reviewer, glossary | 33 approve / 5 revise / 1 flag (all applied) |
| Overlay glossary | 2.0.0: 3 retired (old witnesses and layers), 26 added (25 direct, 1 inferred) |
| Central glossary | 6.1.0: appliesTo extensions only; canon sentences of four older entries corrected to the ETTMTTP text |
| Lens leakage in lines | 0 |

## Rulings (2026-12-01)
- **21:1** "Their reckoning".
- **21:4** "in the heaven and the earth".
- **56:19** "nor do they lose their senses" (Ḥafṣ *yunzifūna*).
- **11:48** keeps the received "It was said". The witness's ڡل, this scribe's spelling of *qāla*, is in the rasm and the note.
- **2:30** "a successor" (*khalīfa*, inferred). The note gives al-Ṭabarī's three early readings: succeeding the jinn, generations succeeding one another, and deputy.
- **The 2:30 fill** is labelled in the data and the note, not in the English line.
- **The canon is now described as its text says:**
  - ETTMTTP 2:106–109 quotes 21:1–5 in a speech attributed to Yahweh;
  - 3:232 uses 54:1 as a sign of the present age;
  - 3:238–239 quotes 56:15–23 of life on the planet of the Eternals.
- **Errors corrected from 1.0.0:**
  - two misquotations of Pickthall (56:15, 56:17);
  - an unverifiable list of scholars at 54:1;
  - the Miḥna date;
  - a parallel wrongly credited to al-Ṭabarī.

## Open checks
1. The Yaʿqūb readings at 11:46 and 15:41 are unverified.
2. The BnF 328(c) date depends on its identification with Mingana 1572a. If that fails, Ma VI 165 replaces it as copy text for 21:1–5.
3. Uncertain readings at 2:31, 11:31 and 15:44: re-read at higher resolution when available. Colour images of 328(c) fols. 74v and 75v are not yet located; the film images were used.
4. Sanaa palimpsest lower text for Q 56, Marcel 9 and BL Or. 2165 images.
5. Transliteration style differs between the 2/11/15 and 21/54/56 notes (sh/dh vs š/ḏ).

## Files
`source-ar-{2,11,15,21,54,56}.json`, `chapter-*.json` (with `reviewerReport` and `humanRuling`), `_translation-glossary.json` (2.0.0), `chapter-2-11-15-21-54-56-editor-report.md`, and `work/` (the readings, diff, reading layer and folio map).
