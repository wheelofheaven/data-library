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
