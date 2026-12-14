# Chapter 1 Editor Report

Song of Emergence (CTH 344, "Kingship in Heaven"), column I of tablet A (KUB 33.120 i 1–46).
This is the program's first Hittite text.
Editor pass: 2026-12-14, claude-opus-5-5 (editor).

- Chapter: `chapter-1.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0`; overlay `1.0.0`.
- Editorial questions: 60 of 60 resolved. Each one is folded into an overlay entry or escalated below. The array is now empty.
- Notes: `notes.official` is written on all 46 lines. This is the field the library reader renders. The legacy `commentary` field stays empty, as in the other cuneiform books.
  - Every restored line has a *Tablet.* paragraph saying what TLHdig restores, corrects or marks as damaged.
  - Wherever a meaning, an analysis or an identification rests on the Translator's or the Editor's knowledge rather than a checked lexicon, the note ends with a *For the Hittitologist.* paragraph.
- English changed on 5 lines (i 5, 32, 33, 35, 41). Each change is governed by an overlay entry; see "Glossary changes" below.
- Status cannot go past `editor-review` until the Hittitologist review is done (founder ruling 2026-12-14).

## Speculative entries requiring sign-off

None.
No entry in the new overlay carries the Wheel of Heaven lens, and none is `speculative`.
The English follows the TLHdig copy text.
The Wheel of Heaven interest of the text (succession in heaven, next to `enuma-elish-woh` and `theogony-woh`) is not argued in the notes.

---

## Founder items

### F1. Bracket notation for a single-witness Hittite column (Q01, Q02)

**Entry:** `restoration-notation-single-witness-song-of-emergence` (overlay, `direct`)

**Issue:** The central entry `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` keeps two kinds of supply apart:
- `[word]`: text that another witness preserves;
- `<word>`: an editor's supply that no witness has.

Column I has a single witness, because tablet B has no column I. So every TLHdig restoration counts as editor's supply under the central entry.
In Hittitology, however, `⟨ ⟩` / `< >` mark signs that the *scribe left out*, not text lost in a break. A Hittitologist would read "<gave>" as a scribal omission, which is false. The transliteration column also prints the same restorations in `[ ]`.

