# Tablet of the Universe (Lawḥ-i-Aflákiyyih), chapter 1 — sign-off package

**Status:** `stable` 1.0.0. Signed off by zarazinsfuss on 2026-11-29 ("all as recommended").
**Text:** the cosmology section of ʿAbdu'l-Bahá's Lawḥ-i-Aflákiyyih, from the Cairo 1910 *Makátíb* vol. 1, pp. 23–31, collated with the 1908 Tehran lithograph. 49 verses in 7 sections.
**Glossary:** per-book overlay v1.1.0, 24 entries (19 direct, 5 inferred, 0 speculative). The central glossary is untouched.

## Summary

| Metric | Value |
|---|---|
| Verses | 49; `text` byte-identical to `source-ar-1.json` |
| Reviewer verdicts | 45 approve / 3 revise / 1 flag (v33, ruled) |
| Glossary review | 20 approve / 4 revise (all applied) |
| Notes (`notes.official`) | 43 paragraphs |
| Lens leakage in lines | 0 |
| Wheel of Heaven comparison notes | 1 (v16, inferred, kept as corrected) |

## Rulings applied (2026-11-29)
- **v24 note:** now reports the printed *al-taḫallul* ("coming to have gaps"), rendered "rarefaction" as the nearest term of physics.
- **v46:** muṭābiqa is now rendered "match". `tatbiq-matching` is extended to muṭābiqa, and LAWH-1:46 is added to its `appliesTo` and to the verse's `glossaryRefs`.
- **v16 note:**
  - TBWTT-5:59 is quoted exactly, with the comma restored.
  - *Gleanings* LXXXII is cited.
  - Lane (Book I p. 876, art. d-r-h) is cited for darahraha.
  - The inferred Wheel of Heaven note stays.
- **v15 note:** now cites the term *muḥaddid al-jihāt* to Ibn Sīnā's *Ishārāt* (namaṭ 2). The unconfirmed stock phrase is no longer quoted. This keeps the note consistent with the glossary fix.
- **Glossary:**
  - `muhaddid-al-jihat`: cites the *Ishārāt*; the footnote-vocalisation sentence is replaced.
  - `darahraha`: Lane citation added.
  - `rendering-conventions`: new clause (8) covers the v30 misprint (زمار → ḏimār).
  - `qadr`: cited to al-Ṣūfī.
  - `astronomer-names`: gives the full name al-Ḥajjāj ibn Yūsuf ibn Maṭar.
- **Housekeeping:** the stale "Translator proposal, pending Editor ruling" sentence is removed from all 17 entries, and the darari pointer to `editorial_questions` is fixed.
- **Optional suggestions applied:**
  - v33: adds the grammar argument (ثمانية سنة is irregular) and softens the reference-works claim.
  - v44: Ibn Masʿūd with Ibn ʿAbbās (Ibn Kaṯīr, al-Qurṭubī). The unverified al-Ṭabarī/al-Zamaḫšarī loci are dropped.
  - v40: full name of al-Ḥajjāj.
- **v33 keeps "two hundred and eight"** (the 1910 print). The note gives 280 as the probable original.
- `commentary` was moved to `notes.official`. `editorial_questions` is empty.

## Open checks carried forward
1. The **INBA 55** third witness, which may settle the v33 date.
2. Dozy's *Supplément* for darahraha.
3. The central-glossary `appliesTo` extensions for the divine-name entries and the hidden-words *malakūt* entry are still only proposed (see `chapter-1-editor-report.md`). They were not applied here.

## Files
- `chapter-1.json`: stable 1.0.0, with `humanRuling` added.
- `_translation-glossary.json`: v1.1.0, status signed-off.
- `_meta.json`: `updated` set to 2026-11-29.
