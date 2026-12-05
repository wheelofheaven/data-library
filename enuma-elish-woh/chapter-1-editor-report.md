# Chapter 1 Editor Report — Enūma eliš Tablet I:1–162

Editor pass, 2026-12-05 (claude-opus-5-5 as woh-editor). Book `enuma-elish-woh`, 162 lines, 82 editorial questions.
Framing: core ADR 0021 (independent inquiry). Lens notes give framework propositions as revisable hypotheses, and accuracy comes before the lens.

## Status

- `translation.status`: `draft` → `editor-review`
- `translation.version`: `1.0.0-draft` → `1.0.0-rc1`
- `translation.overlayGlossaryVersion`: `1.0.1` → `1.1.0`
- `translation.glossaryVersion`: `6.4.1`, unchanged; the central glossary was not edited (see the proposals below)
- `editorial_questions[]`: 82 → 0
- `notes.official`: written on 160 of 162 lines. I:20 and I:127 have no lexical point and no witness note.
- English changed on 25 lines, each governed by an overlay entry (list below)
- No `translit`, `cuneiform`, `fills` or `witness_primary` field was changed (checked by script). In `textual_note`, only the stale references to "the editorial question" were removed. `source-akk-1.json` was not touched.
- Segment `i-marduk` relabelled in `chapter-1.json`; the immutable source file keeps the old label (see Escalation 1).

`textual_note` is not rendered by the reader, so each note ends with a *Witnesses.* paragraph that repeats it, as in the pilot. The sentence "Copy text … (NB): no Neo-Assyrian witness …" is kept only at the first line of each Neo-Babylonian run: I:27 (Kiš), I:107 (Kiš) and I:115 (BM 66885).

---

## Speculative entries requiring sign-off

None added. Tablet I has no speculative reading.

The one speculative entry in the overlay is unchanged, still apparatus-only and already signed off: `vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish`, at VI:33.

**For the founder:** under ADR 0021 that entry's wording ("the great gods of Mesopotamia are the Elohim (framework claim woh-claim-0002)") states the framework identity as fact. It should be re-voiced as a hypothesis under test at the book's next revision. This pass did not touch the entry, because it was outside the brief.

One labelled **Wheel of Heaven note** was added, governed by the central Anunnaki entry and making no new claim:
- **I:156 (Anuk[…]).** The note gives the Anunnaki–Elohim identification as the project's working hypothesis under test (woh-claim-0002; it points to the VI:20 note) and says the line does not state it.
- The note is written to the ADR 0021 framing, not in the direct voice of the VI:20 note. Under ADR 0021 the VI:20 note should be re-voiced the same way. I did not change it, because it was outside the brief.

---

## Escalations (decisions that need the founder)

### 1. `ENUM-WOH-I:81`, `I:82`: AN.ŠAR₂ in Marduk's place (blocker 3)

**Source:** VAT 9677 (KAR 117) rev. 3–4: *ib-ba-ni* AN.ŠAR₂, "Anshar was created".
**Decision taken:** the line is rendered as written, **"Anshar"**, by the book's name rule (the same writing as I:12).
- The notes at I:81 and I:78 explain the substitution. The Assyrian recension puts its chief god in Marduk's place. AN.ŠAR₂ writes Anshar and, in Neo-Assyrian usage, also Aššur, whom Assyrian theology identified with Anshar. Lahmu and Lahamu replace Ea and Damkina as his parents (I:78, 83–84, 89).
- The note also tells the reader that Anshar is therefore born twice (I:12 and I:81), and that the pun on Marduk's name survives at I:101–102.
- Governed by the new overlay entry `assyrian-recension-anshar-and-lahmu-enuma-elish` (direct).

**Precedent check:** none exists.
- Chapters 4–6 use Nineveh and Borsippa copies for Tablets IV–V, where the hero is written {d}AMAR.UTU.
- The only Aššur copy text in the pilot is KAR 164 (VI). It never preserves the hero's name: VI:1 opens with two unread signs, and LUGAL "the king" stands for him at VI:20.
- So the instruction "render as written, explain, escalate" applies.

**Options considered:**
- (A) "Anshar", as written. This is the decision taken.
- (B) "Ashur" (Langdon 1923 "Ašur"). This would decide the identification in the English itself.
- (C) "Anshar (Ashur)". This adds an apposition the tablet does not have.

