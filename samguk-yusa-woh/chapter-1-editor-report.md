# Chapter 1 Editor Report

**Book:** Samguk yusa (三國遺事), WoH Translation (SGYS-WOH). First text of the `korean` tradition (founder-approved 2026-11-29).
**Chapter:** 1. 紀異 preface (叙曰, SGYS-1:1–12) and the 古朝鮮 (王儉朝鮮) entry (SGYS-1:13–27). 1512 Gyeongju woodblock, Kyujanggak copy, Commons PDF pp. 31–34.
**Editor pass:** 2026-11-29 (claude-opus-5-5, acting as woh-editor)
**Status at end of pass:** `editor-review`, version `0.1.0` → `1.0.0-rc1`

---

## Summary

- **Proofread:** every English line was read against the Classical Chinese of the source file. Most of the draft was accurate and is kept (rule 8). **Six lines changed** (vv. 8, 14, 22, 23, 24, 25), each backed by an overlay entry. They are listed below.
- **Overlay** `_translation-glossary.json`: `0.1.0` → **`1.0.0`**. 32 entries: the 19 Translator entries are ratified, with rationales expanded to at least three sentences. `samwi-taebaek` is changed from direct to inferred, and `shen-god-divine` is corrected for 靈. 13 entries are new (7 inferred, 6 direct). **No speculative entry is committed.**
- **Editorial questions:** all 28 resolved; `editorial_questions[]` cleared. See the table below.
- **Commentary:** 23 of 27 verses (1–4, 8, 9, 11–27). Verses 5, 6, 7 and 10 are covered by the note at v. 4 or need none.
- **Founder ruling (v. 14):** the line keeps 桓国 as 'Hwanguk 桓国 [the realm of Hwan]'. The commentary sets out the 桓因 reading, Iryeon's 帝釋 gloss and the problem it creates with a realm, the retouched NLK impression and the 1921 Kyoto facsimile, and the reception (Hulbert's 'Whan-in'; the *Hwandan gogi*'s 'Hwanguk'). Each claim is labelled.
- **Lens:** no Wheel of Heaven wording in any line. There is one comparative note (v. 16), labelled *inferred, structural parallel only*. It quotes TBWTT-3:271 and TBWTT-2:55, both checked verbatim in `the-book-which-tells-the-truth/chapter-3.json` and `chapter-2.json`. It states that the canon says nothing about Korea. No framework claim is applied to Korea.
- **`_meta.json`:** chapterCount 1, paragraphCount 27, `chapterFiles` filled in. The description now states the pilot scope honestly and drops the 'Planned' marker, the unqualified 'son of Hwanin' and 'City of God'.

### What was checked, and what was not

**Checked in this pass (first-hand text):**
- Hulbert, *The History of Korea* vol. 1 (1905, PD), ch. 1, archive.org full text. Used for reception only: 'Whan-in, or Che-Sŏ', 'thrice seven days', 'Ki-ja', the Munhwa shrine to 'Whan-in, Whan-ung and Tan-gun'.
- *Jewang ungi* 帝王韻紀 (Yi Seung-hyu, 1287), zh.wikisource transcription (marked 25% quality; **not checked against a scan**). Gives 上帝桓因有庶子曰雄, 釋帝之孫名檀君, 下至三危太白, 率鬼三千, 神檀樹, 檀雄天王, 令孫女飮藥…與檀樹神婚, 竝與帝高興戊辰, 一名弓忽，又名三危, 享國一千二十八.
- zh.wikisource transcriptions of *Sui shu* ch. 67 (Pei Ju memorial: 高麗之地，本孤竹國也。周代以之封於箕子，漢世分為三郡), *Shiji* ch. 8 (Liu Bang's birth, 大澤之陂), *Shiyi ji* ch. 1 (Huang'e, 神童 稱為白帝之子, 生少昊), *Diwang shiji* fragments (女登; Huaxu and the footprint for Fuxi), and *Han shu* ch. 6 (以其地為樂浪、臨屯、玄菟、真番郡).
- TBWTT-2:55 and TBWTT-3:271, verbatim, in data-library.

**Not checked:**
- The woodblock images. The Editor relied on the second-read source file and its two collation witnesses.
- Any untouched second 1512 impression, and the Pareun copy.
- Ha Tae-hung & Mintz (1972) and other modern translations. They are copyrighted, were not available, and were **not consulted**. No wording comes from them.
- Kangxi, Giles, Morohashi, the Hanyu da cidian and the DDB. They are named in `lexiconRef` as the place to verify. They were not opened.

