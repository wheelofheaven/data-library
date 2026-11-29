# Genesis 8 lens: editor report

Lens file: `genesis-woh/lenses/chapter-8.json`, 0.1.0 (draft) → 0.2.0 (editor-review).
Editor: claude-opus-5-5 (lens editor), 2026-11-28.
Layer 2 (`genesis-woh/chapter-8.json`), `canon-map.json` and all glossaries are untouched.
`_lenses.json`: only row 8 changed (editor-review / 0.2.0); the file was re-read immediately before writing, and rows 6, 7 and 9 were left as found.
Validator (`--core-catalog` core origin/main catalog, `--glossary decoding-glossary.json`): 0 errors; the remaining warnings are other chapters' claim pins (1, 4, 5). Unit tests pass.

## Method

- Every quotation attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json` and `chapter-3.json`, French text and the project's English text: 2:48, 2:56–2:68, 3:72–3:74. ETTMTTP 2:22–2:24 and 3:218–3:220 and LWTE 2:24–2:29 were read in both languages. A script then matched every curly-quoted span in a canon-referenced unit against the canon text (with "(…)" elisions); all match.
- Speakers were checked from the `speaker` field and the text: every TBWTT and ETTMTTP-2 paragraph cited is a Yahweh paragraph; ETTMTTP-3:219 is in "The Keys" (author opinion by founder ruling); LWTE-2 see the table below.
- Hebrew claims were checked against the pointed text and transliteration in layer 2 (`chapter-8.json`; also 3:17, 5:29, 6:5, 6:16, 19:29, 21:1).
- Comparative texts were checked against the project's own editions: Gilgamesh XI 140–159 (`gilgamesh-woh/tablet-11.json`) and Atrahasis III iv–v (`atrahasis-woh/chapter-3.json`).
- Verified online (Sefaria): Gen 8:21 JPS ("since"); Rashi on 8:14 (Hebrew) and 8:21; Targum Onkelos 8:4; the Masoretic text of Exodus, Leviticus, Numbers and Ezekiel, searched for *nichoach*. BibleGateway: NIV 8:21 ("even though"). Biblehub: Brenton's Septuagint 8:7 ("returned not").
- Labels follow `.claude/rules/content.md` and the chapter 1–5 convention: a sentence that reports canon content is `framework`; a sentence about what a text says or does not say is `direct`; a pairing the canon does not make is `inferred`.
- Lessons of the chapter 4–5 reviewers applied: verbatim quotes with the French where it matters; "the project's English text"; the Meaning keeps the verse's own point, with apparatus moved to the note; silence markers where the Messages do not comment; scholars named.
- Naming: Meaning has "those who came from the sky" at the first Elohim mention (8:1), then "the Sky People" (8:15); YHWH (8:20–21) is "the creators". No "Elohim", "YHWH" or "Yahweh" in any Meaning unit. Notes keep *Elohim*/*YHWH* where they discuss the Hebrew or quote verbatim, as in chapters 4–6.
- Coordinator rulings applied: the TBWTT 2:62 / 2:68 race wording is out of the Meaning and the notes; ETTMTTP 2:23's Noah sentence is cut; 8:20 stays `inferred`.

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`.
- `lens.coreClaims` unchanged: `woh-claim-0010` 0.2.0, which matches the catalog.

### The Waters Recede (8:1–5)

- **M 8:1.** "the waters began to settle" → "the waters subsided" (*vayyashokku*). The canon sentence is now introduced as "their next sentence begins:" with the opening words of 2:64 verbatim.
- **M 8:2–3 (inferred, kept).** The pairing is now stated openly: "read with them, these are the days of that wait". TBWTT 2:60–61 put the wait for fallout directly before the quotation of the hundred and fifty days, so a careful reader grants this link.
- **M 8:4.** Race clause removed (coordinator ruling). The landing quote is now the complete clause with the canon's own elision mark: “And the three-stage rocket (…) landed on the Earth.”
- **N p1s3: inferred → direct.** The writer's pairing "the wind = the removal of the radioactivity" is dropped. The Messages say nothing about the wind, and the juxtaposition alone does not carry the identification. The segment now says what the Messages do and do not say for that interval.
- **N p1s2.** "the literal translation of this site" → "the site's literal translation".
- **N p2.** The claim that *vayyizkor* is "the turning point" is now attributed: Gordon Wenham, "The Coherence of the Flood Narrative", *Vetus Testamentum* 28 (1978), reads the story as a mirrored structure with 8:1 at its centre.
- **N p3s1.** "was in orbit" → "orbited the Earth" (2:58 « tourner autour de la Terre »); ellipsis normalised to "(…)".
- **N p4 (Ararat).**
  - "names a region, not a single peak" → "names a region", which removes an antithesis tic.
  - Urartu is now "generally identified with", not "corresponds to".
  - Onkelos is given as "Qardu", verified (טורי קרדו).
  - "Mount Ararat (Ağrı Dağı)" added.
  - Mount Nimush now carries "older editions read Nisir".