**Options considered:**
- **A (recommended):** `[word]` for the edition's restorations in a break.
  - Each line's note says what is restored and on what basis: a parallel in the same column, a formula, a god-list, or context.
  - No bracket in this book claims a second manuscript.
  - `< >` and `⟨ ⟩` are not used in the English at all.
  - `[…]`, `…` and `(…)` mark loss. `⸢ ⸣` signs are read as ordinary text, `!` signs as corrected, and `<< >>` is not rendered.
  - Partial restorations are bracketed only where the English depends on the restored signs (the Translator's Q02 rule, kept).
- **B:** `<word>`, following the central entry strictly. This clashes with Hittitological usage and with the transliteration column.
- **C:** a new mark for "edition restoration, no witness". Rejected: it adds a fourth notation to the library.

**Why escalating:** Option A departs from the letter of a central project convention. It keeps the intent: one meaning per mark, and the basis of every restoration is labelled. It also follows the enuma-elish-woh precedent, which replaced ⟨ ⟩ with [ ].
**Recommendation:** approve A. At the next central release, add a single-witness clause to the central lacuna entry, so that the rule is project-wide for Hittite (and for any other single-witness text) and is not a book exception.

### F2. The Storm-god logogram at i 31 (Q40)

**Entry:** `storm-god-im-logogram-song-of-emergence` (overlay, `direct`)

**Source:** ⸢{d}!IM⸣-ni-it. The Sumerogram IM has a corrected determinative and the Hittite instrumental ending *-nit*.

**Issue:**
- The complement *-nit* fits the Hittite name Tarḫun(t)- (instrumental *Tarḫunnit*), so the scribe read a Hittite name.
- The god of this Hurrian myth is Teššub.
- The central glossary reads Akkadian {d}IM as Adad, which does not fit here.

**Options considered:**
- **A (recommended):** 'the Storm-god' in the English, with Tarḫun(t)- and Teššub (Teshub) in the note.
- **B:** 'Teshub'. This matches the myth and the wiki, but it is not what the scribe wrote or read.
- **C:** 'Tarhunna'. This is the scribe's reading, but it is unfamiliar and misleading in a Hurrian myth.
- **D:** 'the Storm-god (Teshub)' in the English.

**Why escalating:** The choice affects how the cycle's central figure is named across every later column. It also bears on site-wide recognisability (wiki, articles).
**Recommendation:** A. It renders exactly what the logogram says and commits to neither language's name. The analysis of *-nit* rests on the Editor's knowledge of Hittite morphology and is on the Hittitologist's list.

---

## Decisions recorded (not escalated; for confirmation at sign-off)

- **Name spelling (Q03), entry `hittite-and-hurrian-names-romanisation-song-of-emergence`.**
  - The project's existing rule is applied unchanged: š is written sh and ḫ is written h in the English, and the strict forms are kept in the transliteration and the notes.
  - A doubled š is written sh once, as in the enuma-elish precedent Aššur → Ashur.
  - Results: Ish[h]ara, Aran[z]ah, Tashmishu, Mount Tasha; Teshub in notes.
  - Other doubled consonants stay (Ammunki, Ammezzadu, Nippur).
  - Names are given in their citation form without the case ending. Anu follows the tablet's Akkadian spelling.
  - Hittite did not need a rule of its own.
  - "Mount Tasha" is the least familiar result. Hittitological English has "Tašša", and some English writes "Tassa".
- **Determinatives (Q04):**
  - {d} is dropped (central convention, extended).
  - {ÍD} is rendered 'the river' and {ḪUR.SAG} 'Mount'.
  - {GIŠ}, {NA₄} and {URU} are not rendered.
- **DINGIR (Q05):** The central `digir-sumerian-divine-lexeme-cross-corpus` entry is extended in the overlay. A central Hittite sibling entry (*šiu(n)-*) is deferred until a second Hittite book exists.
- **Tense, aspect, line layout (Q06–Q08, Q42):**
  - Hittite tenses are kept as written.
  - The imperfective *-šk-* is rendered 'keeps …-ing', except in the imperatives.
  - The English is laid out line by line (D4).
- **Heaven (Q11):** 'heaven' is used for both spellings of *nepiš-* (AN-ši and syllabic). The Hebrew shamayim split is not transferred.
- **Kingship formula (Q12):** 'king'. A cross-corpus "succession in heaven" entry (Hittite, Akkadian, Greek) could be a future central proposal. None was created, because the central glossary is out of scope for this round.
- **i 22 (Q31):** *na-aš* 'and he', following TLHdig's collation. HED's 'Anu, as a bird' is given in the note only.
  - Note: the plan file (`plan-song-of-emergence.md` §3.4) and possibly other project texts say "Anu flees as a bird". The edited text does not support this, and such texts should be corrected.
- **i 33 (Q45):** 'three gods', following TLHdig's collation. The note records '2' in Trabazo, Haas, Hoffner and Pecchioli Daddi – Polvani.
- **i 41 (Q53):** English changed to "[…] [Mount] Kanzura [took] the fearsome(?) god."
  - The draft had '[…]' between the mountain and the god, where the tablet has no break.
  - ḪUR of the determinative is restored, so 'Mount' is bracketed.
  - The sense of *naḫšarant-* ('fearsome' or 'frightened') is open, so it is marked (?).
  - Kanzuraš is read as nominative. The genitive reading and CHD's different reading of the line are in the note.
- **Cruxes kept visible:**
  - Untranslated: *kulkulimma*, *paršina-*, *…uwaniyawant-*.
  - Translated with (?): 'eternal(?)', 'got away(?)', 'reached(?)', 'was enveloped(?)', 'you will end up (so)(?)', 'lordly(?)', 'seventh(?)'.

---

## Unresolved editorial questions

None are left open in the chapter. Q60 (no Hittite dictionary was consulted) cannot be resolved by the Editor. It is recorded in `lexical-basis-pending-hittitologist-review-song-of-emergence` and is the reason for the review list below.

### Lines that most need the Hittitologist

In order of weight:

1. **i 31:** ⸢{d}!IM⸣-*nit*. Is *-nit* the instrumental of Tarḫun(t)-, and how should the god be named (F2)? Also *nakkit* 'weighty' or 'honoured'.
2. **i 22:** *arḫa ḫuiellait* (sense unknown; 'got away(?)'). Also, which *na-* TLHdig note 10 refers to, and whether the collation settles *na-aš* against HED's *MUŠEN-aš*.
3. **i 25–26:** *paršina-* (untranslated), *ulišta* ('was enveloped(?)' against 'fused / merged'), and the construal of LÚ-*natar … ŠÀ-ŠU anda ZABAR mān ulišta*.
4. **i 34–36:** the *uwa-* … infinitive … *zinna-* construction ('you will end up (so)(?)').
5. **i 41:**
   - the case of *Kanzuraš*;
   - *naḫšarant-* 'fearsome' or 'frightened';
   - CHD L–N 344's *AN an!-da*;
   - neuter *kuit* (i 40) against common-gender *DINGIR-an*;
   - the restored {Ḫ]UR.SAG}.
