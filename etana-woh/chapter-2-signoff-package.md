# Etana (etana-woh), chapter 2: sign-off package

Status **awaiting-human**, version 1.0.0-rc1, tier Provisional (book ruling 2026-12-15).
Witness: the Old Babylonian Susa tablet, Sb 9469 (Louvre; Oracc X000001). Transliteration: J. Novotny, Oracc cams/etana (CC0), unchanged, checked line by line on V. Scheil's hand copy, RA 24 (1927) p. 106 (PD), by two blind checkers and a referee. No photograph of the tablet was available. Scheil's 1927 readings are in the notes.

| | |
|---|---|
| Lines | 48 in 2 segments (obverse 1–24, reverse 1′–24′) |
| Lines with notes | 48 |
| Copy check | 33 edition-confirmed, 15 with notes; line counts 24 + 24 agree |
| Overlay glossary | 15 entries ({'direct': 13, 'inferred': 2}), version 1.2.0 |
| Reviewer verdicts | 46 approve, 2 revise (notes only, applied), 0 flag |
| Lens leakage / restorations | none |

## Items requiring decision

1. **One lost sign inside a word (o 5, r 24′).** The word is translated with (?) because the same tablet fixes it (o 5 *napḫar* "all(?)", from the first napḫar in the line; r 24′ "evil(?)", from le-mu-ut-ta with the same verb at r 14′). Recommended: confirm. Alternative: a plain gap in both lines.
2. **r 7′ "claws"** for *ṣupru* (not "talons"): the serpent is the subject of r 5′–9′, as in the later Nineveh tablet K 2527 + K 5299 o 13′. Recommended: confirm.
3. **Overlay version** 1.2.0 (entries extended to chapter 2, nothing reversed) or 2.0.0 under a strict reading of the versioning rule. Recommended: 1.2.0.

## Founder rulings 2026-12-16

1. One lost sign inside a word (o 5, r 24′): the word with (?). Confirmed.
2. r 7′: "claws". Confirmed.
3. Overlay version: 1.2.0.

## Open after release

Assyriologist review; a photograph of Sb 9469 (Louvre) for o 15, o 20, r 11′ and r 15′; the flight (round 3).

## Editor escalation report

# Chapter 2 Editor Report

Etana, Old Babylonian version: the Susa tablet (Sb 9469, Louvre; Oracc X000001), 48 lines.
Copy text: J. Novotny's Oracc transliteration (CC0), unchanged, checked on V. Scheil's 1927 hand copy (RA 24, p. 106).
Editor pass: 2026-12-16, claude-opus-5-5 (editor).

