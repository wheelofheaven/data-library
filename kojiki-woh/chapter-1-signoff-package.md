# Kojiki, Book I, sections I–II (chapters 1–2): sign-off package

**Status:** `stable`, version 1.0.0 (both chapters). Signed off by the founder (zarazinsfuss) on 2026-11-29, "all as recommended".
**Text:** 古事記 上卷, Chamberlain sections I–II: KOJ-1:1–8 (the beginning of heaven and earth) and KOJ-2:1–9 (the seven generations of the age of the kami). Source: 國史大系 vol. 7 (1898), NDL pid 991097, pp. 9–10.
**Glossary:** per-book overlay v1.1.0, 34 entries (8 direct, 25 inferred, 1 speculative). The central glossary is untouched.

| Metric | Value |
|---|---|
| Clauses | 17 (8 + 9); `text` identical to the source files |
| Reviewer verdicts | 14 approve / 3 revise / 0 flag |
| Glossary review | 5 revise, the rest approved |
| Lens leakage in translated lines | 0 |
| Notes (`notes.official`) | 15 paragraphs |

## Rulings applied
- KOJ-1:2: the musubi/musuhi commentary replaced with the reviewer's text. The Kokushi taikei kana print ムスヒ on purpose, and the Nihon shoki 一書 spelling 毗 does not settle the question. "Takamimusubi" / "Kamimusubi" are kept and recorded as an explicit exception in `hepburn-romanization-convention-kojiki-woh`.
- KOJ-1:5: the four fixes to the speculative paragraph ("kami are already present"; matter "removed from the sea floor and gathered in one place, forming a single continent"; the sentence on how the pictures differ; TBWTT 2:7, 2:12, 2:14 cited in both places). The Variant paragraph now reads "judges that reading probably wrong (恐非)". The `ukiabura` entry was aligned with it.
- KOJ-2:9: the head-note sentence as proposed (伊本; 延本, probably Watarai Nobuyoshi's edition, reported by Motoori, who rejects it). `kamiyo-nanayo` was aligned with it.
- Glossary revisions (5): the hepburn convention, takamimusubi, kamimusubi, kamiyo-nanayo, and woh-reading-drifting-land-and-high-heaven. The last is stamped `signedOffBy: zarazinsfuss`, `signedOffAt: 2026-11-29`.
- The seven reclassified name glosses stay inferred.
- Kuni-no-Tokotachi is the Library headword. oomoto-shinyu-woh keeps "Kunitokotachi-no-Mikoto". The cross-reference is recorded only in this book (entry notes, `crossReferences`, KOJ-2:1 note); oomoto-shinyu-woh was not edited.
- Conformance: `commentary` was moved to `notes.official`, `editorial_questions` is `[]`, and `_meta.json` now lists both chapters (17 clauses), with the "planned" status removed.

## Open checks carried forward
- Motoori's own reading of 產巢日 in 古事記傳 / 訂正古訓古事記 (seen only through the Kokushi taikei kana).
- The identification of the sigla 伊本 / 延本.
- Sections III–VI remain planned.