### The Raven, the Dove and the Dry Ground (8:6–14)

- **M 8:6–7 (inferred, kept).** The canon wording is now verbatim: the creators “asked Noah to let some animals out to see whether they would tolerate the atmosphere”.
- **M 8:12: inferred → direct.** “was a success” was attached to the dove's not returning, a second pairing stacked on the first. It is removed, along with its canon ref, so the unit keeps the verse's own point.
- **M 8:13–14.** "and the ground was dry" → "and the face of the ground was dry" (*penei ha-adamah*). "By the twenty-seventh" → "On the twenty-seventh".
- **N p1s3 (inferred, kept).** Reworded. It now adds that in Genesis the question the birds answer is whether the waters have gone down. This keeps the pairing honest about what the verse itself tests.
- **N p2s1.** Exodus 26:14 is now "the outer coverings of the tabernacle". The verse names two coverings of the tent, and "tent of meeting" is not its wording.
- **N p2s2: inferred → direct.** Dropped "Neither fits the Messages' craft", an assessment a reader need not grant. The segment now reads "The Messages mention neither", and "decode" → "interpret".
- **N p3 (Gilgamesh).**
  - Added that the Septuagint says the raven did not return.
  - "Most scholars take the two accounts to be literarily related" → the Genesis story is related to the Mesopotamian tradition, and scholars debate whether it draws on Gilgamesh itself or on the wider tradition.
- **N p4 (calendar): factual correction.** The writer had Rashi explain "the ten days". Rashi's Hebrew on 8:14 reads י״א, eleven days, counted from the 17th to the 27th: the difference between the solar and the lunar year. The Rosenbaum–Silbermann English on Sefaria prints "ten", which is probably where the error came from. The segment now says "a year and ten days" by the dates, and that Rashi counts eleven.

### Out into the Open Air (8:15–19)

- **M 8:17.**
  - The 2:68 quote moves to 8:18–19, and the unit keeps the 2:58 "image" point.
  - `basis` canon → synthesis. TBWTT 2:58 is mapped to 6:19–20, not to 8:15–19; the validator flags a `canon` basis with no mapped ref. The label stays framework.
  - "spread over the land" → "swarm on the land" (*vesharetsu*).
- **M 8:18–19.**
  - Removed “each human race was placed back in its place of creation” (coordinator ruling).
  - Removed the ETTMTTP 2:23 quotation. Its sentence is “only the people who follow you will be saved and will have to repeople the devastated earth (…) as already happened at the time of Noah”. The writer had quoted only the second half, so the Meaning showed a softened version of the sentence. Under the coordinator's rule this is cut; see founder item 2.
  - The unit now carries 2:68's animal clause: “each animal was recreated from the cell preserved in the ark”.
- **N p1s1.** The paraphrase "the charge to work and to multiply" is replaced by 2:64's own sentence, verbatim.
- **N p2s2 (inferred, kept).** "Genesis 8:19 compresses both into one procession" was an over-reading. It now reads: the Messages have living animals in the craft as well as the preserved cells, and Genesis 8:19 has a single procession.
- **N p3 removed.** This was the race segment (TBWTT 2:62, 2:68) and its direct contrast "Genesis 8:16 and 8:18 name only Noah…". An optional replacement is drafted below.
- **N p4 removed.** This was ETTMTTP 2:23 at 8:15–19, with the inferred "when all danger is set aside" link. The same reason applies as for M 8:18–19.

### The Altar and the Promise (8:20–22)