**Why escalating:** A and B are both defensible readings of the same signs. The choice decides how a reader of a "Babylonian" epic first meets its hero, and it sets precedent for every Aššur copy text in Tablets II–VII.

**Segment label, proposed and applied in chapter-1.json:**
- Applied: **"The birth and splendour of Anshar (Marduk in the Babylonian copies)"**.
- Alternatives: "The birth and splendour of the new god: Anshar on the Aššur copies, Marduk in the Babylonian", or, if B is ruled, "The birth and splendour of Ashur (Marduk in the Babylonian copies)".
- `source-akk-1.json` is immutable and still has "The birth and splendour of Marduk". The orchestrator should decide whether the source label is regenerated or the two are allowed to differ.

### 2. `ENUM-WOH-I:162`: IM.TUK (blocker 2) — resolved after review (see Post-review changes)

**Source:**
- The copy text 81-7-27,80 rev. 26′ keeps only *ma-ag-ša₂-⸢ra⸣*.
- Fills: K.3938 has IM.TUK *ina* ⸢kit⸣-; BM 93015 has IM.TUK *kit-mu-ru ma-ag-ša₂-ru* ⸢liš⸣-.

**Decision taken:** the English is "[…] strength(?) […]!”". Only the copy text's *magšaru* is translated, marked (?) because its case and role are not secure. The fills are not translated.

**Options considered:**
- (A) IM.TUK as a logogram for *gašru* or *nāʾidu*, "the mighty one". This is King 1902's "Whoso is exalted in the battle, let him [display (his) might]".
- (B) The same two signs read syllabically, *im-tuk* "your venom" (*imtu*), giving "your venom, in its accumulation (*kitmuru*), [shall …] the mighty one".
- (C) "[…]" only.

**Why escalating:** A and B give different sentences, and the choice is a sign-reading question, not a lexical one. I lean to B on the sense of Tiamat's monsters, but I cannot secure it from the public-domain witnesses and aids. This needs a specialist check or a founder ruling.
- If B is ruled, the English becomes "[Your venom], [in its accumulation], the mighty one(?) [let it] […]!”".
- *Rabbib* stays lost on every witness read.

### 3. `ENUM-WOH-I:66`: Mummu's fate (blocker 1, the doubtful one)

**Decision taken:** "Mummu, in his lap(?), sleepless(?) […]."
- *Ut-la-tuš* is read as *utlu* "lap" + *-uš*; *da-la-biš* as an adverb from *dalāpu*.
- The verb is lost except for ⸢ku⸣-.
- Langdon 1923's "whose manly parts frightfully he severed" depends on a lost verb of cutting, so it is given in the note only.

**Why escalating:** the line on the signs is secure, but the analysis of both words is not. The founder should know that the English no longer reports a mutilation the tablet does not show.

### 4. `ENUM-WOH-I:10`: *šu-ta-pu-u₂-šu-nu iz-zak-ru*

**Decision taken:** "were brought forth(?); they were named".
- This reads a Št form of *wapû* + *šunu* "they", keeping the parallel copies' sense.
- The alternative, *šutāpû* "partner" ("their partners were named"), fits the spelling as well and is given in the note.

**Why escalating:** two analyses fit the signs equally well, and the Editor chose by the parallels.

### 5. `ENUM-WOH-I:6`: *gipāru* "reed-bed" (inferred entry)

**Decision taken:** "no [reed-bed] had been knotted together".
- The phrase takes *kiṣṣurū* "knotted" literally; King 1902 has "no field was formed".
- Entry `gipar-u-reed-bed-and-sacred-residence-enuma-elish` is **inferred**: the sense is defensible from the pairing with *ṣuṣû* and from the verb, but it is not consensus.
- At I:77 the same word is kept untranslated, "his gipāru", because "chamber" already renders *kummu* at I:75.

**Why escalating:** this is the only new inferred entry. It changes a well-known line ("no field was formed").

### 6. Cruxes kept untranslated in the English (for awareness)

