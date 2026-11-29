# Chapter 6 Editor Report

**Book:** ofudesaki-woh (Tenrikyō, Ofudesaki Part 6, 第六號, Meiji 7 twelfth month, 134 waka)
**Editor:** claude-opus-5-5 (editor), 2026-11-29
**Chapter:** `chapter-6.json` moved from `draft` 0.1.0 to `editor-review` **1.0.0-rc1**
**Overlay:** `_translation-glossary.json` moved from 0.1.0 (37 provisional) to **1.0.0** (47 entries: 16 direct, 30 inferred, 1 speculative proposed)
**Central glossary:** v6.0.0, not edited (it has no Japanese lemmata; proposals below)

## Summary

- All **35 editorial questions** are resolved; `editorial_questions[]` is empty. None is escalated as unresolved. Two decisions are flagged below for the founder to confirm.
- **10 English lines changed**, each under a glossary entry: 6:5, 6:6, 6:13, 6:17, 6:21, 6:39, 6:46, 6:52, 6:62, 6:84. In addition, the kana glosses for technical terms were removed from **28 further lines** under a new convention (38 lines changed in all). Proper names keep their kana on first use.
- Notes (`notes.official`) were written for **49 verses**. The Translator's draft used the legacy `commentary` key, which was empty throughout. It has been replaced by `notes: {official, community: []}`, the field the library renderer reads (bifrost `macros/library.html`, `render_verse`) and the field the finished pilots use (oomoto-shinyu-woh, thanh-ngon-hiep-tuyen-woh, hidden-words-woh, gospel-of-thomas-woh).
- `_meta.json` is updated for a translated pilot: chapterCount 1, chapterFiles = chapter 6 (134), paragraphCount 134, status `planned` removed (as in the sibling pilots), and the description is rewritten with honest scope.

## The traditional-reading source: what was actually consulted

The brief named the 1928 おふでさき 附・釈義 (NDL pid 1025691 and companion volumes). NDL search shows the set has **five volumes**. Only vol. 2 (Parts 3–5, pid 1025691) and vol. 4 (Parts 10–13, pid 1109285) are digitised. **Vol. 3 (自第6号至第9号, pp. 139–244), which contains Part 6, is not in NDL Digital.** The bibliographic record points to Niigata Prefectural Library.

Instead I read **おふてさき釈義並に索引** (Tenrikyō Kyōgi oyobi Shiryō Shūseibu, 1937; NDL pid 1112846; PDM), from frames R0000083–R0000100 for Part 6 (pp. 137–164) and frames R0000009–R0000011 for the preface. The preface (記念版の辭, p. 11) describes it as a **revised commemorative edition** of the 1928 publication, issued for the Foundress's 50th anniversary and the centenary of the founding, by the same office. The notes cite it as "*Shakugi* (1937)". The 1928 wording may differ in places, and nobody has checked it against the 1937 text. Copyright: it is a corporate work of 1937. Its Japanese term (50 years from publication) ran out at the end of 1987, before the URAA date, so it is public domain in the US as well; NDL marks it PDM. The scan **lacks p. 136** (6:1–2).

Downloads are at `…/scratchpad/library-round/ed-ofudesaki/raw/` and page crops at `…/ed-ofudesaki/v/`. The Tenrikyō HQ English translation was not consulted.

Readings the commentary settled or confirmed:

| Verse | Commentary (page) | Effect |
|---|---|---|
| 6:5–6 | 上たる = upper classes; 火と水 = God the Parent's protection (ref. 2:40); わける = settling the world's tangles smoothly (p. 137) | 'divided' changed to 'sorted out' |
| 6:13 | あき = harvest time, here the wheat harvest; Jiba fixed Meiji 8/5 (p. 139) | 'autumn' changed to 'harvest time' |
| 6:14 | 多くの人々がくらしてゐる (p. 140) | draft confirmed |
| 6:17 | 'you will come out onto the main road' (pp. 140–141) | subject 'you' supplied |
| 6:21 | the three who should be right arms; foretells the deaths of three named followers (pp. 141–142) | conditional reading replaced by topic reading |
| 6:31–51 | whole-story retelling: Tsukihi = moon (Kunitokotachi) + sun (Omotari); consultation **within Tsukihi**; fish and serpent persuaded (承知させ); instruments with creatures and functions; 900,099,999; growth stages (pp. 144–148) | notes 6:31–50 |
| 6:52 | Izanagi and Izanami are the father and mother kami; their child Amaterasu is at the Kōtaijingū of Ise; reverence for the Kōtaijingū is a basic tenet (p. 149) | Tenshōkō parse confirmed |
| 6:56 | 天降り, borrowing the Foundress's mouth (p. 150); the descent dated Tenpō 9/10/26 (1838) (p. 148) | draft confirmed |
| 6:57–63 | the shrine = the Foundress; black crested clothing, then red clothing (pp. 150–152) | 6:62 changed to 'red and bright' |
| 6:70 | Nara Chūkyōin summons, **明治七年陰暦十一月十七日** (p. 154) | calendar ruling |
| 6:84 | refers back to 6:31–51 (p. 156) | 'conferred with them' |
| 6:105, 6:119 | 医者よ薬よ (p. 160); ハかこ = わが子 (p. 164) | draft confirmed |
| 6:106 | いき, てをどり among the Sazuke (pp. 160–162) | draft confirmed |