- **M 8:20 (inferred, kept).** "Just before it" → "Just before the quotation". Nothing else changed. The canon supports the food reading (2:64 pledge "for their subsistence", 2:48, 3:74) but does not state it for 8:20, so the unit stays inferred.
- **M 8:21.**
  - "The verse gives as the reason that…" presumed one reading of *ki*. The retelling now follows the literal sentence ("for…"), and the note sets out the ambiguity.
  - Added canon ref 2:57, for the evil = desire to progress gloss (founder ruling).
  - The 2:68 sentence is now introduced as "The next paragraph begins".
- **M 8:22.** Dropped "The promise ends with the cycles of the year and of the day." It was apparatus, and the note already makes the point.
- **N p2s2.**
  - "a phrase that recurs in the sacrificial laws of Leviticus and Numbers" → "recurs some forty times in the Torah, almost all of them in the sacrificial laws of Exodus 29, Leviticus and Numbers" (counted: Exod 3, Lev 17, Num 18; Lev 26:31 is a curse, not a law).
  - "*Nichoach* shares the root *nuach*" → "is usually derived from *nuach*".
  - Gilgamesh now "smell[s] the savour and gather[s] like flies" (XI 157–159).
- **N p2s3 (inferred).** "the Mesopotamian versions … eat the offering" → Atrahasis only. Only Atrahasis says the gods ate (III v 43); Gilgamesh XI does not.
- **N p3s1.** "the reason clause" → "the clause" (see *ki*).
- **N p3s2.**
  - *ki* is now grounded in named translations: KJV "for", NJPS "since" (verified on Sefaria, JPS), NIV "even though" (verified).
  - *arar* is now cited at 3:17 and 5:29.
  - "answers the hope" → "recalls the hope".