6. **i 42:** the disputed participle ⸢x-x⸣-*uwaniyawanza* (TLHdig notes 18–19). Can one reading be adopted?
7. **i 33:** the numeral 3 against 2. Also the stem *Tašmi-* with *-it* against the citation form Tašmišu.
8. **i 14:** *na-an-kán … pait* (accusative *n=an* with an intransitive verb).
9. **i 9:** the enclitic written *-meš* after *ḫantezziyaš* (the Editor suggests the possessive *-šmiš* 'their').
10. **i 6–7:** *wakturi-* 'eternal(?)', the construal of *šarāya*, and *kulkulimma-*.
11. **i 23:** *šalik-* with EGIR-*anda* ('reached(?) after him').
12. **i 43:** *išḫaššarwantiyanzan* ('lordly(?)').
13. **i 16:** the alternative reading of NAG-*na* (TLHdig note 6). Not seen by the Editor.
14. **i 28:** the opening << >> (DIŠ over an erasure, ANA?) and the rendering of *ANA PANI* as 'over'.
15. **i 46:** the unbalanced damage markup (photo check).

Identifications given from the Editor's knowledge and not checked:
- the former-god lists of the Hittite treaties (i 1–6);
- Ishhara as a goddess of the oath;
- Kumarbi as the Hurrian father of the gods;
- Aranzah as the Tigris;
- Tashmishu as the Storm-god's brother;
- *dankui- tekan* as the realm below.

The secondary literature in the notes (HED, CHD, Trabazo, Haas, Hoffner, Pecchioli Daddi – Polvani, Forrer, Güterbock, Meriggi, Laroche, Rieken) is cited only from TLHdig's footnotes. The one exception is the 'fused / merged' sense at i 26, which the Editor reports from memory, and the note says so.

---

## Resolution map (Q → entry)

| Questions | Entry |
|---|---|
| Q01, Q02, Q59 | `restoration-notation-single-witness-song-of-emergence` (Q01 escalated as F1) |
| Q01 (lacunae, damage, << >>) | `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (central, extended) |
| Q03, Q04, Q17, Q19, Q20, Q44 | `hittite-and-hurrian-names-romanisation-song-of-emergence` |
| Q04 | `dingir-prefix-prose-drop-convention` (central, extended) |
| Q05 | `digir-sumerian-divine-lexeme-cross-corpus` (central, extended) |
| Q55 | `nibru-nippur-cuneiform-cross-corpus` (central, extended) |
| Q40 | `storm-god-im-logogram-song-of-emergence` (escalated as F2) |
| Q06, Q07, Q08, Q42 | `line-tense-and-aspect-rendering-song-of-emergence` |
| Q09, Q10, Q14, Q15, Q18 | `former-gods-proem-vocabulary-song-of-emergence` |
| Q11, Q12, Q13, Q21, Q22, Q23, Q28, Q50 | `kingship-in-heaven-and-court-vocabulary-song-of-emergence` |
| Q24, Q25, Q26, Q27, Q29, Q32 | `battle-flight-and-dark-earth-vocabulary-song-of-emergence` |
| Q34, Q35, Q37, Q38, Q39, Q41, Q43 | `bite-insides-and-burdens-vocabulary-song-of-emergence` |
| Q46, Q47, Q48, Q49, Q51, Q52, Q53, Q56, Q57 | `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (`inferred`) |
| Q15, Q16, Q30, Q32, Q33, Q36, Q46, Q54, Q56, Q57 | `cruxes-kept-visible-song-of-emergence` |
| Q31, Q45, Q51, Q53, Q54, Q58, Q59 | `tlhdig-readings-against-older-editions-song-of-emergence` |
| Q60 | `lexical-basis-pending-hittitologist-review-song-of-emergence` |

---

## Glossary changes for review

### Central glossary

- No change. Version 6.5.0 is pinned and was read-only for this round.
- Proposed for a later central release:
  - a single-witness clause in `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (if F1 is approved);
  - a Hittite *šiu(n)-* / DINGIR sibling entry once a second Hittite book exists;
  - optionally, a cross-corpus succession-in-heaven entry.

### Per-translation overlay

New file `song-of-emergence-woh/_translation-glossary.json`, version 1.0.0, 16 entries.

New book entries:
- Added: `restoration-notation-single-witness-song-of-emergence` (claim_type: `direct`)
- Added: `hittite-and-hurrian-names-romanisation-song-of-emergence` (claim_type: `direct`)
- Added: `storm-god-im-logogram-song-of-emergence` (claim_type: `direct`)
- Added: `line-tense-and-aspect-rendering-song-of-emergence` (claim_type: `direct`)
- Added: `former-gods-proem-vocabulary-song-of-emergence` (claim_type: `direct`)
- Added: `kingship-in-heaven-and-court-vocabulary-song-of-emergence` (claim_type: `direct`)
- Added: `battle-flight-and-dark-earth-vocabulary-song-of-emergence` (claim_type: `direct`)
- Added: `bite-insides-and-burdens-vocabulary-song-of-emergence` (claim_type: `direct`)
- Added: `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (claim_type: `inferred`)
- Added: `cruxes-kept-visible-song-of-emergence` (claim_type: `direct`)
- Added: `tlhdig-readings-against-older-editions-song-of-emergence` (claim_type: `direct`)
- Added: `lexical-basis-pending-hittitologist-review-song-of-emergence` (claim_type: `direct`)

