# Chapter 1 Editor Report

Etana, Old Babylonian version: the Morgan tablet (MLC 1363), 53 lines.
Copy text: J. Novotny's Oracc transliteration (CC0), checked on A. T. Clay's 1922 hand copy.
Editor pass: 2026-12-15, claude-opus-5-5 (editor).

- Chapter: `chapter-1.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0` (not modified); new overlay `_translation-glossary.json` `1.0.0`.
- Editorial questions: 21 of 21 resolved. Each is folded into an overlay entry; the open points are escalated below. The array is now empty.
- Notes: `notes.official` is written on 49 of 53 lines. It covers every line with a copy-check observation, an earlier-edition variant or a (?) word. The four lines without a note (o ii 10, o ii 11, r vi 5', r vi 8') have none of these. `commentary` stays unused, as in the other cuneiform books.
- English changed on 4 lines, each governed by an overlay entry:
  - o i 2: "their counsel for the land" became "took counsel about the land". The suffix -ša is feminine singular, not "their".
  - o i 5: "festival" became "festival(?)".
  - o i 8: "inlaid" became "inlaid(?)".
  - r vi 2': "got him past his pit" became "got (him) past(?) his pit".
- Status cannot pass `editor-review` until the Assyriologist review that `_meta.json` requires has been done.

## Speculative entries requiring sign-off

None.
No overlay entry carries the Wheel of Heaven lens, and none is `speculative`.
The English renders *ilū* as "gods". No comparison appears in the English or the notes.
The central `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` entry is deliberately not attached, because this tablet does not contain the flight (entry `scope-and-lens-etana`).

---

## Unresolved editorial questions

### `ETANA-WOH-OBM:r.v.14'`

**Issue:** The edition gives ia-ti-i [...]. Clay's copy shows the rest of the line as clean, unhatched surface. Both checkers agree that it is a blank, not a break. If so, the line is complete: "me!", closing "Shamash, take my hand … me" from 13'.
**Options considered:** A, keep the edition's […] (taken); B, drop the gap and print "me!".
**Why escalating:** A single 1922 hand copy is not enough to overrule the edition, and no photograph of the reverse was checked. The Yale photograph used in the check is of the obverse.
**Recommendation:** Check the reverse on a photograph (CDLI P363405 reverse, or Clay pl. VII). If the surface is uninscribed, drop the […] and change the note.
**Resolved 2026-12-15:** the Reviewer checked Clay pl. VII and it cannot decide; the founder ruled to keep the gap. See "Revisions applied 2026-12-15".

### `ETANA-WOH-OBM:o.i.14`

**Issue:** The subject of "came down from heaven" is lost. The edition reads [x]-⸢el⸣-tum. Scheil and Clay restored [šar]-ru-tum, "kingship".
**Decision taken:** "[…] came down from heaven." Kingship is not restored, in brackets or otherwise. The restoration is given in the note. Entry: `kingship-restoration-not-followed-o-i-14-etana` (`direct`).
**Why escalating:** The decision itself is settled on the edition's signs. Two points remain for review:
- The copy shows a fully drawn sign of several verticals where the edition reads ⸢el⸣, with little room for a lost sign before it. The Assyriologist may be able to identify the noun from the copy.
- The book's segment id is still `kingship`. It is not displayed, and the segment label and titles avoid the restoration. Renaming the id is left to the founder, because ids may be referenced elsewhere.

### `ETANA-WOH-OBM:r.vi.6'`

**Issue:** The scribe wrote a-na for *anāku* "I". Clay marks the omitted sign (KU) with a circle and a margin note.
**Decision taken:** Keep "⟨I⟩ and you". The transliteration is left as the edition prints it (a-na, no supplement).
**Options considered:**
- A, ⟨I⟩ (taken). This is the standard Assyriological mark for a scribal omission and the central `<word>` for editorial supply. Here the mark means exactly what it says.
- B, an unmarked "I". This would hide that the tablet does not write it.
- C, the preposition "to". This gives no sense.
**Why escalating:** It is the only ⟨ ⟩ in the book, and song-of-emergence-woh avoids ⟨ ⟩ in its English for Hittitological reasons. Please confirm that the mark is acceptable in an Akkadian book. Recommendation: confirm A.

### For the Assyriologist (sense not secured; marked (?) in the English)

Entry `cruxes-kept-visible-etana`. Each line's note gives the alternatives.