- Chapter: `chapter-2.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0` (not modified). Overlay `_translation-glossary.json` `1.1.0` → `1.2.0`.
- Editorial questions: 35 of 35 resolved. Each resolution is listed below and folded into an overlay entry; the open points are escalated. The array is now empty.
- Notes: `notes.official` written on all 48 lines. Each note covers what applies: lexical point, *Tablet.* (copy check on Scheil's copy), *Earlier editions.* (Scheil 1927 with page), *Later versions (comparison only).* (27 lines). `commentary` stays unused, as in chapter 1.
- English changed on 4 lines, each governed by an overlay entry:
  - o 10: "a ⟨tiger(?)⟩" became "a ⟨tiger⟩(?)".
  - o 17: "they seek […] plants(?) […]" became "they seek plants(?) […]". The transliteration has no gap between the two words.
  - r 1': "[…](?) the serpent […]" became "[…] the serpent […]".
  - r 7': "with his talons" became "with his claws".
- Status cannot pass `editor-review` until the Assyriologist review that `_meta.json` requires has been done. `_meta.json` still describes chapter 1 only (chapterCount 1, Morgan tablet in versionSource); it was not touched, as instructed, and must be updated at publication.

## Speculative entries requiring sign-off

None.
No overlay entry carries the Wheel of Heaven lens, and none is `speculative`.
The central `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` entry is not attached. The Susa tablet contains neither Etana nor the flight. o 19 "I will go up(?)" is the eagle's plan to rise out of the serpent's reach (`scope-and-lens-etana`).

---

## Convention decided: one lost sign inside a word (o 5, r 24')

**Choice:** the word is translated and marked (?). The transliteration keeps the edition's [x].
- o 5: na-ap-[x]-ar is "all(?)". The word is clear from the first *napḫar* in the same line.
- r 24': le-⸢mu⸣-[x]-⸢ti⸣ is "evil(?)". The same scribe writes le-mu-ut-ta with the same verb and phrase at r 14'.

**Why this choice is consistent with chapter 1:** chapter 1 has no word with a lost interior sign, but it does have a test. A word is translated when its preserved signs determine it (stem rule: o i 15 "king(?)", r v 13' "take(?)"). It stays a gap when they do not (o i 14 [x]-⸢el⸣-tum).
- The two Susa words pass the test better than a stem with a lost ending, because both their first and last signs survive.
- The evidence comes from the same tablet, not from Scheil or a later version, so neither founder ruling is touched.
- A word that fails the test stays a gap, as at Susa r 1' [x]-ru.

**For the founder:** please confirm. The strict alternative is "[…]" for both words ("All that they conceived, […] they bore"; "the one who held […] against his friend").

Recorded in `fill-notation-edition-dependent-etana` (`direct`), together with three related clauses:
- No (?) after a gap (r 1').
- ⟨ ⟩ brackets the whole English word, and a (?) on the sense stands outside it (o 10).
- The English shows a gap only where the transliteration has one (o 17).

---

## Resolution of the 35 editorial questions

| refId | Question | Resolution | Entry |
|---|---|---|---|
| o 1 | a-iu-u₂-ta | Kept: "any(?) road". Scheil's a-ia u-ta "may he find no road" is in the note | vocab, cruxes, edition-readings |
| o 2 | suffix on *nērebtašu* | Kept: "his passage". "Its pass" is in the note | vocab |
| o 3 | *lišēr* | Kept: "make straight for him". A 142 o ii 4 and Berkshire o 15' agree with the reading | vocab, later-versions |
| o 4 | written text against Scheil's emendation | Kept: "They swore the oath to one another". Berkshire o 17' has the swearing | vocab, edition-readings |
| o 5 | interior sign; sense | "all(?)" (convention above); the line introduces 6–7. "Together …" is in the note | fill-notation, cruxes |
| o 6 | *ṣerbetu* | Kept: "poplar(?)". Scheil's "elm" is in the note; A 142 o ii 9–10 has the same tree | vocab, cruxes |
| o 6 | serpent / snake | "the serpent" throughout | vocab |
| o 7 | *ina ṣērišu* | Kept: "on top of it". The note says -šu is masculine, so it refers to the shade or the serpent, not to the (feminine) tree | vocab |
| o 8 | *šapparu*; tense | Kept: "would catch … a wild sheep(?)". Berkshire o 24' has sa-ap-pa-re | vocab, cruxes |
| o 9 | *mārū* | Kept: "young"; *atmu* is "fledgling" | vocab |
| o 10 | ⟨ ⟩ on a word missing one sign | Whole word bracketed, as at Morgan r vi 6'; (?) moved outside: "⟨tiger⟩(?)" | fill-notation, lacuna |
| o 13 | *gappī* | Kept: "wings […]" | vocab |
| o 16 | tense of *išeʾʾû* | Kept: "they seek" | vocab |
| o 17 | ša₃-am-ma | "plants(?)" kept; the spurious gap is removed | fill-notation, cruxes |
| o 18 | lu-ku-[…] | Kept: "let me eat(?)" (stem rule). BMC T-236 o 7' lu-ku-lu agrees | fill-notation, later-versions |
| o 19 | e-te-el-li-ma; i-⸢na⸣ | Kept: "I will go up(?), and in(?)". Neither Scheil's [ina šamāmī] nor BMC T-236 o 8' is restored | cruxes, later-versions |
| o 20 | uš-ša₃-am-ma | Kept: "I will dwell(?)" | cruxes |
| o 24 | ⸢a-bi⸣ | Kept: "My father(?)". BMC T-236 o 11' "do not eat, my father" is cited | cruxes, later-versions |
| r 1' | (?) after a gap | Removed: "[…] the serpent […]". The uncertainty is in the note | fill-notation |
| r 2' | *lilâtu* | Kept: "In the evening" | vocab |
| r 3' | i-ku-ša₃ | Kept: "came late(?)" | cruxes |
| r 5' | *ittadi* | Kept: "laid (it) down" | vocab |
| r 7' | possessor; *ṣupru* | **Changed** to "with his claws". The subject of r 5'–9' is the serpent, and "talons" would make it the eagle's | vocab, cruxes |
| r 8' | ša₃-ma-a-a | Kept: "the heavens(?)". K 2527+ o 12' ša₂-ma-mi agrees | cruxes, later-versions |
| r 9' | tense | Kept: "he weeps(?)". K 2527+ o 13' i-bak-ki agrees | cruxes, later-versions |
| r 11' | *atkalakkum-ma*; warrior | Kept: "I have trusted in you, Shamash, warrior!". K 2527+ o 14' at-kal-kum₂-ma agrees with the edition against Scheil | vocab, edition-readings, later-versions |
| r 12' | *šulmāni* | Kept: "greeting gifts" | vocab |
| r 13' | *rēška ukabbit* | Kept: "honoured your head(?)" (Assyriologist) | vocab, cruxes |
| r 15' | second nest | Kept: "the nest […]". Scheil's [ni-ya] is in the note | vocab, edition-readings |
| r 16' | written MUŠ against Scheil's emendation | Kept: "the serpent's nest". Scheil's emendation and K 2527+ o 17' qin-ni-ia are in the note | vocab, edition-readings, later-versions |
| r 18' | *liddānu* | Kept: "my offspring" | vocab |
| r 19' | *lumna illika* | Kept: "gone into(?)". Alternatives are in the note | vocab, cruxes |
| r 20' | *qerbetu* | Kept: "the pasture-land, wide(?)" | vocab, cruxes |
| r 22' | in / from | Kept: "In". K 2527+ o 23' u₂-ṣi is cited, not supplied | vocab, later-versions |
| r 23' | *anzillu* | Kept: "abomination", as at Morgan r v 17'. K 2527+ o 24' has an-zu-u instead | eagle-vocab, cruxes, later-versions |

---

## Unresolved editorial questions

### `ETANA-WOH-OBS:o.5` and `ETANA-WOH-OBS:r.24'`

**Issue:** whether a word with one lost interior sign takes (?) or a gap.
**Options considered:** A, translate with (?) (taken); B, strict gap.
**Why escalating:** this is a new application of the fill notation, and the founder ruled "gaps stay gaps". The Editor reads that ruling as being about lost words, not about a lost sign inside a word the tablet itself determines. The founder should confirm that reading.

### `ETANA-WOH-OBS:r.7'`

**Issue:** "his claws". The Translator assumed the eagle; the context makes the serpent the subject.
**Decision taken:** neutral "claws". The note explains that the subject of r 5'–9' is the serpent.
**Why escalating:** it changes the English away from the draft, on a reading of context, and serpents have no claws. The Assyriologist should confirm the subject. K 2527 + K 5299 o 11'–13' has the same sequence, with MUŠ as subject in o 13'.

### For the Assyriologist (sense not secured; marked (?) in the English)

Entry `cruxes-kept-visible-etana`. Each line's note gives the alternatives.

- **o 1:** a-iu-u₂-ta, one word (edition) or a-ia u-ta (Scheil).
- **o 7:** the reference of the masculine -šu in *ina ṣērišu*.
- **o 17:** ša₃-am-ma "plants(?)".
- **o 19–20:** e-te-el-li-ma (present or perfect); i-⸢na⸣, where the copy draws one sign; uš-ša₃-am-ma as *uššab-ma*.
- **r 3':** i-ku-ša₃ as *kâšu*.
- **r 13':** ⸢ri⸣-iš-ka u₂-ka-ab-bi-it. Is "honour the head" an idiom for "honour you", and is the addressee Shamash? Scheil read šîm pî.
- **r 19':** *lumna illika*.
- **Copy-check readings kept with the edition against the drawing or Scheil:** r 1' [x]-ru; r 7' qa-qa (Scheil qa-par); r 10' di (Scheil ki); r 11' ⸢ka⸣, which the copy draws struck through (Scheil: a cancelled SAG).
- **Lexical basis:** no dictionary was consulted directly, and X000001 is not lemmatised on Oracc (entry `lexical-basis-pending-assyriologist-review-etana`).

### Open checks (no photograph available)

The copy check rests on Scheil's 1927 drawing alone, and no photograph of Sb 9469 was used. A Louvre or CDLI P495757 image would settle o 15 and o 20 (whether the line ends at mi or ma), r 11' (the struck-through sign) and r 15' (the edge sign).

---

## Decisions recorded (for confirmation at sign-off)

All edition-against-Scheil decisions follow `edition-readings-against-older-editions-etana` (`direct`). The English keeps the edition's reading, and each note gives Scheil's with page.
- **Emendations not followed:**
  - o 4: *uttanammû*, "they shall curse".
  - r 16': MUŠ taken as a fault for -ya, "my nest".
  - The scribe's faults that Scheil lists for o 1 and o 10 are reported in the notes. The fault at o 10 is the edition's <na>.
- **Restorations not followed:** o 11 -[ma]; o 13 iš-[še]-ir-ru; o 14 e-ru-u i-na … [ik-pu-ud]; o 18 lu-ku-[ul a-na-ku]; o 19 [i-na ša-ma-mi]; o 23 e-[ri-i]; r 9' [ṣiru iz-zu-u]r-; r 10' ki-[rib]-šu; r 15' [ni-ya]; r 20' [aš-tum]; r 21' [šamê ruqūtu]; r 22' [u-ṣi].
- **Later versions:** cited on 27 lines as comparison only (`later-versions-comparison-only-etana`). Each quoted line was checked string by string in Novotny's CC0 Oracc JSON. The tablets cited:
  - A 142 (Ass 21953a; X000003), Middle Assyrian, from Assur.
  - BMC T-236 (X000011), Neo-Assyrian, from Nineveh.
  - K 2527 + K 5299 (P394488), Neo-Assyrian, from Nineveh.
  - Berkshire Museum 7.6 (X000010), Neo-Assyrian, from Nineveh.
- **Later lines that match a Scheil restoration:** at o 19 (BMC T-236 o 8') and r 22' (K 2527+ o 23') the later line agrees with Scheil's restoration. The note says so, and nothing is supplied.
- **Oracc's own restorations:** where Oracc restores inside a later line, it is quoted with its brackets.

---

## Glossary changes for review

### Central glossary

None. The central glossary (6.5.0) is not modified.

### Per-translation overlay (`etana-woh/_translation-glossary.json` 1.1.0 → 1.2.0)

- **Added:** `susa-tablet-oath-and-appeal-vocabulary-etana` (claim_type: `inferred`). It covers the Susa tablet's vocabulary, the "serpent" convention and the r 7' "claws" change, and applies to all 48 lines.
- **Modified (Susa clauses appended, ETANA-WOH-OBS refIds attached; Morgan decisions unchanged):**
  - `fill-notation-edition-dependent-etana` (`direct`): the interior-sign rule, no (?) after a gap, ⟨tiger⟩(?), the o 17 gap.
  - `edition-readings-against-older-editions-etana` (`direct`): Scheil 1927.
  - `eagle-and-etana-vocabulary-etana` (`direct`): o 7, 9, 11; r 12', 14', 22', 23', 24'.
  - `cruxes-kept-visible-etana` (`direct`): 20 Susa lines.
  - `later-versions-comparison-only-etana` (`direct`): A 142, BMC T-236, K 2527 + K 5299; 27 lines.
  - `scope-and-lens-etana` (`direct`): the Susa tablet has no Etana and no flight.
  - `lexical-basis-pending-assyriologist-review-etana` (`direct`): X000001 is not lemmatised.
- **Extensions of central entries (refIds attached, r 11' and r 19'):** `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (31 Susa lines), `dingir-prefix-prose-drop-convention`, `sumerian-proper-name-transliteration-convention`, `utu-shamash-sun-god-justice-divinity-cross-corpus`.
- **Totals:** 15 entries, 13 `direct`, 2 `inferred` and 0 `speculative`.
- **Versioning:** the bump is minor (1.2.0), as the caller asked, because no existing decision was changed. A strict reading of the semver rule ("modifications of existing entries" = major) would give 2.0.0. The founder may prefer that.

---

## Revisions applied after review

Applied 2026-12-16 from `translation.reviewerReport` (46 approve, 2 revise; glossary 10 approve, 2 revise). Notes and glossary only: no line's English, transliteration, copy_check, earlier_editions or glossaryRefs changed. Status stays `awaiting-human`, version `1.0.0-rc1`. The same list is in `translation.revisionsAfterReview`.

### Line notes

- **o 19 (revise).** BMC T-236 o 8' is e-li-ma i-na ša₂-ma-mi uš-[x x] in the Oracc JSON (X000011; the x signs are in the break). The gloss now reads "'I will go up, and in the heavens …' (uš-[…], perhaps 'I will dwell')", and the note says the last word is not read.
- **o 20 (follow-on).** The later-versions paragraph now says only uš is preserved in BMC T-236 o 8', so the later line does not show "dwell"; *uššab-ma* rests on the Susa signs alone.
- **r 11' (revise).** The Tablet paragraph now says the crossed second sign is the one Scheil, who made the copy, took for a SAG struck out by the scribe (p. 105 n. 1), not an extra sign; that KA is SAG with added strokes, so the drawing fits either; and that K 2527 + K 5299 o 14' at-kal-kum₂-⸢ma⸣ (checked in the Oracc JSON P394488) supports ka. The Earlier editions paragraph points back to it.
- **o 1 (suggestion taken).** "its beginning was on the previous tablet or is lost" became "the curse began before this tablet, or its beginning is lost".

### Overlay (`_translation-glossary.json`, version kept at 1.2.0)

- **Modified:** `fill-notation-edition-dependent-etana`. "⟨ ⟩ is used once, at r vi 6'" replaced: the entry now names r vi 6' (chapter 1) and o 10 (chapter 2), and clause (3) is reworded to match. `literal` and `strongs` now name Scheil 1927 and source-akk-2.json alongside Clay 1922 and source-akk-1.json.
- **Modified:** `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (extension). wohChoice and rationale name both ⟨ ⟩ places; "the book has one witness" became "each chapter uses one witness".
- **Modified (source only):** `later-versions-comparison-only-etana`. The Berkshire Museum 7.6 range is now o 14'–15', 17', 20', 22', 24', 28' (21' and 23' are not cited).
- **Modified (source only):** `scope-and-lens-etana`. The source now names the Susa tablet (Sb 9469, obverse 1–24, reverse 1'–24').
- **Versioning:** kept at 1.2.0. None of these changes alters a decision, but they modify existing entries, so a strict reading of the semver rule would give 2.0.0. The founder rules on this.

### Still open for the founder

The o 5 / r 24' interior-sign rule, r 7' "claws", the 1.2.0 vs 2.0.0 bump, the `_meta.json` update at publication and the photograph check (P495757) remain as listed in the reviewer's `founderDecisions`.


## Reviewer report

```json
{
  "reviewer": "claude-opus-5-5 acting as woh-reviewer",
  "reviewedAt": "2026-12-16T15:53:05Z",
  "verdicts": [
    {
      "refId": "ETANA-WOH-OBS:o.1",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 104 (a-ia u-ta), p. 103 (faults list)",
        "CAD s.vv. ṭūdu, ayyu (headwords to check; not opened in this session)"
      ],
      "reasoning": "liḫliqšu ṭūdu: G precative 3ms of ḫalāqu with dative -šu, 'may the path be lost to him'; reading a-iu-u₂-ta as one word with Novotny against Scheil's a-ia u-ta is defensible, and 'any(?)' marks that the form is not secured. Non-blocking: 'its beginning was on the previous tablet' sits awkwardly with Scheil's title ('première tablette'); 'began before this tablet' would be safer."
    },
    {
      "refId": "ETANA-WOH-OBS:o.2",
      "status": "approve",
      "citations": [],
      "reasoning": "liklâšu: precative of kalû with -šu; šadû subject; nērebtašu 'his passage', with the alternative 'its pass' in the note. Berkshire 7.6 o 14' quotation matches the Oracc JSON."
    },
    {
      "refId": "ETANA-WOH-OBS:o.3",
      "status": "approve",
      "citations": [],
      "reasoning": "kakkum murtappidu: Gtn participle of rapādu, 'roving weapon'; eli-šu lišēr, precative of ešēru. A 142 o ii 4 and Berkshire o 15' quotations match the JSON; the edge-sign observation matches copy_check."
    },
    {
      "refId": "ETANA-WOH-OBS:o.4",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export; Berkshire Museum 7.6 (X000010) o 17'",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 104 n. 1"
      ],
      "reasoning": "ut-ta-ma-am-mu-u₂ read as written (reciprocal of tamû), against Scheil's emendation uttanammû; keeping the scribe's text is the conservative choice and Berkshire o 17' iš-tu ma-mitu it-mu-u₂ KI-tim (checked) supports an oath-swearing line."
    },
    {
      "refId": "ETANA-WOH-OBS:o.5",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)"
      ],
      "reasoning": "na-ap-[x]-ar: na, ap and ar survive and the same line writes na-ap-ḫa-ar, so napḫar is determined by this tablet alone; 'all(?)' with [x] kept in the transliteration restores nothing from outside. īrû/uldū 'conceived/bore' correct; 'together' alternative in note. The convention itself is escalated by the Editor to the founder (see founderDecisions)."
    },
    {
      "refId": "ETANA-WOH-OBS:o.6",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105",
        "CAD Ṣ s.v. ṣarbatu (headword to check; not opened in this session)",
        "A 142 (X000003) o ii 9-10, Oracc (CC0)"
      ],
      "reasoning": "ina ṣilli ṣerbetim: ṣarbatu, usually the Euphrates poplar; (?) honest against Scheil's 'orme'. ⸢u₂-li⸣-id = ūlid. A 142 o ii 9-10 quotation matches the JSON."
    },
    {
      "refId": "ETANA-WOH-OBS:o.7",
      "status": "approve",
      "citations": [],
      "reasoning": "ittalad (perfect of (w)alādu); ina ṣērišu with masculine -šu, correctly not referred to the feminine tree; 'on top of it' keeps the reference open. A 142 o ii 8 quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:o.8",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105 (buffle et mouflon)",
        "Berkshire Museum 7.6 (X000010) o 20'-24', Oracc (CC0)"
      ],
      "reasoning": "rīma šapparra, then present ibarram-ma (bâru + ventive) rendered habitually 'would catch'; 'wild sheep(?)' marks the species. Berkshire o 20', 22', 24' checked: present i-bar-ram and alternating hunter, as the note says."
    },
    {
      "refId": "ETANA-WOH-OBS:o.9",
      "status": "approve",
      "citations": [],
      "reasoning": "īkul īkulū mārūšu: preterite sg. and pl.; 'young' for mārū is a natural rendering for animal offspring."
    },
    {
      "refId": "ETANA-WOH-OBS:o.10",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export (mi-in-di-<na>-am)",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 104 n. 2, p. 103",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)",
        "CAD M/2 s.v. mindinu; AHw s.v. mindinu (headwords to check; not opened in this session)"
      ],
      "reasoning": "nimram mindi<na>m: the edition itself prints <na>, so ⟨ ⟩ falls within the founder's 2026-12-15 ruling; bracketing the whole English word follows Morgan r vi 6' ⟨I⟩, and the (?) outside correctly qualifies the species (mindinu is a large feline of unsettled identity; Scheil 'lynx(?)'). Note matches copy_check and Scheil p. 104 n. 2."
    },
    {
      "refId": "ETANA-WOH-OBS:o.11",
      "status": "approve",
      "citations": [],
      "reasoning": "Repeats o 9; Scheil's restored -[ma] correctly left in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:o.12",
      "status": "approve",
      "citations": [],
      "reasoning": "ištu mārūšu irbû 'when his young had grown big'; the partial sign after u₂ is reported, not read, as in copy_check. Berkshire o 28' matches the JSON."
    },
    {
      "refId": "ETANA-WOH-OBS:o.13",
      "status": "approve",
      "citations": [],
      "reasoning": "Only ⸢ga⸣-ap-pi is a word the edition identifies; gappī = kappī 'wings'; ⸢iš⸣-[x] (x) IR ⸢RU⸣ stays a gap, Scheil's iš-[še]-ir-ru only in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:o.14",
      "status": "approve",
      "citations": [],
      "reasoning": "Only libbišu read; the traces after ⸢e⸣ are reported as copy_check has them, not read. BMC T-236 o 3'-4' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:o.15",
      "status": "approve",
      "citations": [],
      "reasoning": "mārūʾa-mi, -mi marking direct speech; speaker not named in the English. Clean surface after mi reported; edition's […] kept, as in chapter 1 r v 14'."
    },
    {
      "refId": "ETANA-WOH-OBS:o.16",
      "status": "approve",
      "citations": [],
      "reasoning": "ittalkū (perfect of alāku) and išeʾʾû (present of šeʾû) correctly parsed; referent left open."
    },
    {
      "refId": "ETANA-WOH-OBS:o.17",
      "status": "approve",
      "citations": [],
      "reasoning": "išeʾʾûni then ša₃-am-ma 'plants(?)'; removing the draft's interior gap is correct because the transliteration has none. The (?) is warranted: the spelling without mimation in an otherwise mimated text makes šammam uncertain."
    },
    {
      "refId": "ETANA-WOH-OBS:o.18",
      "status": "approve",
      "citations": [],
      "reasoning": "lu-ku-[...] as lūkul with ending lost: stem rule, marked (?). BMC T-236 o 7' quotation matches (truncated before MUŠ-mi ⸢lib₃⸣-[...], acceptable for a partial quote)."
    },
    {
      "refId": "ETANA-WOH-OBS:o.19",
      "status": "revise",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export; BMC T-236 (X000011) o 8' e-li-ma i-na ša₂-ma-mi uš-[x x]",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 104-105"
      ],
      "reasoning": "English is right: e-te-el-li-ma (Gt present or G perfect of elû) 'I will go up(?)' is the eagle's plan, and i-⸢na⸣ 'in(?)' follows the copy-check uncertainty. But the note's gloss of BMC T-236 o 8' renders the broken uš-[x x] as 'dwell', i.e. it supplies the lost signs of the later line and then (o 20 note) leans on that line for 'dwell'. Proposed fix (note only): gloss BMC o 8' as \"'I will go up, and in the heavens …' (uš-[…], perhaps 'I will dwell')\"."
    },
    {
      "refId": "ETANA-WOH-OBS:o.20",
      "status": "approve",
      "citations": [],
      "reasoning": "uš-ša₃-am-ma as uššab-ma with b assimilated to the following m (cf. the common īrum-ma for īrub-ma) is a sound analysis and marked (?); clean surface after ma reported per copy_check. Its BMC comparison is accurate as worded ('uš-[x x] in the same position')."
    },
    {
      "refId": "ETANA-WOH-OBS:o.21",
      "status": "approve",
      "citations": [],
      "reasoning": "mannum ša 'who is it that …' exact."
    },
    {
      "refId": "ETANA-WOH-OBS:o.22",
      "status": "approve",
      "citations": [],
      "reasoning": "atmum 'fledgling'. BMC T-236 o 10' quotation matches; nothing restored."
    },
    {
      "refId": "ETANA-WOH-OBS:o.23",
      "status": "approve",
      "citations": [],
      "reasoning": "ana e[…] 'to …'; Scheil's e-[ri-i] only in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:o.24",
      "status": "approve",
      "citations": [],
      "reasoning": "⸢a-bi⸣ abī 'my father(?)', with the construct alternative noted. BMC T-236 o 11' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.1'",
      "status": "approve",
      "citations": [
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105"
      ],
      "reasoning": "[x]-ru undetermined by its preserved signs, so a plain gap with no (?) is consistent with Morgan o i 14; the copy-check uncertainty and Scheil's [za]-ru-tu are in the note and match copy_check; ⸢MUŠ⸣ translated as damaged-but-read."
    },
    {
      "refId": "ETANA-WOH-OBS:r.2'",
      "status": "approve",
      "citations": [],
      "reasoning": "lilâtu 'evening' used adverbially. BMC T-236 o 16' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.3'",
      "status": "approve",
      "citations": [],
      "reasoning": "i-ku-ša₃ as kâšu 'be late' with ventive, marked (?) with 'another verb not excluded'."
    },
    {
      "refId": "ETANA-WOH-OBS:r.4'",
      "status": "approve",
      "citations": [],
      "reasoning": "šīra 'meat'; uš-x left untranslated. BMC T-236 o 17' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.5'",
      "status": "approve",
      "citations": [],
      "reasoning": "ittadi (perfect of nadû) 'laid down'; '(it)' in ( ) is idiomatic supply, not restoration."
    },
    {
      "refId": "ETANA-WOH-OBS:r.6'",
      "status": "approve",
      "citations": [],
      "reasoning": "ippalis-ma lāššū: N preterite of palāsu + plural lāššū; plural referent (the young) correctly inferred. K 2527 + K 5299 o 10' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.7'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export; K 2527 + K 5299 (P394488) o 11'-13'",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)",
        "CAD Ṣ s.v. ṣupru (headword to check; not opened in this session)"
      ],
      "reasoning": "ṣuprānuššu: ṣupru with locative-adverbial -um + -šu, 'with his claws'. The serpent is the subject of r 5'-9' (and MUŠ is subject in the parallel K 2527 + K 5299 o 13'), so neutral 'claws' over 'talons' avoids silently making it the eagle. qa-qa/qa-par recorded per copy_check; K 2527 o 11' qaq-qa-ra (checked) supports the edition against Scheil."
    },
    {
      "refId": "ETANA-WOH-OBS:r.8'",
      "status": "approve",
      "citations": [],
      "reasoning": "u elēnum 'and above'; ša₃-ma-a-a 'the heavens(?)' with form uncertain; the literal sky word is in the source and not a lens import. K 2527 o 12' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.9'",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105, 107",
        "K 2527 + K 5299 (P394488) o 13', Oracc (CC0)"
      ],
      "reasoning": "i-ba-⸢ak⸣-[x] as ibakki with ending lost: stem rule, (?) marked; first word left unidentified against Scheil's restored [ṣiru izzu]rruš. K 2527 o 13' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.10'",
      "status": "approve",
      "citations": [
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105, 107"
      ],
      "reasoning": "⸢il⸣-la-ka illaka 'he comes'; di-[x x]-⸢šu⸣ left a gap since the drawing does not decide di/ki; Scheil's ki-[rib]-šu only in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:r.11'",
      "status": "revise",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export; K 2527 + K 5299 (P394488) o 14'",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105 n. 1, p. 107",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)"
      ],
      "reasoning": "English approved: at-⸢ka⸣-la-ak-ku-um-ma = atkal (G preterite of takālu) + ventive + -kum, 'I have trusted in you', and K 2527 + K 5299 o 14' at-kal-kum₂-⸢ma⸣ (checked) supports the edition against Scheil's at-ta-la-ak 'I have come'. The note, however, separates the drawing ('diagonal strokes', Tablet paragraph) from Scheil's 'SAG struck out' (Earlier editions) without saying they describe the same sign, so a reader can take Scheil's cancelled SAG for an extra sign. Proposed fix (note only): add to the Tablet paragraph 'This is the sign Scheil, the copyist, took for a SAG struck out by the scribe (p. 105 n. 1). KA is drawn as SAG with added strokes, so the drawing may show either; the later parallel supports ka.'"
    },
    {
      "refId": "ETANA-WOH-OBS:r.12'",
      "status": "approve",
      "citations": [],
      "reasoning": "ana erî šulmāni anāku asruk: šarāku 'present', anāku emphatic 'I myself'; plural 'greeting gifts' flagged as assumed in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:r.13'",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105, 107",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)"
      ],
      "reasoning": "ādur-ma rēška ukabbit: preterite of adāru, D preterite of kabātu; 'honoured your head(?)' with '(you)' supplied, against Scheil's šîm pî which the copy check does not support (edition-confirmed). Idiom correctly left to the Assyriologist."
    },
    {
      "refId": "ETANA-WOH-OBS:r.14'",
      "status": "approve",
      "citations": [],
      "reasoning": "lemutta ul ukīl ana ibrīya: D preterite of kullu 'hold', 'I held no evil against my friend' exact."
    },
    {
      "refId": "ETANA-WOH-OBS:r.15'",
      "status": "approve",
      "citations": [],
      "reasoning": "šū qinnašu šalim-ma šapiḫ qin[…]: statives; second nest's owner not supplied against Scheil's [ni-ya]; edge-sign observation matches copy_check."
    },
    {
      "refId": "ETANA-WOH-OBS:r.16'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105 n. 2, p. 103",
        "K 2527 + K 5299 (P394488) o 16'-17', Oracc (CC0)"
      ],
      "reasoning": "qinni ṣerri damāmiš iwi read as written (ewû 'become', -iš terminative) against Scheil's emendation to -ya; the copy draws MUŠ normally, and the later qin-ni-ia (K 2527 o 17', checked) is correctly cited as later wording only."
    },
    {
      "refId": "ETANA-WOH-OBS:r.17'",
      "status": "approve",
      "citations": [],
      "reasoning": "šalmū atmūšu lāššū mārūʾa: plural statives, exact. K 2527 o 18' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.18'",
      "status": "approve",
      "citations": [],
      "reasoning": "urdam-ma ītakal liddānīya: preterite + ventive, perfect of akālu; liddānu 'offspring'. K 2527 o 19' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.19'",
      "status": "approve",
      "citations": [
        "K 2527 + K 5299 (P394488) o 20', Oracc (CC0)",
        "CAD s.v. lumnu (headword to check; not opened in this session)"
      ],
      "reasoning": "lumna illika (subjunctive of alāku) is genuinely obscure; the literal 'gone into(?)' with two alternatives in the note keeps the crux visible rather than smoothing it; lū tīde precative of edû. K 2527 o 20' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.20'",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105",
        "K 2527 + K 5299 (P394488) o 21', Oracc (CC0)"
      ],
      "reasoning": "šētka qerbetu: verbless clause; ra-pa-[x x] stem rule 'wide(?)', not Scheil's [aš-tum]. K 2527 o 21' quotation matches."
    },
    {
      "refId": "ETANA-WOH-OBS:r.21'",
      "status": "approve",
      "citations": [],
      "reasoning": "gišparraka 'your snare'; Scheil's [šamê ruqû]tu only in the note."
    },
    {
      "refId": "ETANA-WOH-OBS:r.22'",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105",
        "K 2527 + K 5299 (P394488) o 23', Oracc (CC0)"
      ],
      "reasoning": "ina šētika ay […] erû: prohibitive ay with lost verb left a gap; ina 'in/from' ambiguity noted; K 2527 o 23' u₂-⸢ṣi⸣ cited, not supplied."
    },
    {
      "refId": "ETANA-WOH-OBS:r.23'",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions p. 105, 107",
        "K 2527 + K 5299 (P394488) o 24', Oracc (CC0)"
      ],
      "reasoning": "ēpiš lemu[…] ⸢an⸣-zillu: stem rule 'evil(?)', anzillu 'abomination' as Morgan r v 17', against Scheil's [in]a(?) zi-il-li; K 2527 o 24' quotation matches and the an-zu-u divergence is reported."
    },
    {
      "refId": "ETANA-WOH-OBS:r.24'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)"
      ],
      "reasoning": "mukīl lemu[t]tim ana ibrīšu: only ut lost between ⸢mu⸣ and ⸢ti⸣, and r 14' has the same scribe's le-mu-ut-ta with the same verb and phrase, so the word is determined by this tablet; 'evil(?)' with [x] kept. Ruling below the line reported per copy_check."
    }
  ],
  "glossaryReview": [
    {
      "glossary_id": "susa-tablet-oath-and-appeal-vocabulary-etana",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions (pp. 104-105, 107: the same senses for most words: chemin, mouflon, guerrier Šamaš, la vaste terre)",
        "K 2527 + K 5299 (P394488) o 10'-24' and BMC T-236 (X000011) o 3'-17', Oracc (CC0): parallel wording supports qaqqaram, šamāmī, ibakki, atkal, urdam-ma ītakal, šētka",
        "CAD headwords listed in the entry (places to check; not opened by the Editor or this Reviewer)"
      ],
      "reasoning": "`inferred` is the honest label: the senses are standard, the choices among construals are listed in the rationale, each is marked (?) or noted, and Scheil 1927 plus the later parallels independently support the main readings. Nothing in it is taken from Scheil's restorations or the later versions."
    },
    {
      "glossary_id": "fill-notation-edition-dependent-etana",
      "status": "revise",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "chapter-1.json founder rulings 2026-12-15 (ruling 4, ⟨I⟩)"
      ],
      "reasoning": "The Susa clauses are sound and applied consistently on all 48 lines. But the entry now contradicts itself: the Morgan text still says '⟨ ⟩ is used once, at r vi 6'' while clause (3) says it is used a second time at o 10; and 'literal' and 'strongs' still name only Clay and source-akk-1.json. Proposed fix: 'used once' -> 'used at r vi 6' and (Susa) o 10'; add Scheil 1927 and source-akk-2.json to 'literal' and 'strongs'."
    },
    {
      "glossary_id": "lacuna-bracket-convention-sumerian-mesopotamian-project-standard",
      "status": "revise",
      "citations": [
        "central glossary 6.5.0 entry of the same id (grep only)"
      ],
      "reasoning": "Attaching the OBS refIds is correct, but wohChoice ('for ⟨ ⟩ … at r vi 6'') and rationale ('the single scribal omission'; 'the book has one witness') are now stale. Proposed fix: name both ⟨ ⟩ places (Morgan r vi 6', Susa o 10) and say each chapter uses one witness."
    },
    {
      "glossary_id": "edition-readings-against-older-editions-etana",
      "status": "approve",
      "citations": [
        "V. Scheil, RA 24 (1927) 103-107, as recorded in source-akk-2.json earlier_editions",
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export"
      ],
      "reasoning": "Every Scheil reading, restoration and emendation listed in the Susa clause is in the line notes with page, and the two emendations not followed (o 4, r 16') keep the written text, which the copy check supports."
    },
    {
      "glossary_id": "eagle-and-etana-vocabulary-etana",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export"
      ],
      "reasoning": "Susa clause applies the Morgan renderings ('the eagle', 'my/his friend', 'evil', 'abomination') exactly where the same words recur; appliesTo matches the chapter's glossaryRefs."
    },
    {
      "glossary_id": "cruxes-kept-visible-etana",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "copy_check in source-akk-2.json (blind check of Scheil 1927 p. 106)"
      ],
      "reasoning": "Every (?) in the Susa English is listed and every listed (?) is in the English; r 1' correctly a gap; the 'claws' rationale is accurate."
    },
    {
      "glossary_id": "later-versions-comparison-only-etana",
      "status": "approve",
      "citations": [
        "Oracc cams/etana X000003, X000010, X000011, P394488 (CC0), every quoted line compared string by string with the local JSON"
      ],
      "reasoning": "All 27 later-version quotations match the Oracc JSON, including Oracc's own brackets; none enters the English. One gloss over-reads a broken later line (o 19, BMC o 8' 'dwell'), handled as a line-level revise. Minor: the source range 'Berkshire o 20'-24'' includes 21' and 23', which are not quoted."
    },
    {
      "glossary_id": "scope-and-lens-etana",
      "status": "approve",
      "citations": [
        "chapter-2.json English and notes, scanned for Elohim/creator/ascent/canon vocabulary: none"
      ],
      "reasoning": "The Susa clause is accurate: no Etana, no flight; o 19 is the eagle's plan. Minor: 'source' and 'literal' still describe MLC 1363 only and could add Sb 9469."
    },
    {
      "glossary_id": "lexical-basis-pending-assyriologist-review-etana",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export (not lemmatised)"
      ],
      "reasoning": "Accurately states that no dictionary was opened and X000001 is unlemmatised; this Reviewer also cites CAD/AHw by headword only."
    },
    {
      "glossary_id": "dingir-prefix-prose-drop-convention",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export r 11', r 19' {d}UTU"
      ],
      "reasoning": "{d} dropped in English, kept in transliteration, at both Susa occurrences."
    },
    {
      "glossary_id": "sumerian-proper-name-transliteration-convention",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export"
      ],
      "reasoning": "Shamash for {d}UTU per the house romanisation."
    },
    {
      "glossary_id": "utu-shamash-sun-god-justice-divinity-cross-corpus",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana X000001 (CC0), read in the local JSON export",
        "K 2527 + K 5299 (P394488) o 13'-14', 20'-21' ({d}UTU addressed)"
      ],
      "reasoning": "{d}UTU in an Akkadian text is Šamaš; the serpent's appeal is addressed to him, as the later parallel also shows."
    }
  ],
  "lens-leakage-flags": [],
  "summary": {
    "counts": {
      "approve": 46,
      "revise": 2,
      "flag-for-human": 0
    },
    "glossaryCounts": {
      "approve": 10,
      "revise": 2,
      "downgrade-claim-type": 0,
      "flag-for-human": 0
    },
    "lensLeakage": "None. All 48 English lines, the title and segment labels scanned: no Elohim, canon, Raëlian, ancient-astronaut or ascent vocabulary. 'the heavens(?)' (r 8') renders ša₃-ma-a-a in the source; o 19 'I will go up(?)' is the eagle's plan to rise out of reach after eating the serpent's young; the central ascent entry is not attached.",
    "restorations": "None in the English. Scheil's restorations (o 11, 13, 14, 18, 19, 23; r 9', 10', 15', 20'-22') and every later-version wording stay in notes. o 5 and r 24' translate a word whose single lost interior sign is determined by the same tablet; the [x] stays in the transliteration.",
    "method": "Re-parsed all 48 lines from Novotny's transliteration (identical to the Oracc JSON X000001 and to source-akk-2.json; translit, copy_check, earlier_editions and witness fields carried unchanged into the chapter). Checked every note against copy_check and earlier_editions. Compared all 27 later-version quotations string by string with the CC0 Oracc JSON (X000003, X000010, X000011, P394488); all match, and the proveniences given (Assur, Nineveh) match the Oracc catalogue. Scheil's hand copy was not re-viewed by the Reviewer; copy observations are taken from the blind copy check. CAD/AHw are cited by headword as places to check, not as works read.",
    "escalationReportAdjustments": "Escalation report read after the verdicts. No verdict changed. It confirms the r 11' point (the report itself says the copy draws ⸢ka⸣ struck through, Scheil's cancelled SAG, which the line note does not say in one place). It escalates the o 5 / r 24' interior-sign convention and r 7' 'claws' to the founder/Assyriologist; both stay approve on philological grounds and are listed below. It notes that _meta.json still describes chapter 1 only and that the overlay bump (1.2.0 vs strict-semver 2.0.0) is a founder call.",
    "founderDecisions": [
      "o 5 / r 24': confirm the interior-sign rule ('all(?)', 'evil(?)' with [x] kept) as consistent with 'gaps stay gaps' (Reviewer recommends confirm); strict alternative is […].",
      "o 19: accept note fix to the BMC T-236 o 8' gloss (do not render uš-[x x] as 'dwell').",
      "r 11': accept note fix linking the struck-through drawn sign to Scheil's cancelled SAG and to the edition's ⸢ka⸣.",
      "Overlay: fix stale single-⟨ ⟩ wording in fill-notation-edition-dependent-etana and lacuna-bracket-convention-sumerian-mesopotamian-project-standard.",
      "Overlay version 1.2.0 vs 2.0.0; update _meta.json (chapterCount, versionSource) at publication.",
      "Open check: a Louvre/CDLI P495757 photograph for o 15, o 20, r 11', r 15' (no photograph used)."
    ]
  }
}
```

## Sign-off

Signed off by the founder on 2026-12-16 ("Sign-off ok"). Status stable, version 1.0.0, tier Provisional; Assyriologist review pending.