**Stated from general knowledge, for the Reviewer to verify:** the Education Act of 1949 and the Framework Act on Education (1997, art. 2) on *hongik ingan*; the Dangi era (1948–1961) and Gaecheonjeol; Daejonggyo (Na Cheol, 1909/1910); the *Dongguk tonggam* (1485) dating; the Samseongsa shrine on Mount Guwol; the regnal dates of Jeongjong and Hyejong; the Imanishi Ryū attribution of the retouching charge; Choe Nam-seon's *tengri* thesis; the Gongsun founding of Daifang (c. 204) and the 82 BCE abolition of Zhenfan and Lintun; the Yao 'fourteen months' tradition, whose source was not traced; and the rainbow version of Fuxi's birth, also untraced and labelled as such in the note.

---

## Speculative entries requiring sign-off

_None committed._ The overlay has 0 speculative entries.

### Proposed, NOT committed: Hwanung's descent and the Elohim

**Source:** 雄率徒三千降於太伯山頂…神壇樹下 (v. 16), 將風伯雨師雲師…凡主人間三百六十餘事在世理化 (v. 17), 雄乃假化而婚之孕生子 (v. 22).
**WoH choice under consideration:** to identify Hwanung and his 3,000 followers with the Elohim or one of their teams. This apparatus does **not** do so.
**What ships instead:** a comparative note at v. 16, labelled *inferred, structural parallel only*. It sets the narrative shape (a heavenly son and his retinue descend to a mountain, govern and teach, and father a founder on an earthly woman) beside TBWTT-3:271 ('the creators had bases on the high mountains') and TBWTT-2:55 ('the creators could mate with the daughters of the men they had created in their image and have exceptional children by them'). The note says plainly that these are framework claims about the Elohim in general and that the canon says nothing about Korea.
**Why the identification would be speculative:** no source makes it. The Korean text names a Buddhist-glossed heavenly father (帝釋), and the parallel is one of narrative pattern, which many descent myths share.
**Recommendation:** keep the comparative note as inferred. Do not commit an identification entry; route any fuller argument to a wiki entry or article (Ōmoto / Hidden Words / Hymnscroll precedent). If the founder prefers, the note can be deleted without affecting any other part of the chapter.

---

## Unresolved editorial questions

All 28 Translator questions are resolved in the apparatus. The items below are open for the founder or the Reviewer. They are verification tasks or matters of judgement, not unresolved readings.

### `SGYS-1:14` — 桓国 / 桓因 (founder-ruled)

**Issue:** the line follows the ruling. The commentary judges 因 the more probable original reading (from the gloss, the *Jewang ungi* and 國 in full in v. 24), labelled as an inference.
**Options considered:** (A) print, as ruled; (B) emend to Hwanin; (C) print with an in-line bracket naming 桓因.
**Why escalating:** only an untouched second 1512 impression (Korea University 晩松文庫 copy, or a high-resolution db.history.go.kr view) or the Pareun copy could move the question. If the Reviewer prefers, the *Jewang ungi* evidence can be checked against a scan of an early printed edition before `stable`. The Imanishi Ryū name in the note comes from general knowledge of the dispute and should be verified, or the name dropped, before sign-off.

### `SGYS-1:24` — Geummidal (line changed)

**Issue:** the Editor changed 'and is now also [called] Midal 旀達' to 'and also Geummidal 今旀達' (`geummidal`, inferred). The argument rests on the parallel 又…又… and on common Korean scholarly usage. The temporal reading remains possible.
**Why escalating:** this reverses a Translator default on a place name. If the Reviewer disagrees, the old wording can be restored by modifying the entry; the commentary already gives both readings.

### `SGYS-1:15` — 三危太伯

**Issue:** two names are kept (`samwi-taebaek`, now inferred). The common-noun reading 'the three high peaks' is given in commentary.
**Why escalating:** Korean scholarship is genuinely divided, and the choice is a matter of taste once both readings are on the page.

### Shared conventions with donggyeong-daejeon-woh (for the coordinator; that book was not edited)

1. **Hanja after romanized terms.** SGYS writes 'Hwanung 桓雄' with no brackets, because round brackets in SGYS are reserved for Iryeon's interlinear notes. DGDJ's draft writes 'Cheonju (天主)'. *Recommendation:* both books adopt the bracket-less form 'Romanization 漢字'. If DGDJ keeps parentheses, each overlay should state its own rule and say why.
2. **Sexagenary years.** SGYS: 'the gyeongin 庚寅 year' (lowercase RR, hanja every time). DGDJ: 'the gyeongsin year (庚申)'. *Recommendation:* lowercase RR plus hanja, in the same position, in both books.
3. **天下.** SGYS now renders 'all under heaven' (`cheonha-all-under-heaven-sgys-woh`), matching DGDJ's draft entry. Keep both aligned.
4. **呪.** SGYS 呪願 'prayed with incantations' and DGDJ 呪文 'incantation' agree; keep 呪 = incantation in both.
5. **Chinese names inside a Korean text.** SGYS gives pinyin for Chinese persons and books in a Chinese frame (Yao, Jizi, Pei Ju, Han shu), with a one-time '[Korean Gija]' for 箕子. DGDJ's draft rule says 'do not use Mandarin pinyin'. If DGDJ names Chinese figures in later chapters (Yao, Shun, Confucius), the two books need one rule. *Recommendation:* the SGYS rule.
6. **Square brackets** for translator supplements in both books (already shared).