Entry: `tablet-i-cruxes-kept-untranslated-enuma-elish`.
- "kiš(?)" (I:22)
- "their ibbūtu(?)" (I:27). This is the copy text's word where other copies have *ipšētu* "deeds".
- "Māri-iaʾūtu, Māri-iaʾūtu!" (I:101). This is the Marduk pun; the Aššur spelling also allows "my son, mine".
- "i dulli(?)" (I:109)
- "the karru(?)" (I:152)
- "[mummu] Tiamat" (I:4), under its own entry. King 1902's "chaos" is no longer supported.

**Why escalating:** together these words make the English look rough in places. That is the deliberate consequence of keeping the copy text's words visible, which follows the pilot's kuppu(?) and šūrišam(?).

---

## Blockers from the brief

1. **I:11, 26, 54, 66: decided on the signs.** All four are governed by the new overlay entry `tablet-i-readings-on-the-copy-text-enuma-elish` (direct). The same entry also covers I:10, 61, 121 and 124. Each note gives King's or Langdon's rendering and the reason it is not used.

   | Line | English | Why King/Langdon is not used |
   |---|---|---|
   | I:11 | "Until they had grown up and become tall" | *rabû* and *šiāḫu* (CAD Š/2) are verbs of growing up and growing tall. King's "Ages increased" came from a damaged Nineveh copy. |
   | I:26 | "[and Tiamat] [was silent] […] them" | *šuqammumu* (CAD Š/3) is a verb of silence; King's "roared" does not fit it. |
   | I:54 | "He sat on his knees, kissing him." | KAR 117 has the whole line. King's "His knees [became weak (?)] …" was a restoration on a damaged line. |
   | I:66 | See Escalation 3. | |

2. **I:162: decided and escalated** (Escalation 2).

3. **AN.ŠAR₂: rendered as written, explained and escalated** (Escalation 1). The segment label was adjusted.

4. **Low-confidence lines.** Doubtful values and senses are marked (?) in the English.
   - The (?) mark is now part of the overlay fill-notation entry (1.1.0).
   - Newly marked words: I:22 "guardian(?)", I:28 "indulgent(?)", I:31 "minister(?)", I:60 "scheme(?)", I:87 "[his form](?)", I:92 "in all(?)", I:98 "everything(?)", I:100 "height(?)", I:125 "god(?)", I:138 "godlike(?)", I:141 "Lahamu(?)", I:148 "Qingu(?)", I:162 "strength(?)".
   - Lines with no secured value stay "[…]": I:107, 119, 129, 136, 142 and 151.
   - The draft's (?) marks at I:2, 10, 24, 57, 66, 88, 109, 110, 143 and 152 are kept or added.

---

## English changes (25 lines, each governed by a glossary entry)

| Line | Was | Now | Entry |
|---|---|---|---|
| I:4 | [chaos], Tiamat | [mummu] Tiamat | mummu |
| I:6 | no [field] had been formed | no [reed-bed] had been knotted together | gipāru (inferred) |
| I:10 | were brought forth; they were called by name | were brought forth(?); they were named | readings on the copy text |
| I:22 | their guardian | their guardian(?) | cruxes; fill notation |
| I:23 | the belly of Tiamat | the mind of Tiamat | body (karšu context rule) |
| I:24 | […] [in disorder(?)] within Andurunna | […] within Andurunna(?) | names; fill notation |
| I:27 | their conduct(?) | their ibbūtu(?) | cruxes |
| I:28 | [she was indulgent to them] | [she was indulgent(?) to them] | fill notation |
| I:31 | minister | minister(?) | Mummu; fill notation |
| I:36 | [he speaks to him] | [he speaks] | masculine suffix |
| I:44 | [into the belly] | [into the mind] | body (karšu context rule) |
| I:60 | the scheme | the scheme(?) | fill notation |
| I:77 | his chamber | his gipāru | gipāru |
| I:87 | [his form] | [his form](?) | new-god vocabulary; fill notation |
| I:92 | in all | in all(?) | fill notation |
| I:98 | everything | everything(?) | fill notation |
| I:100 | in height | in height(?) | new-god vocabulary |
| I:124 | to the tempest | to the wind | readings on the copy text (*zaqīqu*, CAD Z) |
| I:125 | the god | the god(?) | fill notation |
| I:138 | godlike | godlike(?) | fill notation |
| I:141 | Lahamu | Lahamu(?) | host; names |
| I:148 | Qingu | Qingu(?) | Qingu |
| I:156 | May your […] […] over all of them | […] your […] over all of them | fill notation: "May" is King's, not on the copy |
| I:158 | [let] the [utterance] | [let the utterance] | fill notation (bracket tidy) |
| I:162 | strength | strength(?) | cruxes |