The commentary does not explain **いと** (6:31, 34, 37, 52). It also gives no separate gloss for 6:39: that verse falls inside the 6:31–51 retelling.

## Rulings on the questions the brief singled out

**6:52 てしよこ.** Read as 天照皇 Tenshōkō; 天照皇大神宮 is the Inner Shrine of Ise. The commentary reads the verse as naming the Kōtaijingū. The parse これで証拠の ('with this as proof') needs an added で and is not the commentary's reading. The line now reads 'this is the Grand Shrine of Tenshōkō.' The note adds that the commentary's stress on Ise belongs to the prewar alignment with State Shintō (`daijingu-6-52-ofudesaki-woh`, inferred).

**6:39 and 6:84: one kami deliberating, or several together?** This is the passage a Wheel of Heaven reading would lean on, so I report exactly what each witness says.
- **6:39** 神のそふだん = 神の相談. 相談 implies a counterpart, so the line now reads 'the kami's **consultation**' (the draft had 'deliberation', which can be solitary). The line still names no party, and 'the kami' stays unmarked for number, as 神 is.
- **6:84** たんぢやい = 談じ合い, a reciprocal verb. The only parties the verse gives are Tsukihi and the creatures just drawn, so the line reads 'I conferred **with them**'.
- **Tenrikyō's reading** (1937, p. 144): the consultation is between the moon and the sun of Tsukihi, and Tsukihi then gains the fish's and serpent's consent.
- **Neither the text nor the tradition describes a council of separate makers.** 6:50 calls every other being an 'instrument'.

The structural comparison with TBWTT 2:26–27 ('Let us make', read as the Elohim among themselves) is stated as inferred and limited to 'talk precedes the making'. The note says outright that a council-of-makers reading goes beyond the text and against Tenrikyō's reading. Entry: `sodan-danjiai-consultation-ofudesaki-woh` (inferred).

**6:46 number.** 900,099,999 (commentary: 九億九萬九千九百九十九人, p. 146). The line now reads 'nine hundred million and ninety-nine thousand, / nine hundred and ninety-nine persons'. The figure is in the note (`counts-and-measures-ofudesaki-woh`, direct).

**Calendar of 明治七年十二月.** I ruled it **lunar**: about 8 January to 5 February 1875, and the 21st (sub-heading before 6:55) about 27 January 1875. The reasons:
- The commentary dates the period's events by the lunar calendar.
- Only the lunar reading keeps the order. The Nara summons the commentary ties to 6:70 fell on lunar 11/17, about 25 December 1874. That date is after a Gregorian '12th month 21st', yet 6:70 comes after that sub-heading and treats the event as past.

The conversions come from mean lunations and are accurate to about a day. `_meta` keeps the usual citation 'December 1874' beside the lunar date. Entry: `part-and-dated-headings-ofudesaki-woh` (revised).

**Originals in the line (Q34).** This decides the book's practice; oomoto-shinyu-woh keeps such glosses in notes. **Proper names keep their kana on first use**, as the translation brief requires: Tsukihi, Izanagi, Izanami, and the six instrument names. **Technical terms do not**; their originals go to the notes and the glossary. Three reasons: the library page already shows the Japanese line and the transliteration beside the English; 28 kana glosses made the English hard to read; and this matches the Japanese sibling. New entry: `originals-in-line-convention-ofudesaki-woh` (direct). The 26 affected entries had their wording revised to match.

**Kami ruling.** 'the kami', lower case, never 'God'. This extends the standing oomoto-shinyu-woh ruling and matches kojiki-woh. The romanizations Izanagi and Izanami are shared with kojiki-woh. The Kojiki etymological glosses ('He Who Invites' / 'She Who Invites') are **not** used here: the Ofudesaki treats the names as kami names Tsukihi gave the fish and the serpent (6:51), and it does not explain them. This answers the cross-reference note left in kojiki-woh's `izanagi-theonym-kojiki-woh`.