---

## Resolution of the Translator's 28 questions

| refId | Question | Resolution |
|---|---|---|
| 1:14 | 桓国 vs 桓因 | Print kept per founder ruling; full crux note (`hwanguk-realm-of-hwan`, direct for the print; 因 as probable original labelled inference in commentary) |
| 1:13 | Taboo 高 = 堯 | 'Yao [printed 高]' ratified (`goryeo-taboo-substitution`) |
| 1:23 | Taboo 唐高 | 'Yao of Tang [printed 唐高]' ratified; note writes 唐尭 plain |
| 1:25 | Taboo 虎 = 武 | 'King Wu [printed 虎] of Zhou' ratified |
| 1:1,7,8,23 | Orthography 叙/弃/尭 | **Kept as printed**, consistent with the source's orthographyNote (Unicode-distinct print forms kept). Source file untouched. 卽 normalisation left as in source |
| 1:5 | 小昊 | 'Shaohao 小昊' kept; note at v. 4 |
| 1:12 | 𠌲 | 'placed at the head of' kept (`jian-head-of-sections`, inferred) |
| 1:16 | 神市 / 神巿 | 'Sinsi 神市 [the Divine City]' kept; variant in commentary |
| 1:24 | 旀 / 今旀達 | **Changed** to 'Geummidal 今旀達' (`geummidal`, inferred); 'now Midal' in commentary |
| 1:13 | 乃往 | 'Two thousand years ago' kept (`parse-rulings`) |
| 1:13 | 經云 | 'the scripture says' kept; referent unknown (`parse-rulings`) |
| 1:14 | 庶子 | 'a secondary son' kept (`seoja-secondary-son`, inferred) |
| 1:14 | 數意天下 | 'often set his mind on' kept; **天下 changed** to 'all under heaven' (`cheonha`) |
| 1:15 | 三危太伯 | Two names kept; entry set to inferred; *Jewang ungi* evidence added |
| 1:15 | 可以弘益人間 | Draft kept; 'broadly benefit the human world' ratified (`hongik-ingan`); reception in commentary |
| 1:15 | 天符印 | 'three heavenly seals' ratified; identifications in commentary |
| 1:17 | 主命; 在世理化 | Draft kept (`parse-rulings`); alternatives in commentary |
| 1:19 | 靈艾 / 炷 / 蒜 | Draft kept (`lingai-mugwort-garlic`, inferred) |
| 1:19 | 時神 | 'the god' kept; referent Hwanung explained at v. 18 |
| 1:20 | 21 vs 100 days | Both kept, unharmonized (`samchil-twenty-one-days`, direct) |
| 1:21 | 呪願 | 'prayed with incantations' kept (`juwon-incantation-prayer`, inferred) |
| 1:22 | 假化 | **Changed** to 'temporarily transformed himself' (`gahwa-temporary-transformation`, inferred) |
| 1:25 | 隱 / 山神 | 'withdrew into hiding … a mountain god' kept (`parse-rulings`, `shen-god-divine`) |
| 1:25 | Jizi / Gija | **Changed** to 'Jizi 箕子 [Korean Gija]' at first use (`jizi-gija`) |
| 1:26 | 唐裴矩傳; 高麗 | Draft kept; 'Goryeo 高麗 [i.e. Goguryeo]' (`goryeo-goguryeo`); *Sui shu* source in commentary |
| 1:26,27 | Commanderies RR vs pinyin | RR in line, pinyin in commentary (`han-commanderies`) |
| 1:4 | 以至; 注炎; 羲/炎 brackets | Draft kept (`parse-rulings`); brackets only where the print abbreviates |
| 1:8,9 | Unexpressed subjects | Generic supplement; **v. 8 changed** '[His mother]' → '[A woman]' (`note-and-supplement-convention`) |

Also resolved, though not raised as a question: Iryeon's v. 23 calendar note, rendered as a statement (see below).

## English edits (all backed by overlay entries)

