# Chapter 1 Editor Report

**Book:** The Manichaean Hymnscroll (摩尼教下部讚), WoH Translation (MHYM-WOH)
**Chapter:** 1, 歎諸護法明使文 'Hymn in Praise of the Light Envoys Who Protect the Law', MHYM-1:1–70 (Taishō T54 no. 2140, pp. 1274b24–1275b10; British Library S.2659)
**Editor pass:** 2026-11-29 (claude-opus-5-5, acting as woh-editor)
**Status at end of pass:** `editor-review`, version `0.1.0` → `1.0.0-rc1`

---

## Summary

This is the pipeline's first Classical Chinese text. The central glossary (v6.0.0) has no Chinese lemmata, so every decision lives in the overlay.

- **Overlay** `_translation-glossary.json`: `0.1.0` → **`1.0.0`**. 29 entries: the 19 Translator entries are ratified (`fuduodan` reserved, no occurrence in ch. 1). 10 entries were added: 6 `inferred` rulings, 1 `inferred` name identification and **3 `speculative`** transcription identifications.
- **Editorial questions:** 35 of 35 resolved; `editorial_questions[]` cleared. Each resolution is listed in the table below.
- **Commentary:** written for 27 of 70 verses (1, 2, 6, 8, 11, 14, 15, 16, 18, 19, 21, 32, 33, 34, 36, 39, 41, 45, 47, 53, 54, 55, 58, 59, 63, 64, 70). The other verses follow the literal reading and have no note.
- **English edits:** 7 lines changed (vv. 19, 20, 47, 55, 59, 63, 64). Each is backed by an overlay entry (rule 7) and listed below.
- **Lens:** no Wheel of Heaven vocabulary in any line. There is one comparative note (v. 47), labelled speculative and escalated below.

