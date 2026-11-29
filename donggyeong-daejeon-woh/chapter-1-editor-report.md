# Chapter 1 Editor Report

**Book:** Donggyeong Daejeon (東經大全), WoH Translation (DGDJ-WOH)
**Chapter:** 1, 布德文 Podeok-mun, 'On Spreading Virtue', DGDJ-1:1–30 (1883 Gyeongju edition, leaves 1a–2b; NAL copy, very probably a 20th-century photographic facsimile of the 1883 print)
**Editor pass:** 2026-11-29 (claude-opus-5-5, acting as woh-editor)
**Status at end of pass:** `editor-review`, version `0.1.0` → `1.0.0-rc1`

---

## Summary

This is the Cheondogyo pilot and the project's first Korean-authored Classical Chinese text. The central glossary (v6.0.0) has no Chinese or Korean lemmata, so every decision lives in the overlay.

- **Overlay** `_translation-glossary.json`: `0.1.0` → **`1.0.0`**. 25 entries. The 19 Translator entries are ratified, and each rationale is extended to at least three sentences with the Editor's ruling. 6 entries were added: 3 `direct` (verse division, presentation conventions, 法 'method') and 3 `inferred` (爲 'serve', the v. 29 忘/妄 reading, parse rulings). **No speculative entry.**
- **Editorial questions:** 29 of 29 resolved; `editorial_questions[]` cleared. Each resolution is in the table below.
- **Commentary:** written for 19 of 30 verses (1, 2, 3, 10, 11, 12, 13, 15, 17, 18, 19, 21, 22, 24, 25, 26, 28, 29, 30). The other verses follow the literal reading and have no note.
- **English edits:** 4 lines changed (vv. 15, 21, 28, 29). Each is backed by an overlay entry (rule 7) and listed below.
- **Accuracy point (vv. 12–18):** the line says what the text says. 仙語 is 'the words of some immortal' that 'entered my ears', and the speaker says 'The people of the world call me Sangje (上帝)'. There is no 'voice from the sky' in the text, and none was added. The church's dating and names for the event (Cheonil, 25 May 1860; 天師問答) and Choe's second account in Nonhak-mun ('I looked and did not see it, I listened and did not hear it'; 'my mind is your mind') are given in commentary at v. 12 with their sources.
- **Lens:** no Wheel of Heaven vocabulary in any line. Two comparative notes (vv. 15, 19) are labelled **inferred, structural only**. Each states the counter-evidence and explicitly declines the identification. The dictated canon (TBWTT; Yahweh's paragraphs in ETTMTTP ch. 2, per ADR 0018) says nothing about Donghak, so **no framework claim** is made anywhere.

**Sources actually used in this pass**
- The 1883 print, through the second-read source file.
- The PD text of the rest of the Donggyeong Daejeon, in the 1888 Muja text on zh.wikisource: Nonhak-mun, Sudeok-mun, Bulyeon giyeon, the 呪文 section and 座箴. It was used for Choe's own glosses and parallels, quoted only in short Classical Chinese phrases with working English. It was not used as a source for this chapter's text.
- The Kangxi Dictionary (PD; zh.wikisource transcription), s.v. 忘, 妄, 唇, 脣, 仙, 僊.
- Classical loci checked from memory and cited by standard reference: *Analects* 14.13; *Laozi* 57; *Zhuangzi* 駢拇; *Zuozhuan* Duke Xi 5; *Shujing* 堯典.
- TBWTT-1:40–47, 4:21 and 4:70, checked verbatim in data-library.
- Korean Wikipedia, 최제우 (tertiary), consulted only for the dates of the event (lunar 4.5.1860 = 25 May 1860), the 1861 composition of Podeok-mun and the 1864 execution.

**Not available in this pass:** the Cheondogyo church's English scripture, Beirne 2009 (*Su-un and His World of Symbols*), Kallander 2013 (*Salvation through Dissent*), and modern Korean annotated editions. Readings were **not** checked against them, and no wording was taken from them. Morohashi is copyrighted and was not used. Giles 1912 and Couvreur (PD) were not accessed. No PD English translation of Podeok-mun is known. One later practice is reported in commentary as unverified: burning the talisman and drinking the ash (v. 19).

---

## Speculative entries requiring sign-off

_None committed._ No overlay entry is `speculative`. Two speculative identifications were considered and **declined**. They are recorded here so that the founder can see where the lens stops.

### Proposed, NOT committed: the 1860 speaker as one of the Elohim

**Source:** 仙語 … 世人謂我上帝 (vv. 12–18)
**WoH choice under consideration:** identifying the speaker who calls itself Sangje, and who commissions Choe, with one of the Elohim, the auditory contact being read as telepathic contact of the kind TBWTT-1:40 mentions ('Again by telepathy I made you buy it').
**Why speculative:** no source makes the identification. The canon's general statement that 'almost all the religious books allude to us more or less clearly' (TBWTT-5:54) does not name Donghak, and applying it here is a cross-tradition synthesis. The text also counts against it. Choe sees no one. His second account says 'I looked and did not see it, I listened and did not hear it' and has the speaker say 'my mind is your mind' and 'the spirits are I'. That is the basis of the immanent Donghak doctrine of 侍天主 (bearing Cheonju within) and, later, of Cheondogyo's 人乃天.
**What was committed instead:** an **inferred, structural** note at v. 15. It compares only the shape of the commissioning narrative with TBWTT-1:40–47 (chosen for a mission; 'Why did you choose me?'; watched since birth; charged to teach or write) and lists the differences.
**Recommendation:** drop as an identification. Keep the structural note, or remove it if the founder prefers. Removing it affects nothing else.

### Proposed, NOT committed: the talisman ('medicine of the immortals') as a technology

**Source:** 靈符 … 其名僊藥 (vv. 17–19)
**WoH choice under consideration:** reading the healing talisman as a technical means given by an advanced visitor, after the canon's account of Jesus' healings as applied science (TBWTT-4:21, 4:70).
**Why speculative, and against the text:** vv. 20–22 give the text's own explanation. The talisman healed only sometimes, it failed with those who did not follow the Way and virtue, and Choe attributes its effect to the recipient's sincerity and reverence. The account is devotional throughout.
**What was committed instead:** an **inferred, structural** note at v. 19 (a healing gift attached to a commission). It quotes the canon passages and states the counter-evidence.
**Recommendation:** drop as an identification. Keep or remove the structural note at the founder's discretion.

---

## Unresolved editorial questions

All 29 Translator questions are resolved in the apparatus. The items below are verification tasks or matters of taste for the Reviewer or founder.

### `DGDJ-1:29` — 忘 read as 妄

**Issue:** 忘略記出 is hard as printed (1883 and 1888).
**Options considered:** (a) the draft's 'Forgetting [myself]' (supplies an object); (b) read 忘 for its Sino-Korean homophone 妄 'presumptuously', the modest formula for introducing one's own writing; (c) the Wikisource punctuation 世則無奈忘, which attaches 忘 to the lament.
**Ruling taken:** (b), 'I have presumed to set this down in brief'. The source is not emended. Entry `mang-presume-dgdj-woh` (inferred), evidence from the Kangxi Dictionary in the rationale.
**Why escalating:** this is the only reading in the chapter that rests on a substitution, and it has not been checked against a modern critical Korean edition. If the Reviewer prefers (c), the line becomes roughly 'there is nothing to be done and no forgetting it; I have set this down in brief…'. That would be a glossary modification.

### `DGDJ-1:1` — text base (facsimile) and 敎/教

**Issue:** the NAL copy is very probably a 20th-century photographic facsimile of the 1883 Gyeongju print. 敎 is a policy normalisation that the 1-bit scan cannot confirm glyph by glyph.
**Ruling taken:** no change to the English. The facsimile wording is kept in `translation.sourceText`, `verificationStatus` and `_meta.json`.
**Why escalating:** only the founder can decide whether an original 1883 impression must be seen before `stable`. The text is not expected to change.

### `DGDJ-1:1–30` — refIds

**Ruling taken:** the 30 sense-cuts are kept (`verse-division-dgdj-woh`). The Reviewer should confirm, so that refIds can be frozen at sign-off. One debatable boundary, v. 3 常然 vs 1888 常。然, is noted in commentary. It does not affect the English.

### `DGDJ-1:15`, `DGDJ-1:19` — comparative notes

Both notes are labelled inferred (structural only). They need the founder's yes or no as house policy: the Manichaean precedent kept a comparable note but labelled it speculative, because there the comparison applied a canon statement to the Envoys themselves. These notes compare narrative form only and decline the identification, which is why they are labelled inferred.

---

## Resolution of the Translator's 29 questions

| refId | Question | Resolution |
|---|---|---|
| 1:1 | Verse division | Keep 30 cuts; dialogue turns and separate sentences kept as units; source verse strings not the Editor's to change (`verse-division`) |
| 1:1 | Romanization | Revised Romanization + hanja in round brackets at first use; Podeok-mun hyphenated; translated terms without hanja (ratified `korean-romanization-convention`). Format differs from samguk-yusa-woh (bare hanja) for a local reason; central convention proposed below |
| 1:13 | Speaker pronoun | 'it said' / 'I said' (`presentation-conventions`) |
| 1:17 | 僊藥 / 仙藥 | Rendered identically; Kangxi 僊 同仙; variants noted in commentary (`presentation-conventions`, `seon-immortal`) |
| 1:29 | 忘 | Read as homophone 妄: 'I have presumed to set this down in brief' (**changed**; `mang-presume`, inferred; escalated above) |
| 1:10 | Honorific blanks | Not marked in English; reported in commentary at vv. 1, 10, 13, 21 (`presentation-conventions`) |
| 1:24 | 唇 / bracketed proverb | 唇 = 脣 (Kangxi: popular writing); bracketed completion kept |
| 1:1 | Facsimile / 敎 | No English change; facsimile wording kept; escalated above |
| 1:1 | 天主 | Cheonju (天主) in all three places; 'Lord of Heaven' and Hanullim in commentary |
| 1:13 | 上帝 | Sangje (上帝), no gloss in line; 'the Lord on High' in commentary |
| 1:1 | 造化 | 'creative transformation' (Choe's own gloss 造化者 無爲而化也) |
| 1:2 | 無爲而化 | Literal kept, both readings open; Choe's gloss favours (b), in commentary (`parse-rulings`) |
| 1:4 | 天命 | 'the decree of Heaven' |
| 1:6 | 君子; 學成道德 | 'noble persons'; literal 'learning became the Way and virtue' kept |
| 1:10 | Parse; 西洋; 堂; date | Parse (a); 'the people of the West'; 'halls'; 1860 in commentary only (`parse-rulings`) |
| 1:11 | 其然豈其然 | Draft kept; *Analects* 14.13 echo in commentary |
| 1:12 | 仙語 | 'the words of some immortal' kept; not 'voice', not 'sky' |
| 1:15 | 無功; 生汝; 法 | 'no success'; 'brought you forth'; **changed** 'law' → 'method' (`beop-method`) |
| 1:17 | 靈符; 太極; 弓弓 | 'spirit talisman'; 'the Great Ultimate'; 'gunggung (弓弓)'; Sudeok-mun 弓乙 in commentary |
| 1:18 | 爲我; 長生 | 'teach people to serve me' (`wi-serve`, inferred); 'live long' |
| 1:19 | 符書; 潤身 | 書 as verb; 'refreshed' kept (`parse-rulings`) |
| 1:21 | 至爲天主; 有中 | **Changed** to 'served Cheonju to the utmost' (`wi-serve`); 'took effect' kept |
| 1:22 | 受人 | (a) recipient's sincerity (`parse-rulings`) |
| 1:23 | 數; 是故 | 'a fate of injury and harm'; 'For this reason' kept (the link is loose in the Chinese too) |
| 1:24 | 天下 | 'all under heaven' kept; China (fall of Beijing, Oct 1860) in commentary from Nonhak-mun 中國燒滅 |
| 1:25 | 輔國安民 | Draft kept; later watchword in commentary |
| 1:26 | 時運 | 'the turn of the times' |
| 1:28 | 其或不然 | **Changed** to 'perhaps it will not be so with them' (`parse-rulings`) |
| 1:30 | 欽哉訓辭 | Draft kept; *Shujing* formula in commentary |

## English edits (all backed by overlay entries)

| refId | Before | After | Entry |
|---|---|---|---|
| 1:15 | 'to teach people this law' | 'to teach people this method' | `beop-method-dgdj-woh` |
| 1:21 | 'utterly devoted to Cheonju' | 'served Cheonju to the utmost' | `wi-serve-dgdj-woh` |
| 1:28 | 'perhaps it is not so.' | 'perhaps it will not be so with them.' | `parse-rulings-dgdj-woh` |
| 1:29 | 'Forgetting [myself], I have briefly written this out as an instruction to show them.' | 'I have presumed to set this down in brief, as an instruction to show them.' | `mang-presume-dgdj-woh` |

---

## Glossary changes for review

### Central glossary

_None._ This round does not edit the central glossary. Proposed for promotion when the next Korean or Chinese text is ratified:

- `ko-revised-romanization-convention`: Revised Romanization for Korean names and untranslated terms, with hanja at first use. Shared with samguk-yusa-woh. The two books differ only in format (round brackets here, bare hanja there, because Samguk Yusa reserves round brackets for the print's own notes); the central entry should state the principle and leave the format to the overlay. (direct)
- `shangdi-sangje`: 上帝 as a reported or used name, kept romanized in the line and glossed 'the Lord on High' in commentary. Candidate texts are any Chinese classic or Korean text in the corpus that uses 上帝. (direct)

### Per-translation overlay (0.1.0 → 1.0.0)

- Ratified (19, claim_type unchanged, all `direct`): `korean-romanization-convention`, `cheonju`, `sangje`, `cheonmyeong-decree-of-heaven`, `cheondo-way-of-heaven`, `heaven-principle-virtue`, `dodeok-way-and-virtue`, `gunja-noble-person`, `seodo-western-way`, `yeongbu-spirit-talisman`, `jumun-incantation`, `gunggung`, `seon-immortal`, `podeok-spreading-virtue`, `boguk-anmin`, `siun-turn-of-the-times`, `cheonha-all-under-heaven`, `johwa-creative-transformation`, `taegeuk-great-ultimate` (all suffixed `-dgdj-woh`). `wohChoice` is unchanged in each. Rationales are extended, and `lexiconRef` now states what was and was not checked.
- Added: `verse-division-dgdj-woh` (claim_type: `direct`)
- Added: `presentation-conventions-dgdj-woh` (claim_type: `direct`)
- Added: `beop-method-dgdj-woh` (claim_type: `direct`)
- Added: `wi-serve-dgdj-woh` (claim_type: `inferred`)
- Added: `mang-presume-dgdj-woh` (claim_type: `inferred`)
- Added: `parse-rulings-dgdj-woh` (claim_type: `inferred`)