- **N p3s3.** Added the French « ils avaient compris qu'il était normal qu'ils veuillent faire des progrès ».
- **N p3s4, split into two segments.**
  - A framework segment gives the context of ETTMTTP 2:23 verbatim. Yahweh is correcting a passage of the first message “concerning an eventual intervention on our part to destroy humanity”: “It must be made quite clear that we will not intervene” (« Il faut bien préciser que nous n'interviendrons pas »).
  - An inferred segment says that the Messages do not connect this with 8:21, and that the link to 2:66 is the project's. The segment clarifies the scope of the 8:21 promise, which is why it is kept (see founder item 2).
- **N p3s5 (author opinion).** Reworded so that "not dictated canon" comes first. Added the verbatim ETTMTTP-3:219 clause. The standing on both refs stays `author-opinion`.
- **N p4s3 cut (speculative).** The seedtime-and-harvest / pledge segment said itself that the Messages draw no connection. It adds nothing a reader of 2:64 does not already have.

## Label changes

| Unit | Before | After | Reason |
|---|---|---|---|
| M 8:12 | inferred | direct | stacked pairing ("was a success" = dove) removed |
| M 8:17 | framework, basis canon | framework, basis synthesis | 2:58 not mapped to 8:15–19 (validator) |
| Waters N p1s3 | inferred | direct | wind = radioactivity pairing dropped |
| Birds N p2s2 | inferred | direct | "Neither fits" assessment removed |
| Open-air N p3s1 / p3s2 | framework / direct | removed | race wording (coordinator ruling) |
| Open-air N p4s1 / p4s2 | framework / inferred | removed | ETTMTTP 2:23 Noah sentence (coordinator ruling) |
| Altar N p3s4 | inferred | framework (context) + inferred (link) | split: canon content vs the project's link |
| Altar N p4s3 | speculative | removed | did not earn its place |

## The four inferred links reviewed

| Link | Decision |
|---|---|
| Wind (8:1) / removal of radioactivity (2:64) | **Dropped.** The canon juxtaposes them but never identifies them. The Meaning keeps the juxtaposition as fact; N p1s3 is now direct. |
| 150 days (8:3) / wait for fallout (2:60–61) | **Kept, inferred.** The canon itself quotes the 150 days right after the fallout sentence, so a careful reader grants it. |
| Birds (8:6–12) / atmosphere test (2:64) | **Kept once, inferred,** at M 8:6–7 and N p1s3. It is grantable: both are animals released before the exit to test conditions outside, and the canon map itself maps 2:64 to 8:4–14. The second-order use at M 8:12 is dropped. |
| ETTMTTP 2:23 "when all danger is set aside" / 2:64 order | **Removed** with the 2:23 Noah sentence. |
| (Speculative) seedtime / Noah's pledge | **Cut.** |

## Verification table

| Item | Result | Source |
|---|---|---|
| All TBWTT/ETTMTTP quotations (EN + FR) | verbatim | canon chapter files; script match |
| Gilgamesh XI dove/swallow/raven, "no resting-place appeared", Nimush, "like flies" | confirmed | GILG-WOH-11:140–159 |
| Atrahasis "in thirst and hunger", "The gods smelled the savor; like flies they gathered over the offering", "After they had eaten the offering" | confirmed | ATRA-WOH-III:iv.19, v.41–43 |
| Urartu / Lake Van | standard identification; worded "generally identified" | reference knowledge |
| Mount Ararat as later identification | kept, "a later tradition" | Onkelos "Qardu" (Sefaria) shows an older alternative |
| 2 Kgs 19:37, Isa 37:38 (land), Jer 51:27 (kingdoms of Ararat) | confirmed | reference knowledge |
| Gilgamesh–Genesis literary relation | softened: related; dependence on Gilgamesh itself debated | — |
| *reach nichoach* | Exod 3, Lev 17, Num 18 (+ Gen 8:21, Ezek 4): "some forty times in the Torah" | Sefaria MT (Miqra according to the Masorah) |
| *ki* "for/although" | KJV "for"; JPS "since"; NIV "even though" | Sefaria; BibleGateway |
| Rashi on 8:14 | eleven days (י״א), not ten | Sefaria Hebrew |
| Septuagint 8:7 raven "returned not" | confirmed | Brenton LXX (biblehub) |
| Wenham 1978 (8:1 at the centre of a palistrophe) | reviewer's knowledge; not fetched | VT 28 (1978) 336–348 |
| *qalal* (8:21) vs *arar* (3:17, 5:29) | confirmed | layer-2 transliteration |
| 30:22 *vayyizkor Elohim et-Rachel* | confirmed by reference; 19:29 also *zakhar* | layer 2 |
| Exod 26:14 *mikhseh* | outer coverings of the tabernacle tent | reference knowledge |

## LWTE chapter 2 speaker table (ADR 0019)

ADR 0019 rules that words *Let's Welcome the Extraterrestrials* chapter 2 reports as spoken by the Elohim are canon, and that Raël's narration is not. The digitisation marks every paragraph "Narrator", so speaker was read from the text. The chapter opens (2:1) with "This chapter contains revelations that the Elohim had asked Rael to keep secret". The content is presented as revealed, but the paragraphs below are written in Raël's narrating voice.

| Ref | Content | Voice evidence | Finding |
|---|---|---|---|
| LWTE-2:25 | Satan gathers proof of human violence; weapons from Lucifer's group to the daughters of men | third person about the Elohim and Satan; historic present; no quotation marks; no "we/nous" of the Elohim | Raël's narration |
| LWTE-2:26 | Yahweh, on Satan's evidence before the Council of the Eternals, decides to destroy life on Earth | same; third person about Yahweh | Raël's narration |
| LWTE-2:27 | Lucifer's group helps Noah build a spacecraft; genetic codes preserved | same | Raël's narration |
| LWTE-2:28 | The Elohim discover that they too were created; decide never again to destroy humanity; re-implant life from "the ark" | « les Elohim s'aperçoivent qu'ils ont été eux-mêmes créés » (third person, not "nous"); no reported speech | Raël's narration |

Result: none of the four is reported Elohim speech, so all four stay `author-opinion` in the lens file (no change).

Core follow-up: `woh-claim-0010` 0.2.0 lists LWTE 2:25–28 in its scope as part of "the canonical layer". Under ADR 0018/0019 those paragraphs are narration, not canonical basis. This is a core-record question for the founder; this lens does not depend on it.

## Optional race-context note (drafted, NOT inserted)

If the founder wants TBWTT 2:62 / 2:68 carried at 8:18–19, this would be one added note paragraph in `gen-8-open-air`, modelled on the founder-approved 1:27 context in `chapter-1.json` (gen-1-day-6):

```json
[
  { "text": { "en": "The Messages name who was in the rocket beside Noah: “Inside there was, besides Noah, a couple of each human race of the Earth.” After the exit, “Each human race was placed back in its place of creation” (« Chaque race humaine fut replacée en son lieu de création »). Genesis 8:16 and 8:18 name only Noah, his wife, his sons and his sons’ wives." },
    "claim": "framework", "canon": ["TBWTT-2:62", "TBWTT-2:68"], "coreClaim": "woh-claim-0010" },
  { "text": { "en": "The Messages give this as an account of origins, and “race” is their 1970s wording, not a Wheel of Heaven category. Wheel of Heaven draws no ranking of human races from it and makes no claim of biological superiority or of individual worth." },
    "claim": "direct", "coreClaim": "woh-claim-0076" }
]
```

The second segment is the chapter-1 context sentence word for word. If the paragraph goes in, `woh-claim-0076` (0.1.2 in the catalog) must be added to `lens.coreClaims`. Chapters 6, 7 and 9 should take the same decision.

## Founder escalations

1. **Race wording (TBWTT 2:62 / 2:68)** has been taken out of M 8:4, M 8:18–19 and the notes, per the coordinator ruling. Insert the optional paragraph above, or leave it out?
2. **ETTMTTP 2:23.** Speaker checked: Yahweh, chapter 2, dictated, so canon.
   - Its Noah sentence is a single clause: “only the people who follow you will be saved and will have to repeople the devastated earth when all danger is set aside, as already happened at the time of Noah.” Its main content is "only the people who follow you will be saved", so it is cut from 8:15–19 (Meaning and note).
   - Kept: the paragraph's opening, “It must be made quite clear that we will not intervene”, at the 8:21 note, as framework (the canon's statement, with its context) plus an inferred link to 2:66. Confirm, or drop it as well.
