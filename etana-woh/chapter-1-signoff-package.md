# Etana (etana-woh), chapter 1: sign-off package

Status **awaiting-human**, version 1.0.0-rc1, tier Provisional (founder ruling 2026-12-15).
Witness: the Old Babylonian Morgan tablet, MLC 1363 (Yale; CDLI P363405). Transliteration: J. Novotny, Oracc cams/etana (CC0), unchanged, checked line by line on A. T. Clay's 1922 hand copy (PD) by two blind checkers and a referee. Earlier editions in the notes: Scheil 1901, Clay 1922.

| | |
|---|---|
| Lines | 53 in 2 segments (obverse i–ii, reverse v–vi) |
| Lines that are only a gap | 13 |
| Overlay glossary | 14 entries ({'direct': 13, 'inferred': 1}), version 1.1.0 |
| Reviewer verdicts | 48 approve, 4 revise (applied), 1 flag (r v 14', ruled) |
| Lens leakage / restorations | none |

## Decisions taken (founder, 2026-12-15)

- Pilot scope: the Morgan tablet; the flight comes in round 3 (same CC0 corpus).
- RefIds `ETANA-WOH-OBM:{side}.{col}.{line}`.
- Reviewer revisions applied: o i 15 "sought(?)"; o i 3 left open between Anunna and Igigi; o i 10 note "favours"; r vi 3' note.
- r v 14': the gap is kept (Clay's copy shows clean surface; the photograph cannot decide). Open check: reverse photograph.
- Later versions cited in notes, as comparison only, each with tablet and line.
- Tier Provisional; ⟨I⟩ at r vi 6' kept.

## Open after release