Extension entries. Each keeps the central id, has an `extends` pointer to central 6.5.0, and lists EMRG-WOH refIds only:
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (45 lines)
- `dingir-prefix-prose-drop-convention` (27 lines)
- `digir-sumerian-divine-lexeme-cross-corpus` (i 1, 2, 6, 9, 33, 41)
- `nibru-nippur-cuneiform-cross-corpus` (i 42)

### English changes

| Line | Before | After | Entry |
|---|---|---|---|
| i 5 | Iš[ḫ]ara's | Ish[h]ara's | names |
| i 32 | Aran[z]aḫ | Aran[z]ah | names |
| i 33 | Tašmišu | Tashmishu | names |
| i 35 | Mount Tašša | Mount Tasha | names |
| i 41 | […] Mount Kanzura […] the fearsome god [took]. | […] [Mount] Kanzura [took] the fearsome(?) god. | notation; prophecy-spitting-kanzura |

`textual_note` (not rendered) and all source fields are unchanged from the Translator's draft.

---

## Revisions after review

Editor, 2026-12-14. Overlay 1.0.0 → 1.0.1.
Status stays `awaiting-human`, and `translation.reviewerReport` is untouched.
Where the sections above quote the older wording (the crux list, Hittitologist item 4), this section supersedes them.

1. **i 15.** `textual_note` now analyses pa-i-ta-aš-kán as *pait=aš=kan*, with a single t.
2. **i 21.** The verb is now quoted as *manzazzi* (ma-an-za-az-zi) in the note, the `textual_note`, `battle-flight-and-dark-earth-vocabulary-song-of-emergence` and `line-tense-and-aspect-rendering-song-of-emergence`.
   - English: 'Anu no longer withstands' replaces 'Anu can no longer withstand'.
   - I chose the plain present over '(can)', because the book keeps Hittite tenses and nothing has to be supplied.
   - The spelling with a nasal, against ma-az-zu-wa-aš at i 32, is added to the Hittitologist items.
3. **i 34–37.** The notes now lead with this reading: *zinna-* 'finish' governs the infinitive 'to strike', as it governs *memiyawanzi* at i 37 ('finished speaking'). *Uwa-* … plus a finite verb is the 'go on to, end up' idiom, so the sentence means 'you will go on to finish striking the rocks of Mount Tasha with your head'.
   - The note credits the reviewer with identifying the idiom; the grammar page is unchecked and is flagged for the Hittitologist.
   - i 36 English: 'you will finish (it)(?)' replaces 'you will end up (so)(?)'. i 34 and i 35 are unchanged.
   - The imperfective of *zinniškeši* is not rendered as 'keeps …-ing'. This exception is now written into the tense entry.
   - Updated entries: `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (still `inferred`) and `cruxes-kept-visible-song-of-emergence`.
4. **i 43.** English: '[… …] … went. Lordly(?) i[š…]'.
   - Checked against the transliteration `[… …]x pa-it iš-ḫa-aš-šar-wa-an-ti-ia-an-za-an i[š-]`: the one remaining '…' is the unread x before *pa-it*.
   - No sign is lost between *pa-it*, the participle and *i[š-]*, so the other two ellipses are removed. The note says so.
5. **nakkit.** The i 31 note and the bite-and-burdens entry now give TLHdig's two candidates: *nakki-* 'wichtig' and the adverb *nakkit* 'ungestüm' (impetuously). The i 33 note points back to i 31.
6. **textual_note name forms.** `textual_note` is the transliteration-side note and is not rendered, so it stays in Hittite notation.
   - At i 5 and i 32 it said the name was "printed" Iš[ḫ]ara / Aran[z]aḫ, which was no longer true.
   - It now reads "Iš[ḫ]ara (printed Ish[h]ara in the English)" and "Aran[z]aḫ (printed Aran[z]ah in the English)".
   - Other textual_notes keep the Hittite forms unchanged.

English now changed on 8 lines in total: i 5, 21, 32, 33, 35, 36, 41, 43 (i 21, 36 and 43 in this revision).