## Other question resolutions (one line each)

- 6:71 しんちづ, 6:105 いしやくするり, 6:115 一れは, 6:119 はかこ, 6:38 かしこねへ: printed forms kept in `text`; the intended word is translated; each is explained in its note. 6:105, 6:119 and the name Kashikone are confirmed by the commentary (`printed-orthography-kept-ofudesaki-woh`).
- 6:31 いと: left unrendered, as the commentary has no equivalent (`izanagi-izanami-ito-ofudesaki-woh`). **Philological flag:** its meaning is still unknown, and a specialist reading would be welcome. This does not block the chapter.
- 6:5 上たる: 'those above'; the genitive is kept (`wakeru-sort-out-ofudesaki-woh`).
- 6:14: the draft is confirmed.
- 6:17: subject 'you' (`michi-path-honmichi-ofudesaki-woh`).
- 6:45 たいない: 'bodies' at 6:45, 'womb' at 6:49 and 6:131, as in the commentary (`tainai-body-womb-ofudesaki-woh`).
- 6:48 五分: 'five bu'; about 1.5 cm given in the note.
- 6:62: 'where it is red and bright' (`akai-red-bright-ofudesaki-woh`).
- 6:101 さとり: 'inference', confirmed by the commentary (p. 159).
- 6:106: 'the breath and the hand dance', confirmed.
- Doctrinal renderings: Tsukihi, the Parent, protection, the Service / the Joyous Service, saving, dust, high mountains, great shrines, repayment, brush-tip writing, 一れつ split, 心 = mind / むね = heart. All ratified as drafted, with the reasons for rejecting the alternatives added to each entry's rationale.
- 6:56 あまくだり: 'descended from heaven', ratified as the standard sense of the classical verb.
- Headings on 6:1 and 6:55: kept as `headingBefore`; the notes now carry the calendar ruling.
- Translit convention: ratified unchanged.

## Speculative entries requiring sign-off

### `woh-reading-origin-account-as-memory-ofudesaki-woh`

