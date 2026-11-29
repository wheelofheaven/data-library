# Samguk yusa, Records of Marvels preface and Old Joseon (chapter 1): sign-off package

**Status:** `stable`, version 1.0.0. Signed off by the founder (zarazinsfuss) on 2026-11-29, "all as recommended".
**Text:** 三國遺事 紀異 敍曰 + 古朝鮮, 27 verses (SGYS-1:1–27), 1512 Gyeongju woodblock, Kyujanggak copy.
**Glossary:** per-book overlay v1.1.0, 32 entries (24 direct, 8 inferred, 0 speculative). The central glossary is untouched.

| Metric | Value |
|---|---|
| Verses | 27; `text` identical to `source-lzh-1.json` |
| Reviewer verdicts | 24 approve / 3 revise / 0 flag |
| Glossary review | 1 revise (hwanung), 1 flag-for-human (hwanguk glyph, now ruled) |
| Lens leakage in translated lines | 0 |
| Notes | 23 paragraphs |

## Rulings applied
- **Glyph (founder ruling):** v. 14 is encoded exactly as printed, 桓囯 (U+56EF; the enclosure holds a plain 王 with no dot), still "Hwanguk". This was applied to `source-lzh-1.json` verses[] SGYS-1:14, the chapter `text`, the English line, the hwanguk entry, `_meta.json`, the orthographyNote, the variant record and the verse note. A new `source.proofreads` record documents the change; the earlier proofread record is left as written.
- v. 14 crux note: 開國 on the same half-leaf (v. 13) and 御國 on the next page (v. 24). The NLK copy "appears to have been filled in by hand". The Sejong sillok jiriji 上帝桓因 / 三聖祠 (檀因, 檀雄, 檀君) evidence was added. The Imanishi sentence was kept: the 1921 Kyoto facsimile's own preface (Naitō Torajirō, March 1921; Commons CNTS-00129679590, PDF pp. 3–5) states that it reproduces 今西本, the copy of Imanishi Ryū, then assistant professor at Kyoto, which carries collation notes by An Jeong-bok (順菴). The date is 1921.
- v. 16: Jewang ungi "and calls him 檀雄天王" and the "fit is partial" sentence were added to the inferred Wheel of Heaven note.
- v. 22: the granddaughter wording (孫女, most naturally Danung's).
- The hwanung entry rationale now points to the v. 16 note.
- Conformance: `commentary` was moved to `notes.official` and `editorial_questions` is `[]`.

## Open checks carried forward
- The Pareun copy and other untouched 1512 impressions for the 桓囯 / 桓因 crux are not inspected.
- The Jewang ungi and Sejong sillok jiriji were read in zh.wikisource transcription only.