Assyriologist review (word meanings rest on the agents' knowledge; no dictionary consulted); reverse photograph for r v 14'; the Susa tablet (round 2, needs a scan of RA 24); the flight (round 3).

## Editor escalation report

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


## Reviewer report

```json
{
  "reviewer": "claude-opus-5-5 acting as woh-reviewer",
  "reviewedAt": "2026-12-15T12:29:53Z",
  "verdicts": [
    {
      "refId": "ETANA-WOH-OBM:o.i.1",
      "status": "approve",
      "citations": [],
      "reasoning": "rabûtum Anunna šāʾimū šīmtim: plural participle in construct with šīmtim; 'who decree destiny' is exact."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.2",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'mi-li-ik ša ma-a-ta-am', note p. 21",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'mi-li-ik ša', p. 38 'took counsel concerning the land'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 o i 10 'im-tal-li-ku mi-lik-šu-nu' (SB has 'their counsel')"
      ],
      "reasoning": "ušbū imlikū milikša mātam: proleptic suffix -ša anticipating mātam; 'took counsel about the land' is accurate and the word-division difference is disclosed."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.3",
      "status": "revise",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): line 3 attached to the Igigi of line 4 ('les créateurs des régions, les auteurs de la nature, les dieux Igigi étaient hostiles')",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 38 'Builders of the quarters, the authors of nature, / The Igigi, being against the people'",
        "Foster, Before the Muses, OB Etana (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "English is a correct rendering of bānû kibrātim šākinū šikittim, but the full stop after line 2 and the dash after line 3 commit the line to apposition with the Igigi of line 4; the plural nominative participles can equally continue the Anunna of lines 1-2. Proposed: add to the note 'Line 3 can describe the Anunna of lines 1-2 or the Igigi of line 4; the English follows Scheil and Clay in joining it to line 4' (or punctuate neutrally)."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.4",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'maḫ(?)-ru', 'étaient hostiles aux hommes'",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'si-ru', p. 38 'being against the people'"
      ],
      "reasoning": "ṣīrū ana nišī: 'too lofty for' is an idiomatic rendering of the plural adjective/stative with ana; the 'exalted over' alternative and both older renderings are in the note."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.5",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 and note pp. 21-22",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'i-zi-nam', p. 38 'enmity'",
        "CAD I/J s.v. isinnu (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "isinnam ... išīmū (G preterite šâmu 'decree') is grammatical; the contextual sense is genuinely open, and the (?) and note say so."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.6",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'e-bi-a-tim', note p. 21",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37, p. 38 'shut up the people in the dwellings'",
        "CAD A/2 s.v. apâtu (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "nišū apâtu 'the numerous (teeming) people' is a fixed phrase; 'for' is idiomatic English for the unmarked relation and acceptable."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.7",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'i-na lim-me-tim', note p. 21 on qaṣrat",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37, p. 38 'In that time(?)'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 o i 14 'i-na u₄-mi-šu-ma' (SB 'at that time' supports the edition's ina šiātim)"
      ],
      "reasoning": "ina šiātim 'at that (time)' is confirmed in sense by the SB parallel; the 3rd fem. sg. stative kaṣrat with masculine nouns is a real problem and is rightly put to the Assyriologist."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.8",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'as-ni-a-am', note p. 21",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'uk-ni-a-am', p. 38 'sceptre of lapislazuli'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 o i 15 'u₃ GIŠ.GIDRU ⸢NA₄⸣.ZA.GIN₃' (SB 'sceptre of lapis lazuli' supports uqniam)"
      ],
      "reasoning": "uqniam is supported by the SB parallel against Scheil's as-ni-a-am; ṣaprat 'inlaid(?)' is properly marked."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.9",
      "status": "approve",
      "citations": [],
      "reasoning": "lā banû ištiniš parakkū: plural stative, 'had not been built'; 'all as one' for ištiniš is acceptable."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.10",
      "status": "revise",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 si-bi-te ba-bu ud-du-lu, p. 38 'The Sibitu locked the gates against the mighty'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 si-bi te-ba pu-ud-du-lu ('les Sept, violents ...'), note p. 22 'les Sept ... sont les Igigi'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 (P394541) o i 17 '{d}se-bet-tum UGU um-ma-ni u₂-di-lu', i 18 'UGU da-ad₂-me u₂-di-lu' (Neo-Assyrian SB parallel: the divine Seven as subject of an active D preterite)",
        "CAD E s.v. edēlu (D 'to bar, bolt') (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "The English follows the edition, and ud-du-lu in OB spelling is the D stative uddulū, which fits bābū as subject; approve the rendering. But the note and the glossary rationale ('the grammar decides ... does not fit Clay's The Sibitu locked') omit that the later version, in Novotny's own CC0 corpus, has {d}Sebettu as subject of uddilū 'barred' against the people and the settlements. Proposed: add one sentence to the note citing K 2606 i 17-18 as comparison (not restoration), and soften the glossary rationale from 'decides' to 'favours, in this OB spelling'."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.11",
      "status": "approve",
      "citations": [],
      "reasoning": "A list of four nouns, correctly rendered as in line 7-8."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.12",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 'anciennement comme le firmament'",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 38 'As in former times, before Anu'"
      ],
      "reasoning": "qudmiš Anim 'before Anu', šaknū plural stative 'were set down'; correct."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.13",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 'ni-ši ša', relative clause into line 14",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'ni-si-sa', p. 38 'There is no counsel for its people'"
      ],
      "reasoning": "ul ibašši mitluku nišīša: 'there was no taking counsel for its people' is accurate; Scheil's division is disclosed."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.14",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 '[šar-]ru-tum i-na ša-ma-i lik-da-am', note p. 22 on likdam",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 '[šar]-ru-tum ... ur-da-am', p. 38 'The kingship has gone down from the heavens'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: MLC 1363 o i 14 '[x]-⸢el⸣-tum'; K 2606 o i 27 'LUGAL-u₂-tu [...]' (kingship appears later in the SB opening, after Ishtar's search, i 20-23)"
      ],
      "reasoning": "Re-parsed: urdam is G preterite of warādu + ventive, 'came down (hither)', subject a feminine noun in -tum whose head is lost. The gap is the only rendering the edition supports; the PD restoration needs RU where the edition reads ⸢el⸣. I viewed the copy and the Yale photograph: the copy matches the Editor's description (narrow hatching, then a sign of several verticals), but I cannot adjudicate the sign from the images; leave to the Assyriologist. Not lens leakage and no restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.i.15",
      "status": "revise",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 (P394541) o i 20-21 '{d}iš-tar re-e₂-a [...] / u₃ LUGAL i-še-eʾ-i [...]', i 22-23 '{d}in-nin-na re-⸢e₂⸣-[...] / u₃ LUGAL i-še-[...]' (SB parallel: Ishtar seeks a shepherd and a king)",
        "MLC 1363 r vi 4' e-mu-qa₂-am i-šu: the same scribe writes īšu 'had' as i-šu",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'i-si-i', p. 38 'had ....'",
        "CAD Š/2 s.v. šeʾû 'to seek'; CAD I/J s.v. išû; von Soden GAG §106 (išû preterite īšu) (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "'Had(?)' rests only on Clay; i-ši-i does not fit the paradigm of išû (3rd sg. īšu, spelled i-šu on this very tablet at r vi 4'), and it does fit the G preterite of šeʾû 'to seek' (išʾi). The NA parallel K 2606 i 20-21 has Ishtar 'seeking' (i-še-eʾ-i) a king. Proposed English: '[…] Ishtar […] sought(?) a king(?).' The note should give the morphology and cite the parallel as comparison only; nothing lost is restored by this change."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.1",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.2",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.3",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.4",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.5",
      "status": "approve",
      "citations": [],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.6",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.7",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.8",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.9",
      "status": "approve",
      "citations": [],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.10",
      "status": "approve",
      "citations": [],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.11",
      "status": "approve",
      "citations": [],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.12",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20 (col. ii readings, cited in notes)"
      ],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:o.ii.13",
      "status": "approve",
      "citations": [],
      "reasoning": "Column ii line: the edition leaves the words unidentified or broken; the English gives only the secure particles (u, ana, ina) and otherwise a gap, and Scheil's 1901 guesses stay in the note. Copy observations are recorded, not read. No restoration."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.1'",
      "status": "approve",
      "citations": [],
      "reasoning": "Edition's signs do not yield an identified word; the English is a gap, which is correct under the fill convention. Copy observation recorded in the note, not read."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.2'",
      "status": "approve",
      "citations": [],
      "reasoning": "Edition's signs do not yield an identified word; the English is a gap, which is correct under the fill convention. Copy observation recorded in the note, not read."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.3'",
      "status": "approve",
      "citations": [],
      "reasoning": "ṣēru 'steppe(?)' with alternatives noted; nothing restored."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.4'",
      "status": "approve",
      "citations": [],
      "reasoning": "Edition's signs do not yield an identified word; the English is a gap, which is correct under the fill convention. Copy observation recorded in the note, not read."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.5'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire 7.6 (X000010) r 4' 'ki-i šak-na-ku še-ret-ka' (SB 'how I bear your punishment')"
      ],
      "reasoning": "šērtka 'your punishment' matches the SB parallel; the 'sin, guilt' alternative is noted."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.6'",
      "status": "approve",
      "citations": [],
      "reasoning": "Edition's signs do not yield an identified word; the English is a gap, which is correct under the fill convention. Copy observation recorded in the note, not read."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.7'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 1547 (P393910) o 8' 'bu-qu-un-šu₂-ma' (SB 'pluck him')"
      ],
      "reasoning": "ibqunšu (G preterite baqāmu + -šu, m assimilated) 'he plucked him' is grammatical and the verb recurs in the SB."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.8'",
      "status": "approve",
      "citations": [],
      "reasoning": "Edition's signs do not yield an identified word; the English is a gap, which is correct under the fill convention. Copy observation recorded in the note, not read."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.9'",
      "status": "approve",
      "citations": [],
      "reasoning": "Adverb in -iš from paʾāṣu, marked (?); e-⸢ri⸣-[...] read as erû with ending lost, consistent with the fill convention."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.11'",
      "status": "approve",
      "citations": [],
      "reasoning": "išpil G preterite šapālu; 'he sank(?)' marked and the subject question noted; the missing 10' is correctly explained as a numbering skip."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.12'",
      "status": "approve",
      "citations": [],
      "reasoning": "ūmišamma 'every day', correct; parallels SB 'u₄-me-šam-ma'."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.13'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire 7.6 (X000010) r 3' 'u₄-me-šam-ma im-da-na-ḫa-ra {⸢d}UTU⸣' (SB 'every day he appealed to Shamash')"
      ],
      "reasoning": "ṣabat (imperative) fits ṣa-⸢ba⸣-[...]; qātī ṣabat 'take my hand' is idiomatic; the Shamash reading is supported by 15' and by the SB parallel to 12'-13'."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.14'",
      "status": "flag-for-human",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): pl. III col. V line 41 (reviewer viewed: ia-ti-i then clean, unhatched surface to the edge) and pl. VII reverse photograph (reviewer viewed: halftone too coarse to identify line 41 or to see whether its right half is inscribed)",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: MLC 1363 r v 14' 'ia-ti-i [...]'; Berkshire Museum 7.6 (X000010) r 5' '⸢ia⸣-a-ši TI₈.MUŠEN bul-liṭ-an-ni-ma' (SB parallel continues after 'me' with 'eagle, keep me alive')"
      ],
      "reasoning": "yâti 'me' is right, and keeping the edition's […] is right for now. I checked Clay's pl. VII photograph myself as asked: at the plate's halftone resolution the line cannot be isolated, so the photograph neither confirms nor refutes the blank on the copy. The SB parallel shows the later version continuing the line with a verb, which weighs slightly against a complete 'me!' (OB may differ). Proposed note change: replace 'until the reverse can be checked on a photograph' with 'Clay's photograph (pl. VII) was checked and is too coarse to decide; a high-resolution reverse image (CDLI P363405) or collation is needed'. Decision on dropping […] needs the Assyriologist or the founder."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.15'",
      "status": "approve",
      "citations": [],
      "reasoning": "pīšu īpu[šam-ma] 'opened his mouth', the epic speech formula; correct."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.16'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire 7.6 (X000010) r 8' 'lem-ne₂-ta-ma kab-ta-ti tu-šam-ri-⸢iṣ⸣' (SB parallel)"
      ],
      "reasoning": "lemnēti 'evil things' is right; ⸢kab⸣-[...] is correctly left unidentified (the SB has kabtatī 'my mood/heart'; not to be restored)."
    },
    {
      "refId": "ETANA-WOH-OBM:r.v.17'",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire 7.6 (X000010) o 7' 'an-⸢zil⸣-[x] ša₂ DINGIR.MEŠ' (SB parallel)"
      ],
      "reasoning": "anzillam ša i-[...] 'the abomination that […]' is accurate; the gap is kept (the SB has 'of the gods', not restored)."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.1'",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'ḫa-as-su is-ba-ta-am si-bi-e it ...', p. 38 'Took care; on the seventh'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 (line not transliterated)"
      ],
      "reasoning": "qāssu iṣbatam 'he took his hand' (G preterite + ventive) and sebet ITI.[x] 'seven months' are grammatical; the unstated agent is left unstated."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.2'",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'u-si-te-ga su-ut-ta-as-su', p. 38 'On the eighth month he proceeded to his hole'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'Sa-am-na wa-ar-ḫa-am šam-ši te-ga šu-ut-ta...'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 1547 (P393910) o 8' 'id-di-šu₂ ana šu-ut-ta-ti' and Berkshire 7.6 r 4' 'šu-ut-ta-ti' (šuttatu 'pit' in the SB)"
      ],
      "reasoning": "ušētiqa is Š preterite of etēqu with a ventive (-a written without -m); no object suffix, so '(him)' is rightly marked as supplied and 'past(?)' rightly doubtful, with the alternative construal in the note."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.3'",
      "status": "revise",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 transliteration, p. 38 'The eagle having received food, like a roaring lion / Became strong' (simile attached to line 4')",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'l'aigle reçut de la nourriture, comme un apport de secours; il reprit force' (simile attached to line 3')"
      ],
      "reasoning": "Re-parsed: erû maḫir ukultam (stative, 'the eagle received food') kīma nēšim nāʾiri 'like a roaring lion'; the English is correct. But the note says 'Clay reads the same words', hiding that Clay attaches the simile to 'became strong' (line 4'), which the English's semicolon excludes. Proposed note addition: 'Clay joins the simile to line 4' (like a roaring lion he became strong); the English keeps it with its own line, as Scheil does.'"
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.4'",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'il reprit force'",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 38 'Became strong'"
      ],
      "reasoning": "emūqam īšu 'he had strength', G preterite išû (spelled i-šu)."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.5'",
      "status": "approve",
      "citations": [],
      "reasoning": "Speech formula with ventive and -šu; correct."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.6'",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): pl. III, circle after a-na and margin note '50° [KU] omitted by scribe' (reviewer viewed); p. 37 'a-na[-ku] u at-ta', p. 38 'I and thou'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'ib-ri ... ra-nu a-na ... at-ta'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire Museum 7.6 (X000010) o 3' '⸢lu-u⸣ it-ba-ru a-⸢na⸣-[...]' (SB parallel of the formula)"
      ],
      "reasoning": "ibrī lū itbarānu: precative lū + 1st pl. stative of itbaru, 'let us be companions'; anāku u atta 'I and you' is the only sense, and ⟨ ⟩ for a scribal omission is standard Assyriological practice. Approve; whether ⟨ ⟩ may appear in the English of an Akkadian book is the founder's call (escalated)."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.7'",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'lu-ud-di-ik-ma', p. 38 'Command, and when thou hast cured me, I will kill'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'ki-bi ...'"
      ],
      "reasoning": "Re-parsed: qibiam-ma imperative + ventive; ša tērrišanni G present 2nd sg. of erēšu with -anni 'what you ask of me'; luddikku = lū + iddin + -kum 'let me give you'. The edition's reading is grammatical and Clay's 'I will kill' is correctly reported as superseded."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.8'",
      "status": "approve",
      "citations": [],
      "reasoning": "Speech formula; correct."
    },
    {
      "refId": "ETANA-WOH-OBM:r.vi.9'",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): pl. III line 53 (reviewer viewed: I, then a hatched break about two signs wide, then signs with a second hatched patch), p. 35 (last column not filled), p. 38 '. covered'",
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 21 'i ... ka-ti-im-ti'",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: VAT 10529 (P369138) o 3' '[x].MEŠ-ia pi-ti kat-ma-ti' (Middle Assyrian parallel: 'my [...]s, open what is hidden')"
      ],
      "reasoning": "piti katimti 'open what is hidden' (imperative petî, katimtu) is secure and is paralleled in the MA Assur version. The copy confirms ni falls in a break although the edition prints i-ni-ma unbracketed; 'My eyes(?)' and 'the shade(?)' are properly marked and the English adds no verb. Approve; the note could add the MA parallel as comparison."
    }
  ],
  "glossaryReview": [
    {
      "glossary_id": "fill-notation-edition-dependent-etana",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: MLC 1363 transliteration markup",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): pl. III margin note at line 50"
      ],
      "reasoning": "Accurate account of how Oracc markup maps to the English; I checked that no lost word is restored anywhere in the 53 lines. The r v 14' clause should be updated to record that Clay pl. VII was checked by the Reviewer and is inconclusive."
    },
    {
      "glossary_id": "lacuna-bracket-convention-sumerian-mesopotamian-project-standard",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally"
      ],
      "reasoning": "Extension only; the mapping of [ ], x, ⸢ ⸣ and ⟨ ⟩ is applied consistently in the English."
    },
    {
      "glossary_id": "dingir-prefix-prose-drop-convention",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: o i 1, r v 15'"
      ],
      "reasoning": "Applied correctly; the absence of {d} at r v 13' and with U.DAR at o i 15 is noted where it matters."
    },
    {
      "glossary_id": "sumerian-proper-name-transliteration-convention",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37 'dAnunnaki (A-Nun-na)'"
      ],
      "reasoning": "Anunna follows the tablet's a-nun-na; Shamash, Ishtar, Etana are standard."
    },
    {
      "glossary_id": "anunnaki-igigi-mesopotamian-divine-classes-popular-fringe-acknowledgment-cross-corpus",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 19 'Les grands dieux Anunna ... les dieux Igigi'",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 38"
      ],
      "reasoning": "ilū rendered 'gods'; the central entry's lens is not carried into the line notes. Direct is right for the naming convention."
    },
    {
      "glossary_id": "utu-shamash-sun-god-justice-divinity-cross-corpus",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: Berkshire 7.6 (X000010) r 3', 7' (SB: the eagle appeals to {d}UTU, who answers)"
      ],
      "reasoning": "The Shamash reading of ša-am-šu at r v 13' is supported by the SB parallel as well as by r v 15'."
    },
    {
      "glossary_id": "edition-readings-against-older-editions-etana",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR)",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates)"
      ],
      "reasoning": "Every Scheil and Clay page reference I checked in the OCR (pp. 19-22; pp. 35-38) matches the notes. Several edition readings are independently supported by Novotny's CC0 SB parallels (K 2606 i 14 ina ūmīšuma, i 15 NA₄.ZA.GIN₃)."
    },
    {
      "glossary_id": "prologue-gods-and-insignia-vocabulary-etana",
      "status": "revise",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 (P394541) o i 17-18 '{d}se-bet-tum UGU um-ma-ni u₂-di-lu / UGU da-ad₂-me u₂-di-lu'",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 38 'The Sibitu locked the gates'",
        "CAD E s.v. edēlu (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "Inferred is the right claim type. Two rationale changes: (1) o i 10: replace 'the grammar decides' with 'the OB spelling ud-du-lu (D stative) favours the gates as subject', and record that the SB version (K 2606 i 17-18) has the divine Seven as subject of active uddilū, so Clay's reading has a later-tradition counterpart; (2) note the o i 3 apposition ambiguity (Anunna or Igigi)."
    },
    {
      "glossary_id": "kingship-restoration-not-followed-o-i-14-etana",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR): p. 20",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 37-38",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: o i 14 '[x]-⸢el⸣-tum'; K 2606 o i 27 'LUGAL-u₂-tu'"
      ],
      "reasoning": "Direct is right for a decision that follows the edition's signs. Suggest adding that kingship (LUGAL-u₂-tu) does appear later in the SB opening (K 2606 i 27), so the reader sees the motif exists in the tradition but not on this line. The Editor report's statement that the segment id is still 'kingship' is stale: the id is 'council'."
    },
    {
      "glossary_id": "eagle-and-etana-vocabulary-etana",
      "status": "approve",
      "citations": [
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 1547 o 8' (buqunšu ... šuttati); Berkshire 7.6 r 4'-8' (šērtka, iāši, lemnēta); VAT 10529 o 3' (pitî katmāti)"
      ],
      "reasoning": "Direct is defensible: the r v-vi vocabulary is standard and much of it recurs in Novotny's CC0 SB/MA witnesses, which the rationale could cite. No flight is implied."
    },
    {
      "glossary_id": "cruxes-kept-visible-etana",
      "status": "revise",
      "citations": [
        "MLC 1363 r vi 4' 'i-šu' (same scribe's spelling of īšu)",
        "J. Novotny, Oracc cams/etana (CC0), transliterations read locally: K 2606 o i 21 'u₃ LUGAL i-še-eʾ-i'",
        "CAD Š/2 s.v. šeʾû (standard reference, not public domain, not checked against the page)"
      ],
      "reasoning": "The o i 15 crux is resolved in the wrong direction: i-ši-i cannot be īšu 'had' (which this tablet spells i-šu) and fits šeʾû 'to seek'; the SB parallel has Ishtar seeking a king. Proposed: 'sought(?)' in the English, with 'had' (Clay) moved to the note."
    },
    {
      "glossary_id": "scope-and-lens-etana",
      "status": "approve",
      "citations": [
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates): p. 35 (the closing lines concern the eagle's recovery; flight not on this tablet)"
      ],
      "reasoning": "Correct and honest: the tablet stops before the flight; not attaching the ascent entry is right."
    },
    {
      "glossary_id": "lexical-basis-pending-assyriologist-review-etana",
      "status": "approve",
      "citations": [
        "Scheil 1901, RT 23, pp. 19-22 (PD, read in OCR)",
        "Clay 1922, YOS Researches V/3, pp. 35-38 and pl. III, VII (PD, read in OCR and on the plates)"
      ],
      "reasoning": "Honest disclosure. The Reviewer also did not read CAD/AHw pages; every dictionary citation in this report is labelled as not checked against the page."
    }
  ],
  "lens-leakage-flags": [],
  "summary": {
    "counts": {
      "approve": 48,
      "revise": 4,
      "flag-for-human": 1
    },
    "lensLeakage": "None. Scanned all 53 English lines, notes, titles and segment labels: no Elohim, canon, Raëlian or ancient-astronaut vocabulary; ilū = 'gods'; 'creators' at o i 3 is the dictionary sense of bānû (Scheil 'créateurs', Clay 'Builders').",
    "restorations": "None found. o i 14 keeps the gap against the PD 'kingship'; o ii keeps gaps against Scheil's 1901 readings; r v 16'-17' and r vi 6' supply nothing beyond the marked ⟨I⟩ (scribal omission, not a break).",
    "method": "Re-parsed every line from Novotny's transliteration; checked Scheil and Clay readings and page numbers in the OCR; viewed Clay pl. III (lines 10, 14-15, 40-42, 50 margin note, 52-53), Clay pl. VII reverse (col. V lower) and the Yale obverse photograph (lines 9-11, 13-15). Sign identification on the images (o i 10 ta/te, o i 14 ⸢el⸣) was not attempted beyond structure and is left to the Assyriologist. Comparative lines quoted from Novotny's CC0 Oracc corpus (K 2606, K 1547, Berkshire Museum 7.6, VAT 10529) are comparison only, never restoration.",
    "escalationReportAdjustments": "Escalation report read after the verdicts. No verdict changed. Added information: (1) the report says the segment id is still 'kingship' but the chapter's segment id is already 'council', so that item is stale; (2) the report recommends checking Clay pl. VII for r v 14': done by the Reviewer, inconclusive at halftone resolution, so the r v 14' flag stands; (3) r vi 6' ⟨I⟩ is confirmed philologically and left to the founder as a house-style question.",
    "founderDecisions": [
      "r v 14': drop the edition's […] after ia-ti-i or keep it; needs a high-resolution reverse photograph (CDLI P363405) or collation, since Clay pl. VII is inconclusive.",
      "r vi 6': confirm ⟨I⟩ (scribal-omission mark) in the English of an Akkadian book.",
      "o i 15: accept 'sought(?)' for 'had(?)' (Reviewer recommendation).",
      "Whether to cite Novotny's CC0 later-version parallels in the notes (comparison only) at o i 7, 8, 10, 15, r v 5', 13', 14', 16', r vi 9'."
    ]
  }
}
```

## Sign-off

Signed off by the founder on 2026-12-15 ("sign off ok"). Status stable, version 1.0.0, tier Provisional; Assyriologist review pending.