3. **M 8:20 stays inferred.** The canon supports the food reading but does not state it for 8:20. The supports are the 2:64 pledge "for their subsistence", the 2:48 food for the exiles and the 3:74 offerings used as food. The Reading keeps "altar" and "whole burnt offerings" (glossary Q9).
4. **Wind (8:1).** The inferred identification with the removal of the radioactivity is dropped. Restore it as inferred if wanted.
5. **Flood dating of the continental breakup (0071, speculative).** It is not used in chapter 8. Nothing to rule.
6. **LWTE 2:25–28 are narration** (table above). Claim 0010's scope still treats them as canonical. This is a core follow-up.

## Layer-2 errata (`genesis-woh/chapter-8.json`, notes.official; not edited)

1. **8:1.** "'YHWH remembered Sarah' (Gen 21:1)" is wrong: 21:1 has *paqad* (*vaYHWH paqad et-Sarah*), not *zakhar*. A correct Genesis example is 19:29, *vayyizkor Elohim et-Avraham*. The note also overstates when it says the verb "will mark each major covenantal turning point".
2. **8:4.** "the same calendar later used in 1 Enoch's astronomical book": the Astronomical Book (1 Enoch 72–82) has a 364-day year, not the 360-day schematic year the note describes.
3. **8:7 (the writer's flag).** The note attributes the dove–swallow–raven sequence to "Gilgamesh Tablet XI, Atrahasis" and to Utnapishtim. The bird scene survives only in Gilgamesh XI (145–154). The matching part of Atrahasis III is broken, and Atrahasis's hero is Atrahasis, not Utnapishtim. The ecological explanation ("the raven could subsist on floating bodies…") is presented as "the chapter's logic" without attribution. It is traditional (compare Rashi/Genesis Rabbah on the raven), but it is a commentator's reading.
4. **8:21.** "In the Atrahasis epic and Gilgamesh XI, after the flood, Utnapishtim builds an altar": again the wrong hero for Atrahasis. Neither text has an altar as such; Gilgamesh XI 153–156 has an offering, an incense-offering "upon the ziggurat of the mountain" and cult vessels.
5. **8:21.** "The rabbinic tradition (Rashi) reads the inversion as theological breakthrough …" is unsupported. Rashi on 8:21 glosses *mine'urav* (from Genesis Rabbah 34:10: the evil inclination from the moment the embryo stirs) and reads the double "I will not again" as an oath (Shevuot 36a). The broader reading is the note-writer's.
6. **8:21.** Calling *qalal* "a lighter curse-verb", and the conclusion "the curse stays operative; no new curses will be added", are interpretations given as fact; they should be attributed or softened.

## Density

The file is 28 KB without a reviewer report. Chapter 4 (76 KB) and chapter 5 (60 KB) include their reviewer reports. There are 15 Meaning units and 4 notes, with 39 note segments before the edit and 35 after. Chapter 8 is lighter than chapters 4–5 because a third of its verses (the birds and the dates) have no canon comment.