| refId | Before | After | Entry |
|---|---|---|---|
| 1:8 | '[His mother] was with child fourteen months' | '[A woman] was with child for fourteen months' | `note-and-supplement-convention-sgys-woh` |
| 1:14 | 'often set his mind on the world under heaven' | 'often set his mind on all under heaven' | `cheonha-all-under-heaven-sgys-woh` |
| 1:22 | 'took on a temporary transformation and married her' | 'temporarily transformed himself and married her' | `gahwa-temporary-transformation-sgys-woh` |
| 1:23 | '(if Yao of Tang 唐尭 came to the throne in a mujin 戊辰 year, then the fiftieth year is jeongsa 丁巳 …)' | '(Yao of Tang 唐尭 came to the throne in a mujin 戊辰 year, so his fiftieth year is jeongsa 丁巳, not gyeongin; I suspect this is not accurate)' | `yao-calendar-note-sgys-woh` |
| 1:24 | '… and is now also [called] Midal 旀達.' | '…, and also Geummidal 今旀達.' | `geummidal-sgys-woh` |
| 1:25 | 'Jizi 箕子' | 'Jizi 箕子 [Korean Gija]' | `jizi-gija-sgys-woh` |

Proofread notes on lines kept: v. 14's genitive parse 'a secondary son of Hwanguk … Hwanung' is kept because it leaves the strain created by 国 visible, as the ruling intends; the clause split 'Long ago there was Hwanguk …; a secondary son, Hwanung, …' is equally possible and is mentioned in the v. 14 commentary. v. 20 keeps the source's order (both animals 'kept the taboo', then the tiger fails); the commentary explains it.

---

## Glossary changes for review

### Central glossary

_None._ This round does not edit the central glossary (v6.0.0). The following `lzh` entries are **proposed** for promotion, because they now recur across three Classical Chinese books (manichaean-hymnscroll-woh, donggyeong-daejeon-woh, samguk-yusa-woh):

- `lzh-tianxia-all-under-heaven`: 天下 = 'all under heaven' (direct).
- `lzh-zhou-incantation`: 呪 / 咒 = 'incantation' (呪文, 呪願) (direct).
- `lzh-korean-romanization-convention`: RR for Korean names in Korean-authored Classical Chinese, hanja after the name without brackets, pinyin for Chinese persons in a Chinese frame (direct, project-wide convention; see shared conventions above).
- `lzh-taboo-substitution-convention`: restore the tabooed name and bracket the printed substitute, '[printed X]' (direct). This will recur in other Goryeo and Joseon texts and in Chinese texts with Tang and Song taboos.

### Per-translation overlay (`_translation-glossary.json` 0.1.0 → 1.0.0)

- Ratified (19): all Translator entries; `status` set, rationales expanded, `lexiconRef` added.
- Modified: `samwi-taebaek-sgys-woh` (claim_type was `direct`, now `inferred`; reason: the reading is contested). `shen-god-divine-sgys-woh` (靈 removed from its scope; reason: the draft rationale reserved 'spirit' for 靈 while the line has 'sacred mugwort'). `romanization-convention-sgys-woh` (Gija bracket, commanderies, hanja without brackets). `note-and-supplement-convention-sgys-woh` (generic subject supplement; appliesTo extended). `goryeo-taboo-substitution-sgys-woh` (appliesTo adds v. 8; bracket format ratified). `giyi-records-of-marvels-sgys-woh` (appliesTo adds v. 11).
- Added: `cheonha-all-under-heaven-sgys-woh` (claim_type: `direct`)
- Added: `jian-head-of-sections-sgys-woh` (claim_type: `inferred`)
- Added: `seoja-secondary-son-sgys-woh` (claim_type: `inferred`)
- Added: `lingai-mugwort-garlic-sgys-woh` (claim_type: `inferred`)
- Added: `samchil-twenty-one-days-sgys-woh` (claim_type: `direct`)
- Added: `juwon-incantation-prayer-sgys-woh` (claim_type: `inferred`)
- Added: `gahwa-temporary-transformation-sgys-woh` (claim_type: `inferred`)
- Added: `yao-calendar-note-sgys-woh` (claim_type: `direct`)
- Added: `geummidal-sgys-woh` (claim_type: `inferred`)
- Added: `jizi-gija-sgys-woh` (claim_type: `direct`)
- Added: `goryeo-goguryeo-sgys-woh` (claim_type: `direct`)
- Added: `han-commanderies-sgys-woh` (claim_type: `direct`)
- Added: `parse-rulings-sgys-woh` (claim_type: `inferred`)

Final count: 32 entries, 24 direct, 8 inferred, 0 speculative.

### Not changed

`source-lzh-1.json` is untouched, including `verses[]` and the orthography policy. The build script `scratchpad/sgys/build.py` no longer reproduces the chapter; the edited `chapter-1.json` is authoritative.