- **o i 5:** *isinnam* "festival(?)". The signs are certain. The sense in context is not: Scheil rejected "festival", and Clay read "enmity".
- **o i 7:** the subject of the feminine stative *kaṣrat*. Scheil took it to be the people of line 6; the English takes the headdress. There is a *For the Assyriologist.* paragraph in the note.
- **o i 8:** *ṣaprat* "inlaid(?)". Scheil and Clay took it as "held, possessed". This was added by the Editor; it was not one of the Translator's questions.
- **o i 15:** i-ši-i, now taken as *išʾi* "sought(?)" (revised 2026-12-15; was "had(?)"). šar-ra-[x] "king(?)".
- **o ii 1–12:** these stay as gaps. Clay's copy draws about one more sign than the edition in o ii 1, 2, 4, 9 and 12, and possibly in 6 and 7. Scheil's readings are in the notes only.
- **r v 3':** ṣe-ru, read as "the steppe(?)". The same lemma means "back", and *ṣerru* "snake" is also possible.
- **r v 9':** pa-ʾa₄-ṣi₂-iš "crushingly(?)".
- **r v 11':** iš-pi-il "he sank(?)". The subject is not stated.
- **r v 13':** ša-am-šu, without a determinative, is taken as Shamash. ṣa-⸢ba⸣- is taken as "take(?)".
- **r vi 2':** *ušētiqa* "got (him) past(?)". The alternative is "he let the eighth month pass (in) his pit".
- **r vi 9':** i-ni-ma "my eyes(?)". On Clay's copy, ni falls in a break. ⸢GIŠ⸣.GI₆ is read as *ṣillu* "shade(?)". How the parts of the line are joined is unclear.
- **Lexical basis:** no dictionary was consulted directly, and Oracc does not lemmatise this tablet. Entry: `lexical-basis-pending-assyriologist-review-etana`.

---

## Decisions recorded (for confirmation at sign-off)

All the edition-against-older-editions decisions follow `edition-readings-against-older-editions-etana` (`direct`). The English keeps the edition's reading, and each note gives Scheil's and Clay's readings. In several places the older editors read the same signs with different values, or divided them differently. The notes say so.

- **o i 2:** the edition's *milikša* is kept. Scheil and Clay divided it *milik ša*; the sense is close.
- **o i 4:** *ṣīrū* "too lofty for the people" is kept. Scheil's maḫ(?)-ru "hostile" and Clay's rendering "being against" are given in the note.
- **o i 5:** *isinnam* is kept, marked (?). Scheil and Clay read i-zi-nam ("enmity").
- **o i 6:** *apâtim* "teeming" is kept. Scheil and Clay read e-bi-a-tim ("dwellings").
- **o i 7:** *ina šiātim* "At that time" is kept. Scheil and Clay read lim-me-tim (Scheil: "in a district").
- **o i 10:** "the seven gates were bolted against the mighty one" is kept. The spelling ud-du-lu favours a plural stative *uddulū* with the gates as subject over Clay's "The Sibitu locked the gates" (wording revised 2026-12-15 from "fits … and not"). Scheil's string of epithets is given in the note.
- **o i 13:** *nišīša* "its people" closes the sentence. Scheil's relative clause running into line 14 is given in the note.
- **r vi 1':** "He took his hand. Seven months […]" is kept. Clay's "Took care; on the seventh" is given in the note.
- **r vi 3':** "like a roaring lion" is kept, as Clay reads it. Scheil's "comme un apport de secours" is given in the note, and (since 2026-12-15) Clay's attachment of the simile to "became strong".
- **r vi 7':** *luddikku* "I will give it to you" is kept. Clay's "I will kill" is given in the note.

---

## Glossary changes for review

### Central glossary

None. The central glossary (6.5.0) is not modified.

### Per-translation overlay (new file, `etana-woh/_translation-glossary.json` 1.0.0)

Book entries:
- Added: `fill-notation-edition-dependent-etana` (claim_type: `direct`)
- Added: `edition-readings-against-older-editions-etana` (claim_type: `direct`)
- Added: `prologue-gods-and-insignia-vocabulary-etana` (claim_type: `inferred`)
- Added: `kingship-restoration-not-followed-o-i-14-etana` (claim_type: `direct`)
- Added: `eagle-and-etana-vocabulary-etana` (claim_type: `direct`)
- Added: `cruxes-kept-visible-etana` (claim_type: `direct`)
- Added: `scope-and-lens-etana` (claim_type: `direct`)
- Added: `lexical-basis-pending-assyriologist-review-etana` (claim_type: `direct`)

Extensions of central entries. Each one carries an `extends` pointer to 6.5.0 and attaches ETANA-WOH refIds without changing the decision:
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (`direct`)
- `dingir-prefix-prose-drop-convention` (`direct`)
- `sumerian-proper-name-transliteration-convention` (`direct`)
- `anunnaki-igigi-mesopotamian-divine-classes-popular-fringe-acknowledgment-cross-corpus` (`direct`)
- `utu-shamash-sun-god-justice-divinity-cross-corpus` (`direct`)

Totals: 13 entries, 12 `direct`, 1 `inferred` and 0 `speculative`.

---

## Revisions applied 2026-12-15