**Source:** OFUDE-6:31–56 (apparatus only; no effect on any English line)
**WoH choice:** One labelled paragraph at the end of the 6:56 note: "Wheel of Heaven reading (speculative; not part of the translation; awaiting human sign-off)". It reads Part 6's account (humans begun deliberately, after a consultation, by a maker who later comes down to make it known) as a late, mythologised memory of the making of humans that the canon narrates.
**Why speculative:** The Ofudesaki does not say this, and Tenrikyō does not teach it. The dictated canon (TBWTT; Yahweh's paragraphs in ETTMTTP ch. 2, per ADR 0018) never mentions Tenrikyō. Linking them is therefore an interpretive synthesis beyond any single source. It is not `framework`, because the canon does not make the link.
**Recommendation:** Ship as a labelled, removable paragraph. This mirrors kojiki-woh's `woh-reading-drifting-land-and-high-heaven-kojiki-woh` at KOJ-1:5. If declined, delete the last paragraph of the 6:56 note and remove this id from 6:56's `glossaryRefs`; nothing else depends on it.

The structural comparisons are **not** speculative. They are committed as `woh-reading-deliberate-making-of-humans-ofudesaki-woh` (inferred), in three labelled paragraphs:
- 6:32: a world first covered by water (TBWTT 2:12–14).
- 6:39: talk before the making of humans (TBWTT 2:26–27).
- 6:56: makers who come down to make things known (TBWTT 2:5, TBWTT 1).

Each paragraph states the difference as well as the resemblance. Statements of what the canon says are cited as the canon's own claims.

---

## Unresolved editorial questions

_None._ All 35 are resolved. Two rulings are flagged for confirmation at sign-off, not escalated:
1. **Calendar:** lunar, about January 1875. The alternative is to treat the printed month as Gregorian December 1874.
2. **Commentary witness:** the 1937 revised edition stands in for the undigitised 1928 vol. 3. If the founder wants the 1928 text itself, it is held at Niigata Prefectural Library.

---

## Glossary changes for review

### Central glossary

No edits (per brief). Proposals for a later round:
- **Proposed:** `kami-neutral-japanese` (inferred). The 神 = 'the kami' ruling now governs three books (oomoto-shinyu-woh, kojiki-woh, ofudesaki-woh) and qualifies as a cross-corpus convention.
- **Proposed:** `izanagi-izanami-romanization` (direct). Shared romanization across kojiki-woh and ofudesaki-woh; glosses stay book-specific.
- **Proposed:** `hepburn-romanization-japanese` (direct). Promote the shared Japanese romanization convention.

### Per-translation overlay (0.1.0 → 1.0.0)

Version bumped to 1.0.0, as several existing entries were modified.

- Ratified unchanged in substance, with rationale extended: 37 Translator entries. All now have status `ratified-by-editor 2026-11-29`.
- Modified:
  - `part-and-dated-headings-ofudesaki-woh` (calendar ruled lunar)
  - `printed-orthography-kept-ofudesaki-woh` (commentary confirmations; no in-line marks)
  - `michi-path-honmichi-ofudesaki-woh` (6:17 subject)
  - `instrument-names-ofudesaki-woh` (commentary functions; Kojiki and Buddhist name correspondences)
  - `daijingu-6-52-ofudesaki-woh` (Tenshōkō ruling; no kana in line)
  - 26 entries whose first-use kana moved from the line to notes: kami-neutral, oya-parent, moto-hajimari, dogu, shugo, tsutome, yoki, ninju, tasuke, hokori, takayama, taisha, yashiro/yashiki, kayashi, zannen/rippuku, juyo, ichiretsu, primordial-ocean, daijingu, amakudari, michi, fudesaki, iki-teodori, kashimono, seijin, satori.
- Added:
  - `originals-in-line-convention-ofudesaki-woh` (claim_type: `direct`)
  - `shakugi-commentary-reference-ofudesaki-woh` (claim_type: `direct`)
  - `wakeru-sort-out-ofudesaki-woh` (claim_type: `inferred`)
  - `aki-harvest-ofudesaki-woh` (claim_type: `inferred`)
  - `kataude-right-arm-ofudesaki-woh` (claim_type: `inferred`)
  - `sodan-danjiai-consultation-ofudesaki-woh` (claim_type: `inferred`)
  - `counts-and-measures-ofudesaki-woh` (claim_type: `direct`)
  - `akai-red-bright-ofudesaki-woh` (claim_type: `inferred`)
  - `woh-reading-deliberate-making-of-humans-ofudesaki-woh` (claim_type: `inferred`)
  - `woh-reading-origin-account-as-memory-ofudesaki-woh` (claim_type: `speculative`, proposed, awaiting sign-off)

## Authorized English edits (each backed by a glossary entry)

| Verse | Draft | Now | Entry |
|---|---|---|---|
| 6:5 | …are divided | …are sorted out | wakeru-sort-out |
| 6:6 | The dividing of this fire and water | The sorting out of this fire and water | wakeru-sort-out |
| 6:13 | with autumn as the signal | with harvest time as the signal | aki-harvest |
| 6:17 | the main road will come forth | you will come out onto the main road | michi-path-honmichi |
| 6:21 | if three are one arm / …withdraw together | as for the three who are a right arm / …withdraw from them together | kataude-right-arm |
| 6:39 | the kami's deliberation | the kami's consultation | sodan-danjiai-consultation |
| 6:46 | nine hundred million, ninety thousand and nine thousand, / and nine hundred and ninety-nine | nine hundred million and ninety-nine thousand, / nine hundred and ninety-nine | counts-and-measures |
| 6:52 | Grand Shrine (大しんくゝ, daijingū) of Tenshōkō | Grand Shrine of Tenshōkō | daijingu-6-52 |
| 6:62 | into a bright place | where it is red and bright | akai-red-bright |
| 6:84 | Drawing all of them together, I conferred | Drawing all of them to me, I conferred with them | sodan-danjiai-consultation |
| 28 further lines (and within 6:5, 6:6, 6:17, 6:21, 6:52) | technical-term kana glosses | removed | originals-in-line-convention |

## Lens audit

No Wheel of Heaven vocabulary appears in any English line. 'Elohim', 'makers', 'creators', 'council', 'scientists' and similar terms occur only inside notes labelled as comparisons. The one identification is the labelled speculative paragraph at 6:56. The notes state Tenrikyō's reading first, report the commentary as Tenrikyō's teaching (direct claims about the commentary), label Kojiki name correspondences inferred, and preserve differences from the canon.

## Files

- `ofudesaki-woh/chapter-6.json` (editor-review, 1.0.0-rc1)
- `ofudesaki-woh/_translation-glossary.json` (1.0.0)
- `ofudesaki-woh/_meta.json`
- `ofudesaki-woh/chapter-6-editor-report.md` (this file)
- Edit scripts (not authoritative): `…/scratchpad/library-round/ed-ofudesaki-scripts/` (`edit_chapter.py`, `edit_overlay.py`, plus the draft backups). The Translator's build scripts in `…/scratchpad/ofude/` are now out of date and must not be re-run over the edited files.