---

## Resolution of the 82 editorial questions

| # | Line | Decision |
|---|---|---|
| 1 | I:2 at-na-tu | "the earth(?)" kept. The sense rests on the pairing with *šamāmū*, and the spelling is unsecured. Note only. |
| 2 | I:3 Apsû article | The god takes no article; the place takes "the Apsû". Rule added to the apsu entry. |
| 3 | I:4 mummu | Untranslated "[mummu]". New entry `mummu-…`. |
| 4 | I:5 mû | "[waters]" / "the waters" kept. The note covers the fresh/salt mingling. No entry (standard sense). |
| 5 | I:6, 77 gipāru | "[reed-bed] … knotted together" / "his gipāru". New entry (inferred). Escalation 5. |
| 6 | I:10 šutāpû | "brought forth(?); they were named". Readings entry; Escalation 4. |
| 7 | I:10 Lahmu/Lahamu | "Lahmu", "Lahamu" throughout, I:141 included. Names entry extended. |
| 8 | I:11 | Copy-text reading. Readings entry. |
| 9 | I:16 Nudimmud/Ea | Kept as written; the identity is in the note. Central triad entry. |
| 10 | I:22 kiš, ištabla | Kept visible with (?). Cruxes entry. |
| 11 | I:23 karšu | "the mind". Context rule in the body entry. |
| 12 | I:24 Andurunna | "Andurunna(?)". The fill *šuʾāru* (one sign unread) is not translated. Names entry. |
| 13 | I:25 | As on the fill: the Apsû is a place. Note. |
| 14 | I:26 | "[was silent]". Readings entry. |
| 15 | I:27 ib-bu-ta | Untranslated crux "ibbūtu(?)". Cruxes entry. |
| 16 | I:28 igammela | "[she was indulgent(?) to them]". Fill notation. |
| 17 | I:30 Mummu (name) | "Mummu" throughout; "[his] Mu[mmu]" at I:48. Mummu entry. |
| 18 | I:30 partial | "[…]mu". Partial-name convention. |
| 19 | I:31 sukkallu | "minister" kept, (?) on this line. Mummu entry. |
| 20 | I:36 ellitu, izakkaršu | "the pure one … [he speaks]"; the suffix is in the note. Masculine-suffix entry. |
| 21 | I:44 karšu | "[into the mind]". Body entry. |
| 22 | I:48 lā māgiru | "unfavourable" kept. Note. |
| 23 | I:49 alkassu | "its way" kept (singular suffix). Note. |
| 24 | I:54 | Copy-text reading. Readings entry. |
| 25 | I:56 partial words | Policy as drafted: the stem is translated when only an ending is lost, and "[…]" is used when a lexical sign is lost. Follows the VI:18–34 precedent. |
| 26 | I:57 id-mu-nim-ma | "heard(?)". Note. |
| 27 | I:60 mekû | "the scheme(?)". Fill notation. |
| 28 | I:61 uṣurtu | "the design of the whole" (as at I:79, V:5). Readings entry. |
| 29 | I:64 ṭubkit- | Left as a gap. Note. |
| 30 | I:66 | Copy-text reading with (?). Escalation 3. |
| 31 | I:67 riksu | "his bands" kept. The Tablet V "bonds" entry is not extended (different context). Note. |
| 32 | I:68, 103 melammu | "splendour". New-god vocabulary entry; central entry proposed. |
| 33 | I:76 naming | "[…] it Apsû, and they assigned the shrines". Plural kept, with the singular option in the note. |
| 34 | I:78 | "[…]mu, his wife". Assyrian-recension entry. |
| 35 | I:79 | "[In] […] of destinies, the shrine of designs"; *kiṣṣu* is not restored. Central nam entry. |
| 36 | I:80 ⸢x⸣.ME | "[…] of the gods". The apkal entry is not applied because the first sign is unread. |
| 37 | I:81 AN.ŠAR₂ | "Anshar", with the note. Escalation 1. |
| 38 | I:85 ṣirrit | "the breasts of […]" (a homograph of the lead-rope at I:72). New-god vocabulary entry. |
| 39 | I:87 nabnītu | "[his form](?)". New-god vocabulary entry. |
| 40 | I:88 | "Virile(?) … a leader(?)". New-god vocabulary entry. |
| 41 | I:91 DINGIR = ilūtu | "a double godhead". New-god vocabulary entry; central diĝir addendum proposed. |
| 42 | I:92 | "surpassing in all(?) […]". |
| 43 | I:96 {d}GIŠ.BAR | "Girra". Names entry. |
| 44 | I:98 | "survey everything(?)". |
| 45 | I:100 ilittu | "in height(?)", with "at birth" in the note. New-god vocabulary entry. |
| 46 | I:101 | "Māri-iaʾūtu" untranslated; the pun is in the note. Cruxes entry. |
| 47 | I:102 {d}UTU-šu | "Shamash" kept; the sun-pun is in the note. Names entry. |
| 48 | I:103 [x]-⸢biš⸣ | "[…]"; King's *labiš* is in the note. |
| 49 | I:105 | "the four winds" (central undivinised-wind rule, proposed appliesTo); "A[…]" not restored. |
| 50 | I:106 | "[…] not to see her, […]". |
| 51 | I:107, 129, 136, 142 | "[…]", with the composite readings in the notes. |
| 52 | I:109 | "i dulli(?)". The central dullu entry is not applied. Cruxes entry. |
| 53 | I:110 | "weeping(?)". |
| 54 | I:112 turṣa | Not in the English. Cruxes entry. |
| 55 | I:115 | "[…] of […]"; King's "fear" is in the note. |
| 56 | I:119 | "[…]". |
| 57 | I:121 | "shrunken are (our) eyes". Readings entry. |
| 58 | I:124 zaqīqu | "to the wind". Readings entry. |
| 59 | I:125 | "the word, the god(?)". |
| 60 | I:128 | "[for the gods]"; the placement is in the note. |
| 61 | I:132 puḫru | "host" for Tiamat's side, "assembly" for the gods. Host entry. |
| 62 | I:133 Ummu-Hubur | "Ummu-Hubur" (names rule); *kal*/*qat* gives the same word. |
| 63 | I:138 | "godlike(?)". |
| 64 | I:140 | "May their bodies […]". |
| 65 | I:141–146 creatures | As preserved; no monster is restored. Host entry. |
| 66 | I:143 | "the fish-man(?)". Host entry. |
| 67 | I:145 | "Mighty […], they […]". |
| 68 | I:146 eš-ret | "ten", with "eleven" in the note. Host entry. |
| 69 | I:148 {d}kin-ga | "Qingu(?)". Qingu entry. |
| 70 | I:149 | "to go at the front, before […]". |
| 71 | I:151 | "[…]". |
| 72 | I:152 karru | "the karru(?)". Cruxes entry. |
| 73 | I:153 | "[in the assembly of the gods]". Host entry. |
| 74 | I:154 | As drafted. |
| 75 | I:155 | "you are unique!". |
| 76 | I:156 | "the Anuk[…]"; King's "May" is dropped. Labelled WoH note (ADR 0021). |
| 77 | I:157 | "the tablet […]". The nam entry is not applied. |
| 78 | I:158 | "your command shall not […]; [let the utterance] […] [be firm]". |
| 79 | I:159 | "[Qingu]" from the fills. Qingu entry. |
| 80 | I:160 | "among [the gods] […]"; the fill's partial words are not translated. |
| 81 | I:161 | "Girra"; BIL.GI (Gibil) is in the note. Names entry. |
| 82 | I:162 | Escalation 2. |

---

## Glossary changes for review

### Central glossary (not edited)

Proposals are in `work/central-glossary-proposals-I.json`, with full entries and reasons. The suggested version is 6.4.1 → 6.5.0.

- **Add:** `melammu-radiant-aura-akkadian-cross-corpus` (claim_type: `direct`; "splendour"; I:68, 103).
- **Modify** (rationale addendum only): `marduk-babylonian-chief-god-amar-utu-merodach-cross-corpus`. The entry does not apply where an Aššur copy puts AN.ŠAR₂ in Marduk's place.
- **Modify** (appliesTo + addendum):
  - `shutu-cardinal-winds-…`: I:105
  - `digir-sumerian-divine-lexeme-cross-corpus`: 19 lines, plus DINGIR = *ilūtu* at I:91
  - `anunnaki-igigi-…`: I:156, partial name. This also re-flags open check 3 of the pilot and recommends re-voicing the entry under ADR 0021.
- **Modify** (appliesTo only):
  - `tiamat-…`: I:4, 22, 23, 26
  - `an-enlil-nudimmud-…`: I:14–17
  - `nam-…`: I:8, 79
  - `lacuna-bracket-convention-…`: 154 lines
  - `dingir-prefix-prose-drop-convention`: 20 lines
  - `sumerian-proper-name-transliteration-convention`: 11 lines

### Per-translation overlay (`_translation-glossary.json`, 1.0.1 → 1.1.0)

The overlay now has 29 entries: 23 direct, 5 inferred, 1 speculative.

**Added (6):**
- `tablet-i-readings-on-the-copy-text-enuma-elish` (claim_type: `direct`): I:10, 11, 26, 54, 61, 66, 121, 124
- `mummu-epithet-of-tiamat-and-mummu-the-minister-enuma-elish` (claim_type: `direct`)
- `gipar-u-reed-bed-and-sacred-residence-enuma-elish` (claim_type: `inferred`)
- `assyrian-recension-anshar-and-lahmu-enuma-elish` (claim_type: `direct`)
- `tablet-i-cruxes-kept-untranslated-enuma-elish` (claim_type: `direct`)
- `birth-of-the-new-god-vocabulary-tablet-i-enuma-elish` (claim_type: `direct`). It also governs *melammu* until central promotion.

**Extended (8).** Each gained a Tablet I clause in wohChoice and rationale, plus appliesTo. No signed-off IV–VI rendering changed.
- `fill-notation-witness-filtered-enuma-elish`: the (?) mark
- `divine-and-temple-names-akkadian-romanisation-enuma-elish`: Lahmu, Lahamu, Kishar, Andurunna(?), Girra, Ummu-Hubur, Shamash at I:102, Anshar for AN.ŠAR₂ at I:81–82
- `apsu-akkadian-form-not-sumerian-abzu-enuma-elish`: the god takes no article
- `body-of-tiamat-anatomical-vocabulary-enuma-elish`: *karšu* "mind" in the idiom
- `host-of-tiamat-enuma-elish`: *puḫru* host/assembly; the creatures as preserved
- `qingu-kingu-name-enuma-elish`: I:148, 159
- `battle-weapons-and-bonds-enuma-elish`: I:69, 72, 73
- `masculine-suffix-for-tiamat-and-laatu-swallow-iv-96-98-enuma-elish`: I:36

**Version number:** the brief asked for 1.1.0. The extensions only add clauses for new lines and change no existing rendering, so they are treated as additions (minor), not modifications (major).

---

## Open items (no decision needed now)

1. `_meta.json` does not list chapter-1 yet. `chapterCount`, `lineCount`, `subtitles` and `descriptions` still describe the IV–VI pilot. The orchestrator should update them when the chapter ships.
2. `translation.translatorNote` still says the cuneiform is null. It was back-rendered before this pass, and the editorNote records that.
3. As in the pilot, many sign values on the copy text follow Langdon 1923 or Luckenbill 1921 (see the source `method`). A higher-resolution, sign-by-sign reading of KAR 117, 118, 162, 163 and 314 remains the method's stated limit. That reading would settle I:10, 22, 27, 66, 141 and 162.
4. I:128: the place of the K.8524 and BM 66885 AN signs relative to the three KAR 163 signs is not fixed (see the note).

---

## Founder decisions

**Ruled 2026-12-05 and applied.** (A) Option 2, 'Ashur', was applied exactly as written below: I:81–82 English, the segment label, the I:81 note, and the overlay assyrian-recension and names entries (overlay 1.1.1 → 1.1.2). (B) The VI:20 and VI:33 texts were applied in `chapter-6.json` (1.0.0 → 1.0.1, still `stable`, with revisionNote "2026-12-05: VI:20 and VI:33 notes re-voiced under core ADR 0021 (founder ruling)"), and the VI:33 speculative entry's wohChoice and rationale were re-voiced; its claim_type stays speculative. Nothing else in chapter-6 changed. Both rulings are recorded in `chapter-1.json` `translation.humanRuling`. Chapter 1 stays `awaiting-human`.

The texts below were drafted before the ruling and are kept for the record.

### A. Anshar or Ashur at I:81–82, with the segment label — RULED: Ashur (applied)

The current state is **"Anshar"**. The Reviewer recommends **"Ashur"**. In either case "Anshar" stays at I:12, 15 and 19, where the primordial god is meant.

**Option 1: keep "Anshar"** (the current text, already applied)
- I:81 English: `[in the midst] of the Apsû Anshar was created,`
- I:82 English: `[…] the pure Apsû Anshar was created.`
- Segment `i-marduk` label: `The birth and splendour of Anshar (Marduk in the Babylonian copies)`
- I:81 note: the current note. It says both readings rest on the same signs, and that "read literally, the English shows Anshar born a second time".

**Option 2: "Ashur"** (Reviewer's recommendation)
- I:81 English: `[in the midst] of the Apsû Ashur was created,`
- I:82 English: `[…] the pure Apsû Ashur was created.`
- Segment `i-marduk` label: `The birth and splendour of Ashur (Marduk in the Babylonian copies)`
- I:81 note, replacing its second and third sentences from "The signs AN.ŠAR₂ are the same as Anshar's name …" through "… renders 'Ašur' at this line.":
  > AN.ŠAR₂ is written with the same signs as Anshar's name at I:12. In Sargonid-period Aššur and Nineveh texts it is the ordinary spelling of Aššur, the god of Assyria, and Assyrian theology identified the two gods. In this slot, on a seventh-century Aššur tablet, 'Ashur' is the reading an Assyrian scribe would give, so the English has 'Ashur'. Langdon 1923 renders 'Ašur' here too.
- Second paragraph, replace "The recension gives Aššur the genealogy of Anshar; read literally, the English shows Anshar born a second time." with:
  > The recension gives Aššur the genealogy of Anshar.
- Overlay `assyrian-recension-anshar-and-lahmu-enuma-elish`:
  - wohChoice: change "'Anshar' at I:81–82 under the names rule, pending …" to "'Ashur' at I:81–82 (AN.ŠAR₂ read as the Sargonid spelling of Aššur; 'Anshar' kept at I:12, 15, 19)".
  - Rationale: change "The English keeps 'Anshar' … until the founder rules" to "The founder ruled 'Ashur' (date)".
  - Names entry: add "Ashur for AN.ŠAR₂ in Marduk's place (I:81–82)".
  - Version: overlay 1.1.2.
- The immutable `source-akk-1.json` keeps "The birth and splendour of Marduk" under either option. The difference is recorded in the chapter.

### B. Re-voicing the signed-off VI:20 note and the VI:33 note and entry (ADR 0021) — RULED: apply (applied)

These are the Reviewer's proposed texts, unchanged. `chapter-6.json` and the overlay VI:33 entry have not been edited.

**VI:20 note, replacing the current "Wheel of Heaven note" paragraph:**
> **Wheel of Heaven note** (interpretive; not part of the translation). The project investigates the hypothesis that the Anunnaki of Mesopotamian tradition preserve a memory of a human-like parent civilization, the one the Raëlian Messages call the Elohim (working hypothesis, framework claim woh-claim-0002). The line does not state this. It shows a council of gods judging one of their own, and the English keeps the Babylonian name.

**VI:33 note, replacing the current labelled reading paragraph.** The entry `vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish` should match it in its wohChoice and rationale.
> **Wheel of Heaven reading** (speculative; not part of the translation). Under the hypothesis noted at VI:20, the project asks whether this passage preserves a memory of humankind being made by such a civilization. The Messages report the makers creating "a man like ourselves, artificially" (TBWTT-2:25), in their image (TBWTT-2:26–27), and "scientifically" (ETTMTTP-3:218). The comparison is an analogy, not independent support. The motif of gods making humans from divine substance to bear the gods' toil is shared within Mesopotamian tradition (Atra-ḫasīs I, Enki and Ninmaḫ), which accounts for it without any outside event. The differences are basic: in the Messages no maker is killed and the motive is not relief from toil (VI:8, 36). The tablet names only blood, and its verb of making is lost. This reading supplies neither.

**VI:33 entry rationale:** replace "with the identity of the Anunnaki and the Elohim taken from the project's framework" with "under the working hypothesis woh-claim-0002". The claim_type stays `speculative`. The central Anunnaki entry needs the same re-voicing (pilot open check 3).

---

## Post-review changes (2026-12-05)

Reviewer verdict: **approve with changes** (`chapter-1-reviewer-report.md`). Lines: 156 approve, 4 revise, 2 flag-for-human. Lens-leakage flags: 0. Everything below has been applied except the two founder decisions above.

**Status:**
- `translation.status`: `editor-review` → `awaiting-human`
- `translation.version`: `1.0.0-rc1` → `1.0.0`
- `reviewer` / `reviewedAt` set to claude-opus-5-5, 2026-12-05
- `reviewerReport` filled in; each verdict now records what was applied

**Lines:**
- **I:162 (revise):**
  - English is now `[Your venom], [massed], [let it] […] the mighty one(?)!”`. IM.TUK is read *im-tuk* "your venom", the critical editions' reading. The copy text's accusative *magšara* makes "the mighty one" the object.
  - [massed] is from BM 93015 *kit-mu-ru*; K.3938's *ina kit-* is named in the note.
  - Note and `textual_note` were rewritten. *im-tuk* is recorded as an open check for the next source revision; the source translit still labels the signs "IM.TUK (for nāʾid/gašru)".
  - Escalation 2 is closed.
- **I:10 (revise):** note corrected. *šu-ta-pu-u₂* is an ordinary Št stative 3 m. pl., *šutāpû*, with no unwritten *u-*. The standard text has the Št preterite *uštāpû*. English unchanged.
- **I:61 (revise):** the note now gives the magic-drawing sense of *uṣurtu* as likely, because of *tû* "spell" in I:62, and as the major alternative. English unchanged.
- **I:66 (revise):** the note adds *ku-u-ru*, read *kūru* "stupor, daze" (CAD K s.v. *kūru* B), from other witnesses and Langdon's text. No verb of cutting is needed, and the modern editions give a dazed Mummu. English unchanged.
- **I:81 (flag):** "Anshar" is kept.
  - The note no longer contrasts "as written" with "Ashur"; both are now described as readings of the same signs.
  - "Anshar is therefore born twice" was replaced with the Reviewer's wording.
  - Lambert 1997 and Frahm 2010 were added.
  - The Langdon "Ašur" rendering was checked against the reference translation of I:81.
- **I:68, I:103:** the central `melammu-radiant-aura-akkadian-cross-corpus` (6.5.0) was added to glossaryRefs.

**Overlay (1.1.0 → 1.1.1; 30 entries: 23 direct, 6 inferred, 1 speculative):**
- **Split:** I:10 and I:66 moved from `tablet-i-readings-on-the-copy-text-enuma-elish` to the new **inferred** entry `tablet-i-uncertain-analyses-on-the-copy-text-enuma-elish`.
- **Readings entry:** I:162 added, along with the I:61 alternative and the modern-edition citations.
- **Cruxes entry:** I:162 removed.
- **Assyrian-recension entry:** rationale corrected, and Lambert 1997 and Frahm 2010 added.

**Citations.** Modern editions cited from memory by tablet and line are marked "(page to verify)" in notes, entries and the reviewerReport. These are Lambert 2013, Talon 2005, Kämmerer–Metzler 2012, Heidel 1951, Speiser (ANET), Lambert 1997 and Frahm 2010; no page numbers were invented. CAD and AHw are cited by volume and lemma (s.v.), which locates the entry without a page. Those lemma senses are also from memory and were not checked against the volumes. A reviewer may want the lemma checks done before sign-off.

**Unchanged:** no translit, cuneiform, fills or witness_primary field changed (checked by script). `chapter-6.json` and the VI:33 entry are untouched.

**Still open (housekeeping):**
- `_meta.json` does not list chapter 1.
- The translatorNote's stale statement that the cuneiform is null.
- The source translit's IM.TUK label at I:162.