Founder rulings of 2026-12-15 on the Reviewer's report, applied by the Editor.
Status stays `awaiting-human`, version `1.0.0-rc1`; tier stays Provisional (`_meta.json` unchanged).
Each change is listed in `translation.revisionsAfterReview`.

### English changed

- **o i 15:** "[…] Ishtar […] had(?) a king(?)." became "[…] Ishtar […] sought(?) a king(?)." The note gives the reason: ⸢i⸣-ši-⸢i⸣ is *išʾi*, G preterite of *šeʾû* "to seek"; this scribe spells *īšu* "he had" as i-šu (r vi 4'). Entry `cruxes-kept-visible-etana`.
- **o i 2 / o i 3 (punctuation only):** o i 2 now ends with a dash, and o i 3 begins lower-case and ends with a dash. Line 3 stands between dashes, so it can belong to the Anunna of lines 1–2 or the Igigi of line 4. The note says so. Entry `prologue-gods-and-insignia-vocabulary-etana`.

### Notes changed, English unchanged

- **o i 10:** the grammar "favours" the gates (was "decides"), in the note and in the `prologue-gods-and-insignia-vocabulary-etana` rationale. The later-version comparison is added.
- **r vi 3':** the note now gives Clay's attachment of "like a roaring lion" to "became strong" (r vi 4'), against Scheil's attachment to line 3', which the English follows.
- **r v 14':** the gap is kept (ruling 2). The note records Clay's clean surface, the pl. VII photograph checked and inconclusive, and the later Berkshire fragment continuing the line. Open check: a high-resolution photograph of the reverse (CDLI P363405) or collation.

### Later versions cited as comparison only (ruling 3)

A *Later versions (comparison only).* paragraph was added at o i 7, 8, 10, 15; r v 5', 13', 14', 16'; r vi 9'.
Each quoted line was checked in Novotny's Oracc JSON (corpusjson P394541, X000010, P369138; catalogue.json):

| Line | Later tablet and line |
|---|---|
| o i 7 | K 2606 i 14 i-na u₄-mi-šu-ma |
| o i 8 | K 2606 i 15 u₃ GIŠ.GIDRU ⸢NA₄⸣.ZA.GIN₃ |
| o i 10 | K 2606 i 17–18 {d}se-bet-tum UGU um-ma-ni u₂-di-⸢lu⸣ / UGU da-ad₂-me u₂-di-lu |
| o i 15 | K 2606 i 20–21 (and 22–23) {d}iš-tar re-e₂-a […] / u₃ LUGAL i-še-eʾ-i […] |
| r v 5' | Berkshire Museum 7.6 r 4' ki-i šak-na-ku še-ret-ka |
| r v 13' | Berkshire Museum 7.6 r 3' u₄-me-šam-ma im-da-na-ḫa-ra {d}UTU; r 11' ŠU-ka li-iṣ-bat |
| r v 14' | Berkshire Museum 7.6 r 5' ⸢ia⸣-a-ši TI₈.MUŠEN bul-liṭ-an-ni-ma |
| r v 16' | Berkshire Museum 7.6 r 8' lem-ne₂-ta-ma kab-ta-ti tu-šam-ri-⸢iṣ⸣ |
| r vi 9' | VAT 10529 o 3' [x].MEŠ-ia pi-ti kat-ma-ti |

Nothing is restored from them. The convention is recorded in the new overlay entry `later-versions-comparison-only-etana`.

### Unchanged by ruling

- **r vi 6':** ⟨I⟩ stays (ruling 4).
- Not applied, because they are outside the rulings: the Reviewer's suggestion to cite K 2606 i 27 (LUGAL-u₂-tu) in `kingship-restoration-not-followed-o-i-14-etana`, and to cite later witnesses in the `eagle-and-etana-vocabulary-etana` rationale.

### Repair

One Reviewer citation in `reviewerReport.glossaryReview` (`utu-shamash-sun-god-justice-divinity-cross-corpus`) had been filled by a string-formatting bug with a 72 KB dump of the chapter in place of `{d}UTU`. It is restored to "… (SB: the eagle appeals to {d}UTU, who answers)". No verdict or reasoning changed.

### Glossary changes (overlay 1.0.0 → 1.1.0)

- Added: `later-versions-comparison-only-etana` (claim_type: `direct`)
- Modified: `cruxes-kept-visible-etana` (o i 15 "had(?)" → "sought(?)"; r v 14' photograph checked, gap kept)
- Modified: `prologue-gods-and-insignia-vocabulary-etana` (o i 10 "decides" → "favours", plus the later-version counterpart; o i 3 attachment left open)
- Modified: `fill-notation-edition-dependent-etana` (r v 14' clause)
- Modified: `scope-and-lens-etana` (pointer to the new entry)
- Central glossary: unchanged (6.5.0).
- Totals: 14 entries, 13 `direct`, 1 `inferred` and 0 `speculative`.
