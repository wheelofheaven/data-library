# Thánh Ngôn Hiệp Tuyển, Quyển Nhứt — sign-off package (1.1.0)

**Status:** `stable`, signed off by the founder 2026-11-29 ("all as recommended").
**Text:** *Thánh Ngôn Hiệp Tuyển*, Volume One: 10 dated séance messages (Christmas 1925 to 24 April 1926), 111 verses.
**Copy text:** the 1928 Tây Ninh print (Imprimerie Tam-Thanh, Saigon; BnF 8-INDOCH-808, Gallica). The daotam.info e-text (later edition) is a secondary witness.
**Version:** 1.1.0 (from 1.1.0-rc1; 1.0.0-rc1 of 2026-07-03 kept in `translation.revisions[0]`). **Glossary:** overlay 3.0.0 (15 entries: 4 `direct`, 11 `inferred`, 0 speculative).

## Summary
| Metric | Value |
|---|---|
| Verses | 111 / 111; `text` identical to `source-vi-1.json` |
| Reviewer (1.1.0-rc1) | 28 approve / 4 revise / 2 flag on 34 changed verses, plus 20 sampled approvals |
| Revise items applied | 4 / 4 chapter, 3 / 3 glossary |
| Notes | 72 verses with `notes.official` |
| Lens leakage | 0 |

## Applied at sign-off
- **v56** English keeps the printed dotted line ("… is worshiped......"), as at v27; note added.
- **v71** note lemma spelled *Thích-Ca-Mâu-Ni*.
- **v95** note: lower-case *thầy* is still the Master (compositor's inconsistency), contrasted with v25.
- **v111** note and collation crux (h): the print *supports* the reading (tightly set line, comma may be dropped); it does not *resolve* it.
- **v69** print *Kiêm* kept ("And I am also called Cao Đài"); *Kim* of later editions recorded with the founder ruling.
- **v34** *Giáo-Thập* kept; the note records both alternatives (*giáo-tập* 教習 "instructor"; *Hứa* as a surname). The addressee is still unidentified.
- **v98** Weituo stays in the note only; the helmet and armour (v90) and the vajra-pestle (v92) are added as context.
- **v25 / v60 / v79** as printed (no change).
- **v55** stale "flagged for confirmation" wording replaced (Amnesty ratified 2026-07-03).
- **Cross-book (§A.7):** literal Đài glosses ("Palace of the Nine Tiers", "Palace of Union with Heaven", "Palace of the Eight Trigrams") in the v83 note and in the sacerdotal-hierarchy entry. New entry `nhon-sanh-people-humankind-tnht-woh`: one context-sensitive rendering shared with Pháp Chánh Truyền ("the people" in constitutional contexts). TNHT's two uses (v48 "humankind", v82 "living beings") are not constitutional, so the English is unchanged.
- Glossary: sacerdotal-hierarchy entry updated for v111 and v98 *Vi-Hộ-Pháp [the Dharma-Protector]*; Thầy-voice entry records the print's capitals and the v25 / v95 exceptions. Overlay 2.0.0 → 3.0.0 (major: Đài glosses changed).

## Open checks carried forward (not blockers)
- A second read of the print directly on Gallica (the collation was made from the CDEB reproduction of the page images).
- The v34 addressee (Giáo-Thập / Hứa) needs a historical source.
- v82 "living beings" could be harmonised to "humankind" at a later revision; no ruling requires it.
- Catalog `versionSource` still names the daotam.info e-text; the coordinator should update it.

## Files
- `chapter-1.json`: stable 1.1.0, `humanRuling`, revisions history kept.
- `_translation-glossary.json`: overlay 3.0.0 with changelog.
- `_meta.json`: updated 2026-11-29, description names the 1928 print.
- `chapter-1-revision-2026-11-report.md`, `chapter-1-editor-report.md`: unchanged.