**Sources actually used in this pass:** the Taishō print, through the second-read source file and its CBETA collation note; general reference works cited by name in the commentary (Chavannes & Pelliot's PD edition of the Compendium, *Journal asiatique* 1911–1913; DDB; Pulleyblank 1991; Durkin-Meisterernst 2004; Lieu 1992).
**Not available in this pass:** Tsui Chi 1943 (BSOAS 11, with Henning's notes), Schmidt-Glintzer 1987, Mikkelsen 2006 and the S.2659 manuscript images. Readings were **not** checked against them, and no wording was taken from them. Where an entry names Tsui Chi/Henning or Mikkelsen, it names them as the place to verify, not as a source consulted.

---

## Speculative entries requiring sign-off

### `jieshangnusi-identification-mhym-woh`

**Source:** 劫傷怒思 (v. 39), *Jié-shāng-nù-sī*
**WoH choice:** the line keeps the pinyin. Commentary mentions the sometimes-proposed comparison with an angel name *Qaftīn-* / *Kaftīnūs* as unverified.
**Why speculative:** the comparison came from the Translator's notes. This pass could not trace it to a checked source or test it against the Middle Chinese values.
**Recommendation:** ship as speculative. **Downgrade to inferred** if Henning's note (Tsui Chi 1943) or Mikkelsen 2006 confirms it. The line is unaffected either way.

### `incipit-niaoliefuwa-afulan-mhym-woh`

**Source:** 鳥列弗哇阿富覽 (v. 1, first line)
**WoH choice:** pinyin in the line, untranslated. Commentary gives 阿富覽 ~ Parthian *āfur-* 'praise' (e.g. *āfurām*) as a partial, unproven analysis.
**Why speculative:** only three of seven characters have even a plausible analysis, and none is checked against a known Parthian parallel.
**Recommendation:** ship as speculative, in commentary only. Downgrade if a checked source supplies the Iranian original.

### `attribution-zihei-mangni-dianda-mhym-woh`

**Source:** 子黑哆忙儞電達作 (heading, Taishō 1274b25)
**WoH choice:** the heading keeps the whole string as one pinyin unit. Commentary notes that 忙儞 may be Mani and 電達 may be Middle Persian *dēndār*, both unverified.
**Why speculative:** neither the segmentation (does 子 belong to the name?) nor either element has been checked.
**Recommendation:** ship as speculative, in commentary only.

### Proposed, NOT committed: Light Envoys / Raëlian 'angels' comparison

**Source:** 明使 and the Father's charge (vv. 14, 47–48, 54, 56, 58, 64)
**WoH choice under consideration:** a comparative note at v. 47 only. It sets the armed company of envoys, sent by a Father to guard a human community under a chief commander, beside TBWTT-3:214–215, where the creators 'placed men of theirs, «angels»' among the Persians and Greeks, with 'the angel Michael' at the head of the delegation helping the Persians.
**Why speculative:** the canon passage itself is a framework claim. Applying it to the Manichaean Envoys is a cross-tradition comparison that no source makes. The note also states the counter-evidence plainly: the Chinese presents the Envoys as beings of Light 'brought forth in the beginning' (v. 64), not as humans or visitors.
**Recommendation:** keep the note in commentary, labelled speculative. Following the Ōmoto / Hidden Words precedent (standing lens-neutral ruling, 2026-07-03), **no glossary entry is committed** and nothing touches the line. If the founder prefers, the note can be removed without affecting anything else.

---

## Unresolved editorial questions

All 35 Translator questions are resolved in the apparatus. The items below are **open items for the founder or Reviewer**. They are verification tasks or matters of taste, not unresolved readings.

### `MHYM-1:15, 1:18, 1:32, 1:33, 1:41, 1:53, 1:11` — manuscript check

**Issue:** six text-critical readings (慓→慄, 甲伏→甲仗, 幖→慓/慄, the surplus 魔, 令時→今時, 寥蕳→料簡) and one unidentified glyph (𮂶) rest on the Taishō print plus CBETA only.
**Options considered:** see `textual-readings-mhym-woh` and `liaojian-sort-out-mhym-woh`.
**Why escalating:** the S.2659 images (IDP) and the Tsui Chi / Schmidt-Glintzer readings were not available. All readings are labelled `inferred` and stated in commentary.
**Recommendation:** before `stable`, have someone check S.2659 (and, for readings only, Tsui Chi 1943) at these seven places. The second reader's 懼/懽 and 辦/辨 queries are settled for 懼 and 辦 on sense.

### `MHYM-1:58` — Jacob identification

**Issue:** `yejufu-jacob-identification-mhym-woh` is labelled `inferred` from the Middle Chinese values and the reported angel Jacob of Iranian Manichaean texts. The Iranian attestation was not re-checked first-hand.
**Recommendation:** keep it `inferred`. The Reviewer should confirm the attestation (Henning's notes; Durkin-Meisterernst 2004 s.v.). The line keeps the pinyin regardless.

### `MHYM-1:59` — 能救父, 'save the father'

**Issue:** the Translator's draft had 'save the Father', which points the reader at the Compassionate Father of vv. 47–48. In Manichaean doctrine that figure is never rescued.
**Ruling taken:** 'who was able to save the father' (lower case). Commentary names the Primal Man (先意), whom the Living Spirit rescues in the myth, as the probable referent and records the alternative parse 'the father who is able to save'. Entry: `jiufu-save-the-father-mhym-woh` (`inferred`).
**Why flagged for the founder:** this is the doctrinally weightiest verse, and lower-case 'father' is a typographic signal some readers may miss. The alternative is a bracketed gloss, 'the father [the Primal Man]'. It was rejected because it puts a name in the line that the Chinese does not give.

### `MHYM-1:36` etc. — 法門 'gate of the Law'

**Ruling taken:** literal 'gate of the Law' at all four occurrences, with the institutional sense ('the Church') explained in commentary.
**Why flagged:** a matter of house style. The literal rendering is opaque on first reading. If the founder prefers readability, 'the Teaching' is the fallback; it would need a glossary modification and a major version bump.

### Book-level (from `_meta.json`)

The Coptic Psalm-Book, the preferred Manichaean pilot, is pending a founder decision on its US-copyright route. That decision is outside this chapter.

---

## Resolution of the Translator's 35 questions

| refId | Question | Resolution |
|---|---|---|
| 1:1 | Attribution string | One pinyin unit; possible elements in commentary; `attribution-…` (speculative) |
| 1:1 | '[Part One]' label | Kept, bracketed. The title says 有三疊 'three parts', and the brackets mark the editorial insertion |
| 1:1 | Incipit 鳥列弗哇阿富覽 | Pinyin in the line; *āfur-* analysis in commentary; `incipit-…` (speculative) |
| 1:2 | Grammatical person | Mixed convention ratified (`address-person-convention`, inferred) |
| 1:2 | 常明 | 'ever-bright' kept; alternative in commentary |
| 1:6 | 魔法 | 'the laws of the demons' (Tang Buddhist 魔法 vs 佛法 contrast; commentary) |
| 1:8 | Hearers/Auditors | 'Hearers' ratified; Compendium grade list cited |
| 1:10 | 犯網毒 | Draft kept ('transgression, net and poison'): the least committal three-noun parse |
| 1:11 | 寥蕳 | Read 料簡 'sort out' (`liaojian-…`, inferred) |
| 1:15 | 慓/慄; 懼/懽 | 戰慄 'trembling' (with CBETA); 懼 kept (`textual-readings`) |
| 1:15 | 記驗 | 'signs and proofs' kept |
| 1:16 | 善信; 持孝 | 'good tidings' (courier sense, v. 54); 持孝 literal, note |
| 1:18 | 甲伏; 辦/辨; 童男童女 | 甲仗 (as v. 58); 辦; 'youths and maidens' |
| 1:19 | Couplet syntax 19–20 | **Changed:** v. 19 self-contained, v. 20 'They always bring joy …' (`parse-rulings`) |
| 1:21 | 接引儭贈 | Draft kept (general wording covers both readings); note |
| 1:22 | 同卿 | 'their fellows' kept; no emendation to 同鄉 (note at v. 33) |
| 1:32 | 幖者 | Read 慓/慄 'those who tremble' (`textual-readings`) |
| 1:33 | Surplus 魔 | Not translated; source unemended (`textual-readings`) |
| 1:34 | 樂性者 | 'those of glad nature' kept; alternatives in note |
| 1:36 | 法門 | 'gate of the Law' ratified; sense in commentary (flagged for taste, above) |
| 1:38 | 成辦; 伎藝 | 辦; 'skills' (consistent with v. 68) |
| 1:39 | 劫傷怒思 | Pinyin; comparison unverified (`jieshangnusi-…`, speculative) |
| 1:41 | 令時 | Read 今時 'now' (`textual-readings`) |
| 1:45 | 慕闍; 歡樂 | 'the mùdū (Teachers)'; causative 'Gladden' |
| 1:46 | 於諸聖獲大勝 | Draft kept ('through the holy ones … great victory') |
| 1:47 | 恕; 故令 | 'forgive us' kept; **changed** 故令 → 'expressly charged' (`guling-…`) |
| 1:53 | 𮂶 | 'cut down' by context; identity of the glyph open (`textual-readings`) |
| 1:54 | 大聖 | 'the Great Holy One', referent unnamed; Father inferred in commentary |
| 1:55 | 法體 | **Changed** to lower-case 'body of the Law' (`fati-…`, inferred) |
| 1:58 | 耶俱孚 | Pinyin; Jacob inferred in commentary (`yejufu-…`) |
| 1:59 | 淨風; 能救父; subject of 勅 | 'the Pure Wind' (Living Spirit in commentary); **changed** to 'the father' (`jiufu-…`); Pure Wind is the subject of 勅 |
| 1:60 | 何故不勤 | Draft kept (covers reproach and exhortation) |
| 1:63 | 是上人相常記念 | Draft parse kept; **changed** 'who subdued' → 'demon-subduing' (tenseless) (`parse-rulings`) |
| 1:64 | 元化; 故令; subject | 'brought forth in the beginning'; **changed** to 'he expressly has them'; causer most likely the Father (note) |
| 1:70 | 救拔詮者 | 'rescue the expounders' kept (parallel 救拔羔子, v. 30) |

## English edits (all backed by overlay entries)

| refId | Before | After | Entry |
|---|---|---|---|
| 1:19 | '…, as the sun in its full strength melts dark shadows,' | '… melt like dark shadows before the sun in its full strength.' | `parse-rulings-mhym-woh` |
| 1:20 | 'they always turn into joy …' | 'They always bring joy …' | `parse-rulings-mhym-woh` |
| 1:47 | 'it is for this that the Compassionate Father charged you' | 'the Compassionate Father expressly charged you' | `guling-expressly-charged-mhym-woh` |
| 1:55 | 'Body of the Law' | 'body of the Law' | `fati-body-of-the-law-mhym-woh` |
| 1:59 | 'save the Father' | 'save the father' | `jiufu-save-the-father-mhym-woh` |
| 1:63 | 'the general who subdued the demons' | 'the demon-subduing general' | `parse-rulings-mhym-woh` |
| 1:64 | 'adorn themselves; therefore he has them' | 'adorn themselves, and he expressly has them' | `guling-expressly-charged-mhym-woh` |

---

## Glossary changes for review

### Central glossary

_None._ This round does not edit the central glossary. The following **`lzh` entries are proposed** for promotion when a second Classical Chinese text enters the corpus (for example the Chinese Manichaean Traité or Compendium, or a Buddhist or Daoist text):

- `lzh-pinyin-transcription-convention`: tone-marked, hyphenated pinyin in the line for sound-transcriptions; reconstructions in commentary with their own claim_type (direct). Project-wide convention.
- `lzh-fa-law`: 法 = 'the Law' (capitalised for the religion), not 'Dharma', in non-Buddhist texts that borrow Buddhist vocabulary (direct).
- `lzh-mo-demon`: 魔 = 'demon'; titles 魔王 / 魔尊 kept distinct (direct).
- `lzh-waidao-heterodox`: 外道 = 'the heterodox' (direct).
- `lzh-mingshi-light-envoy`: 明使 = 'Light Envoy', never 'angel'. It should be cross-referenced with the central `malakh-elohim-messenger` decision so 'envoy' (Chinese 使) and 'messenger' (Hebrew malʾākh) stay distinct and consistent (direct).
- `lzh-jingfeng-pure-wind`: 淨風 = 'the Pure Wind' in the line, with the Living Spirit identification in commentary (direct). Recurs across the Chinese Manichaean corpus.

### Per-translation overlay (`_translation-glossary.json` 0.1.0 → 1.0.0)

- Ratified (19; status set, rationales expanded to at least three sentences, `lexiconRef` added since Strong's numbers do not apply): all Translator entries. The flags on `jingfeng`, `dasheng`, `famen`, `tingzhe`, `mudu`, `fa` and `address-person-convention` are resolved. `fuduodan-bishop-title` is marked *reserved* (no occurrence in ch. 1).
- Added: `textual-readings-mhym-woh` (claim_type: `inferred`)
- Added: `liaojian-sort-out-mhym-woh` (claim_type: `inferred`)
- Added: `guling-expressly-charged-mhym-woh` (claim_type: `inferred`)
- Added: `jiufu-save-the-father-mhym-woh` (claim_type: `inferred`)
- Added: `fati-body-of-the-law-mhym-woh` (claim_type: `inferred`)
- Added: `parse-rulings-mhym-woh` (claim_type: `inferred`)
- Added: `yejufu-jacob-identification-mhym-woh` (claim_type: `inferred`)
- Added: `jieshangnusi-identification-mhym-woh` (claim_type: `speculative`)
- Added: `incipit-niaoliefuwa-afulan-mhym-woh` (claim_type: `speculative`)
- Added: `attribution-zihei-mangni-dianda-mhym-woh` (claim_type: `speculative`)
- Modified (wording only, no change to the English line beyond the edits above): `fa-the-law` (法體 now points to `fati`; 法門 points to `famen`), `pinyin-transcription-convention` (`appliesTo` adds the heading and v. 45).
