# Chapter 4 Editor Report

Etana, the Nineveh version, Tablet III: K 3651 + K 8578, K 19530 + Rm 2, 454 + 1879-07-08, 180, 1882-03-23, 6, K 8563, 1879-07-08, 43, with within-version fills from K 2606, Rm 522, 1883-01-18, 489 and K 3651 + K 8578; 130 lines in 10 segments.
Copy text: J. Novotny's Oracc transliteration (CC0), unchanged, copy-checked blind by two checkers and a referee on R. F. Harper's public-domain hand copies (BA 2, 1894) where they exist; tier Provisional.
Editor pass: 2026-12-18, claude-opus-5-5 (editor).

- Chapter: `chapter-4.json`, now `1.0.0-rc1`, status `editor-review`. Central glossary pinned at `6.5.0` (not modified). Overlay `_translation-glossary.json` `1.3.0` → `1.4.0`.
- Editorial questions: 55 of 55 resolved; the open points are escalated below. The array is now empty.
- Notes: `notes.official` written on all 130 lines. A note covers whichever of these apply:
  - the lexical point;
  - *Tablet.* (the copy-check result: signs Harper draws beyond the edition, signs the copy does not show, unchecked K 19530 signs, or the unchecked-line label);
  - *Earlier editions.* (Harper's footnotes; King 1898 where the English follows or departs from him; 19 lines);
  - *Fill from the same version.* (tablet and line of the duplicate, with its check status);
  - *Duplicate.* (parallel Nineveh lines that do not fill);
  - *Other versions (comparison only).* (13 lines), quoting VAT 10137 and VAT 10291 from Novotny's CC0 Oracc JSON with tablet and line; each quote was checked string by string against the JSON;
  - *Colophon.* (12 lines).

  `commentary` stays unused, as in chapters 1–3.
- English changed on 12 lines, each governed by an overlay entry (below).
- Segment labels corrected on 8 of 10 segments, in `chapter-4.json` and `source-akk-4.json` alike. Only the `label` strings changed: `source-akk-4.json` with the labels removed is identical to the original, as JSON and as text.
- `parallel_other_version` kept. Each inverted pointer was checked against `chapter-3.json`: all 11 chapter 4 lines carrying pointers match chapter 3's pointers, ebl_line and basis, and no chapter 3 pointer is missing (Rm 522 14′, cited in chapter 3, is a fill of K 19530 + o? 6′, which carries the pointer).
- Not touched: chapters 1–3, `source-akk-3.json`, `_meta.json`, the central glossary. Nothing committed.

## Speculative entries requiring sign-off

None.
No overlay entry carries an Elohim reading or vehicle vocabulary, and none is `speculative`.
The central `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` entry is attached through an overlay extension (`direct`) at two lines only (below).

---

## Decisions that changed the English

| refId | Draft | Now | Entry |
|---|---|---|---|
| SBN o 1 | … his mouth [and] (to) [Shamash], [his lord], […] | … his mouth [and] [Shamash], [his lord], […] | fill-notation (ch. 4 clause 1) |
| SBN o 9 | … […] [(to) Etana(?)] [he spoke]: | … […] [he spoke to him]: | fill-notation (clause 4), eagle vocab |
| SBN o 11 | … […] [(to) the eagle] [he spoke]: | … […] [to the eagle] [he spoke]: | eagle vocab |
| SBN o 14 | the burden(?) […] | the disgrace(?) […] | nineveh vocab |
| SBM o? 4′ | the land, how […] | the land, how(?) […] | nineveh vocab |
| SBM o? 6′ | he raised(?) him, and | he raised(?) him(?), and | fill-notation (clause 2) |
| SBK r? 7 | Its door I pushed open(?) … | Her door I pushed open(?) … | nineveh vocab |
| SBM r? 16′ | he put (his) side(?). | he put (his) arm(?). | nineveh vocab |
| SBM r? 17′ | his weight(?) was heavy(?). | his weight(?) irtaḫi(?). | nineveh vocab, fill-notation (clause 6), edition-readings |
| SBM r? 20′ | Observe the sea, its sides(?) bitri(?). | Observe the sea, look at(?) its sides(?)! | nineveh vocab |
| SBM r? 22′ | he lifted him up, and | he lifted him(?) up, and | fill-notation (clause 2) |
| SBH r 10′ | […] my palace I set up. | […] my palace I placed (it). | colophon-formulae |

Reasons, in short:

- **o 1.** The catchline on K 2606 is a within-version fill. But the edition reads no *ana* there, and the verb that would govern Shamash is lost, so '(to)' was a reading, not idiom. Harper's copy of K 2606 seems to show a-na; that is reported in the note.
- **o 9.** The name on 1879-07-08, 43 o 1 has lost its first sign ([...]-⸢ta⸣-na). The founder's rule covers one lost sign inside a word, not a lost first sign, so the name is a gap. The dative -šu of *izakkaršu* is rendered, since no addressee is translated.
- **o 11.** The 'to' comes from the same dative suffix, inside the fill. It is no longer a supplied '(to)'.
- **o 14.** pil-ta = *pišta* 'disgrace', with the Babylonian change of š to l before a dental (*ultu*, *altakan*). This fits '[establish a name for me]'. *biltu* would need PI read as bil, and these tablets write *biltu* bi-lat.
- **o? 4′.** *kī* before a lost word is marked (?), as in chapter 3 ii′ 7′. This tablet has *kī mīni* 'like what' at o? 7′.
- **o? 6′, r? 22′.** 'Him' rests on unchecked K 19530 signs (the (?) rule below).
- **r? 7.** -sa is the feminine suffix, and *bītu* is masculine.
- **r? 16′.** *idu* is 'side' and 'arm'. 'He put (his) side upon his side' gave one English word for two body parts. The parallel *kappu* is already 'wings' for the eagle and 'hands' for Etana.
- **r? 17′.** 'Was heavy' followed King's ir-ta-bi, but the edition reads ir-ta-hi. The English follows the edition, and the unidentified verb is given in transliteration.
- **r? 20′.** bit-ri is *bitri*, the Gt imperative of *barû* 'to look at closely'. It parallels *ṣubbi* in the same line.
- **SBH r 10′.** *ukīn* in the colophon is 'I placed (the tablet)'. 'I set up' could be read as building the palace.

---

## Label changes (chapter-4.json and source-akk-4.json)

| Segment id | Was | Now |
|---|---|---|
| `plant` | Etana and the eagle before the flight: the plant of birth; 'come, my friend … Ishtar' | The eagle and Etana speak: 'my friend, give me … [the plant of birth]', 'show me(?) … [the plant of birth]'; 'come, my friend … with Ishtar, the mistress' |
| `ascent-1` | The first ascent: Etana takes hold of the eagle; one, two, three double-hours; the land and the sea shrink | 'Upon the feathers of my wings'; one, two, three double-hours, 'he raised(?) him(?)'; the wide sea as big as a cattle-pen, then as a trough(?); 'I do not see(?) the land' |
| `fall` | 'My friend, I will not go up to heaven'; the fall: dropped one, two, three double-hours, the eagle catches him | 'My friend, I will not go up to heaven … let me go off to my city(?)'; one and two double-hours he dropped him(?), and the eagle fell and caught him; a third double-hour […]; 'to the ground' |
| `return-obv` | After the fall: Etana reaches his city and his house; the plant of birth | 'He reached his city and his house'; 'to Etana he spoke'; the plant of birth |
| `dream-2` | The second dream: the gates of Anu, Enlil and Ea and of Sin, Shamash, Adad and Ishtar; the house, the woman with a crown on a throne, lions beneath; Etana wakes trembling; the eagle: 'come, let me carry you to heaven' | A first-person account: the gate of Anu, Enlil and [Ea(?)] and the gate of Sin, Shamash, Adad and [Ishtar]; a house, her door, one(?) seated inside, a crown, a throne, Ishtar, lions beneath the throne; 'I started up, and I was frightened'; the eagle: 'come, let me carry you [to heaven]' |
| `ascent-2` | The second ascent: three double-hours, the land a garden, the sea a gardener's ditch; arrival at the gate of Anu, Enlil and Ea | 'Upon my breast put …'; one, two, three double-hours he lifted him; 'the sea has turned to water(?)', 'to the ditch of a gardener(?)'; after they had gone up to the heaven of Anu(?), through the gate of Anu, Enlil and Ea they passed(?) |
| `end` | The end of Tablet III (broken) | K 3651 + K 8578 rev., the last lines before the ruling that ends the text (broken): 'the gods', 'his rival' |
| `colophon-1879-07-08-43` | 1879-07-08, 43 rev. after the ruling: Ashurbanipal colophon | 1879-07-08, 43 rev. after the ruling: colophon ('the scribal art(?)', 'I collated(?)', '… my palace I placed (it)') |

Why the labels changed:
- "Etana takes hold", "shrink" and "the land a garden" are not written. In `ascent-2` the land is "[…]" (r? 24′); the garden plot is in the first ascent (o? 5′).
- "The second dream", "the woman" and "Etana wakes" are not written either. No dream word is legible, the noun after *ištēt* is lost, and the waking is in the first person.
- "To heaven" in `dream-2` is a fill, so it is now in brackets.
- "Ashurbanipal" is the Editor's identification and moved to the notes.
- "Before the flight", "after the fall" and "the first/second ascent" place the pieces by eBL's reconstruction.

Unchanged: `return-rev` ("1882-03-23, 6 rev.: broken") and `after-ruling-k3651` (says no more than the English).

**Not changed (structural, for the founder):** the segment **ids** `ascent-1`, `fall`, `dream-2` and `ascent-2`, and their **episode** codes (E4–E8, eBL's reconstruction). The ids say "ascent" and "dream", but they are stable keys, as `dreams-vat10291` was in chapter 3.

---

## The (?) rule for unchecked signs (Q20)

Recorded in `fill-notation-edition-dependent-etana`, chapter 4 clause (2), and in `translation.fillConvention`.

1. **Whole line unchecked.** This covers lines that could not be checked on any image as a whole: 1882-03-23, 6; K 3651 rev.; 1879-07-08, 43 rev.; and fills from 1883-01-18, 489 and from K 3651 rev.
   - The line is labelled once, by its `copy_check` and the *Tablet.* note.
   - Its words take (?) only for a doubtful reading or sense, as for unchecked lines in chapter 3.
2. **Specific unchecked signs in a checked line.** This covers:
   - the K 19530 line-ends;
   - K 8563 r? 2 and r? 8;
   - signs the copy does not show although the edition reads them, such as K 3651 + K 8578 o 3 ⸢at⸣.

   The English word or idiomatic phrase whose identity rests on those signs takes (?). A pronoun rendered as a separate English word counts as a word ('him(?)'). A preposition or possessive shares the (?) of its phrase ('to my city(?)', 'on his wings(?)').
3. **No (?)** where the unchecked signs are only an ending, enclitic -ma or a suffix of a word that the checked signs already fix (o? 10′ lu-ut-tal-lik; r? 18′, 23′ iz-zak-kar(-šu₂); r? 19′ i-ba-aš₂-ši).

Results:
- o? 6′ 'raised(?) him(?)'
- o? 7′ 'what is it like(?)'
- o? 8′ 'see(?)'
- o? 9′ 'my eyes(?)'
- o? 10′ 'to my city(?)'
- o? 11′, 13′ 'him(?)'
- o? 12′ 'on his wings(?)'
- r? 20′ 'look at(?)'
- r? 21′ 'water(?)'
- r? 22′ 'him(?)'
- r? 25′ 'spoke(?)'
- r? 26′ 'is(?)'
- K 8563 r? 2 'he(?)', r? 8 'one(?)'
- SBN o 3 'fledglings(?)'

---

## Where the ascent entry is attached (Q22)

The overlay extension `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` (`direct`, extends central 6.5.0) is attached at these lines:

- **K 19530 + Rm 2, 454 + 1879-07-08, 180 o? 10′.** *ul ēli ana šamê*, 'My friend, I will not go up to heaven'. The line is negated. The words are on the part Harper copied, and the checkers confirmed them.
- **r? 28′.** *ištu ēlû ana šamê ša Anim*, 'After they had gone up to the heaven of Anu(?)'. Harper-checked.

It is not attached at these lines:
- K 8563 r? 16. 'To heaven' is only a fill from r? 10′ of the other tablet, and the verb is *našû* 'carry'.
- r? 29′. The gate of Anu, Enlil and Ea is reached, but heaven is not named.
- The stages of the flight.
- Chapters 1–3.

The English keeps 'go up to heaven', and the entry's 'ascent to heaven' names the motif only. The extension, the `scope-and-lens-etana` clause and the notes carry no Elohim reading and no vehicle vocabulary.

---

## Resolution of the 55 editorial questions

| # | refId | Resolution | Entry |
|---|---|---|---|
| 1 | SBN o 1 | Catchline accepted as a within-version fill; **'(to)' dropped**; ⸢IMIN⸣ untranslated; a-na on Harper's K 2606 copy in the note | fill-notation, utu ext. |
| 2 | o 3 | Kept 'fledglings(?)' (⸢at⸣ not on the copy); plural as at o 8 | nineveh vocab, fill-notation (2) |
| 3 | o 5 | Kept gap (lost first sign); Harper's drawn sign and n. 2 in the note | fill-notation (4) |
| 4 | o 7 | Kept 'At the command of Shamash, the warrior(?)' | nineveh vocab |
| 5 | o 9 | **Changed**: name a gap, '[he spoke to him]' | fill-notation (4), eagle vocab |
| 6 | o 10 | Kept '[…] you came […] [you]' | nineveh vocab |
| 7 | o 14 | **Changed**: 'the disgrace(?)' (*pišta*) | nineveh vocab |
| 8 | o 15 | Kept 'He left(?)'; 1st person noted; VAT 10291 r 4′ quoted | nineveh vocab, later-versions |
| 9 | o 12 ff. | Kept 'the plant of birth'; chapter 3's 'that of giving birth' explained (no noun there); VAT 10291 r 5′ quoted | nineveh vocab, later-versions |
| 10 | o 16 | Kept | nineveh vocab |
| 11 | o 18–19 | Kept gaps; '[the mountain(?)]' (KUR-a, complement -a favours *šadâ*) | nineveh vocab |
| 12 | o 21 | Kept 'circled(?)'; doubled ṣ noted for the Assyriologist | nineveh vocab, cruxes |
| 13 | o 24–25 | Kept 'the mistress'; construct possibility noted | nineveh vocab |
| 14 | o 26 ff. | 'side' for the eagle, 'arm' for Etana (**r? 16′ changed**); feathers of the wings; breast; put | nineveh vocab |
| 15 | o 30 | Kept '[…] one double-hour […]'; the fill is not shown, because iš-ten spells out the primary's numeral and does not fill [x x] (escalated: source field) | fill-notation (1) |
| 16 | o? 2′ | Kept | nineveh vocab |
| 17 | o? 3′ | Kept 'A second [double-hour]'; untranslated numeral 1 noted; 'cattle-pen' | nineveh vocab |
| 18 | o? 5′ | Kept 'has turned to a garden plot'; VAT 10137 ii′ 11′ quoted | nineveh vocab, later-versions |
| 19 | o? 6′ | Kept 'a trough(?)'; **'him(?)' added** under the (?) rule | nineveh vocab, fill-notation (2) |
| 20 | K 19530 policy | Rule set (above) | fill-notation (2) |
| 21 | o? 10′ | Kept 'I will not go up to heaven. Set the path(?)…'; preterite form and alternatives for the Assyriologist | nineveh vocab, cruxes |
| 22 | ascent entry | Attached at o? 10′ and r? 28′ (above) | ascent ext., scope |
| 23 | o? 11′, 13′ | Kept 'he dropped him(?)' | nineveh vocab |
| 24 | o? 14′ | Kept gap | fill-notation (4) |
| 25 | o? 15′, 18′ | Kept gaps | fill-notation (4) |
| 26 | o? 17′ | Kept 'A measure(?)' | nineveh vocab, cruxes |
| 27 | o? 19′ | Kept; the note says 'that of' implies a lost noun (perhaps 'heart'), not supplied | nineveh vocab |
| 28 | SBC | Kept as drafted; the line-level label carries the unchecked status | nineveh vocab, fill-notation (2) |
| 29 | K 8563 r? 3 | Kept, including '[we passed]' for the present in a narrated dream | nineveh vocab |
| 30 | r? 4 | Kept | fill-notation |
| 31 | divine names | Overlay name convention only; central Adad and An–Enlil–Nudimmud entries not attached (scoped to other texts) | names ext. |
| 32 | r? 6 | Kept | nineveh vocab |
| 33 | r? 7 | **Changed**: 'Her door' | nineveh vocab |
| 34 | r? 8 | Kept 'one(?)'; feminine *ašbat* and *ištēt* in the note | nineveh vocab, fill-notation (2) |
| 35 | r? 9 | Kept; DU₃ MUŠ₂ fill untranslated | nineveh vocab |
| 36 | r? 10 | Kept | nineveh vocab |
| 37 | r? 12 | Kept, with the alternative construction in the note | nineveh vocab |
| 38 | r? 15 | Kept '[My friend], make clear(?)'; ⸢MAŠ₂⸣ a gap | nineveh vocab, edition-readings |
| 39 | r? 15′–16′ | 'hands(?)' kept; **'arm(?)'** at r? 16′ | nineveh vocab |
| 40 | r? 17′ | **Changed**: the edition's ir-ta-hi in transliteration, 'irtaḫi(?)'; King's reading in the note | nineveh vocab, edition-readings |
| 41 | r? 19′ | 'See' / 'Look' kept distinct | nineveh vocab |
| 42 | r? 20′ | **Changed**: 'look at(?)' (*bitri*) | nineveh vocab |
| 43 | r? 21′ | Kept; *emēdu* as the alternative to King's *lamādu* | nineveh vocab, edition-readings |
| 44 | r? 24′ | Kept gap; King's 'girdle' not followed | edition-readings |
| 45 | r? 27′ | Kept; Harper's extra sign in the note (could change the phrase) | nineveh vocab, edition-readings |
| 46 | r? 28′ | Kept 'they' (form ambiguous; plural from context, in the note) | nineveh vocab, ascent ext. |
| 47 | r? 29′ | Kept | nineveh vocab |
| 48 | r? 30′ | Kept gap; Harper's ta (Etana) in the note | fill-notation (5) |
| 49 | r? 31′ | Kept; both fills named with line and status | fill-notation |
| 50 | SBN r 11′ | Kept 'He saw' (Assyrian *ēmur*, 3rd person) | nineveh vocab |
| 51 | SBN r 7′′ | Kept 'his rival'; -kiš (Kish?) in the note only | nineveh vocab |
| 52 | colophon | 'the scribal art(?)' kept, justified by the stem rule (stem and ending preserved); **'I placed (it)'** at r 10′; formula in the notes only | colophon-formulae |
| 53 | parallel_other_version | Kept; every pointer checked against chapter-3.json | later-versions |
| 54 | labels | 8 labels corrected (above) | — |
| 55 | title | Kept as drafted; escalated | — |

---

## Unresolved editorial questions / items for the founder

### The (?) rule for unchecked signs (Q20)

**Decision taken:** the rule above.

**Why escalating:** this is a new convention that sets how much of the K 19530 edge is marked. Please confirm. The alternatives were to mark every word on unchecked signs, or to mark none and rely on `copy_check`.

### The ascent entry at a negated line (Q22)

**Decision taken:** attached at o? 10′ ('I will not go up to heaven') and r? 28′.

**Options:**
- A: both lines.
- B: r? 28′ only.

**Why escalating:** attaching the motif entry to a refusal is defensible, because the entry governs the phrase and the English shows the negation. But it is a judgement on how the lens apparatus is linked.

### `ETANA-WOH-SBN:o.30`: the Rm 522 fill (source field)

**Issue:** `witness_secondary` in `source-akk-4.json` records Rm 522 6′ iš-⸢ten⸣ as supplying the edition's [x x] before 1.KASKAL.GID₂. On the evidence, iš-ten is Rm 522's spelling of the numeral that K 3651 writes as 1, and Harper's copy shows clean surface in part of the [x x] slot.

**Decision taken:** the fill is not shown in the English, and the note explains why. The source field is not changed, as instructed.

**For the founder:** correct the `position` of that `witness_secondary` record (or drop it) in `source-akk-4.json`.

### `ETANA-WOH-SBN:o.9`: probable 'Etana' left as a gap

The founder's interior-sign ruling is applied strictly to a lost first sign on the duplicate. Please confirm. The alternative is '[Etana(?)]'.

### `ETANA-WOH-SBM:r.17'`: a word given in transliteration

'irtaḫi(?)' is the first untranslated Akkadian word in this book's English. The alternatives were:
- a gap (but nothing is lost);
- King's 'was heavy(?)' (against the edition).

Please confirm the device (fill-notation clause 6).

### Segment ids and episodes

The ids `ascent-1`, `fall`, `dream-2` and `ascent-2` and episodes E4–E8 are unchanged; the labels no longer say "dream" or "second ascent". A rename is the founder's call, as it was for `dreams-vat10291`, together with the plan text (`plan-etana.md` R3.1–R3.2 uses the same terms).

### Title (Q55)

The title is kept: "Etana, the Nineveh version, Tablet III — the plant of birth, the flight on the eagle and the fall, a second dream, and the gate of Anu, Enlil and Ea". "Flight" and "a second dream" name episodes as eBL reconstructs them; neither word is legible on these tablets.

**Alternative:** "Etana, Tablet III from Nineveh — the plant of birth, the eagle and the fall, the gate of Anu, Enlil and Ea".

### Stale fields in `source-akk-4.json` (not touched)

- `source.method` still says "copy_check pending".
- `witness_primary` for K 19530 + Rm 2, 454 + 1879-07-08, 180 still says "Harper line numbers to be confirmed by the checkers". The referee has confirmed and corrected the concordance (`check3/decisions.md`).

These need updating at publication.

### Overlay versioning

The overlay was bumped to 1.4.0, as instructed. As with 1.2.0 and 1.3.0, existing entries received appended chapter 4 clauses and SB refIds, and no earlier text, decision or refId was changed or removed: each old field is a prefix of the new one, and each old `appliesTo` is a prefix of the new list. A strict reading of the rule (modification = major) would give 2.0.0; the founder rules.

### `_meta.json`

Not touched. It needs chapters 2–4 at publication.

### For the Assyriologist (sense not secured; marked (?) or argued in the note)

Entries: `nineveh-tablets-vocabulary-etana` (`inferred`), `colophon-formulae-nineveh-etana` (`inferred`), `lexical-basis-pending-assyriologist-review-etana`.

**Lexicon:**
- **o 14 pil-ta:** *pišta* (š > l) or *biltu*.
- **o 21 iṣ-ṣu-da-[…]:** the doubled ṣ.
- **o? 10′ *ul ēli*:** refusal, past or modal; *šukun kibsu*.
- **o? 17′ *nikkas*.**
- **o? 19′ *itarrak* and the lost noun.**
- **r? 9 *ruṣṣunat* with AGA.**
- **r? 17′ ir-ta-hi**, and the division of bi-lat-su.
- **r? 20′ *bitri*.**
- **r? 21′ li-mid-da:** *lamādu* or *emēdu*.
- **r? 28′ *ēlû*:** singular or plural.

**Signs to collate:**
- the K 19530 line-ends (o? 6′–15′, r? 18′–26′);
- K 8563 r? 1–2 and r? 8 (1⸢et⸣);
- Rm 2, 454 + r? 27′ (one sign more than the edition) and r? 32′ (Harper "du oder tum" against ⸢kip⸣);
- K 2606 r iv 3′ (a-na before {d}UTU);
- the unchecked lines of 1882-03-23, 6, K 3651 rev., 1879-07-08, 43 rev. and 1883-01-18, 489.

**Lexical basis:** no dictionary was consulted directly, and the Oracc files are unlemmatised.

---

## Glossary changes for review

### Central glossary

None. The central glossary (6.5.0) is not modified.

### Per-translation overlay (`etana-woh/_translation-glossary.json` 1.3.0 → 1.4.0)

**Added:**
- `nineveh-tablets-vocabulary-etana` (claim_type: `inferred`): the vocabulary of the Nineveh tablets and the lexical decisions above. 101 lines.
- `colophon-formulae-nineveh-etana` (claim_type: `inferred`): colophon words translated as written; the formula is named in notes and never used to fill. 12 lines.
- `human-ascent-to-heaven-adapa-etana-enoch-elijah-cross-corpus` (overlay extension of the central entry, claim_type: `direct`): attached at o? 10′ and r? 28′ only. 2 lines.

**Modified (chapter 4 clauses appended, ETANA-WOH-SB refIds attached; chapters 1–3 decisions and refIds unchanged):**
- `fill-notation-edition-dependent-etana` (`direct`): chapter 4 clauses (1)–(8): within-version fills including the K 2606 catchline; the (?) rule for unchecked signs; the stem and interior-sign cases; signs Harper draws beyond the edition; a read but unidentified word in transliteration; no ⟨ ⟩; no fills across versions. 130 lines.
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (extension, `direct`): [word] for Nineveh fills. 127 lines.
- `dingir-prefix-prose-drop-convention` (extension): {d} before Etana and the gods. 17 lines.
- `sumerian-proper-name-transliteration-convention` (extension): Anu, Enlil, Ea, Sin, Adad, Ishtar; the central Adad and An–Enlil–Nudimmud entries not attached. 18 lines.
- `utu-shamash-sun-god-justice-divinity-cross-corpus` (extension): Shamash at o 1, o 7, K 8563 r? 5. 3 lines.
- `edition-readings-against-older-editions-etana` (`direct`): Harper 1894 footnotes; King 1898 followed or not. 19 lines.
- `eagle-and-etana-vocabulary-etana` (`direct`): the speech formula and the resumptive -šu. 24 lines.
- `cruxes-kept-visible-etana` (`direct`): chapter 4 list. 52 lines.
- `later-versions-comparison-only-etana` (`direct`): MA quotes; `parallel_other_version` checked. 13 lines.
- `scope-and-lens-etana` (`direct`): chapter 4 clause (translated as written, no Elohim or vehicle reading, ascent entry at two lines). 130 lines.
- `lexical-basis-pending-assyriologist-review-etana` (`direct`): Nineveh clause. 130 lines.

**No longer used in chapter 4:** `middle-assyrian-tablets-vocabulary-etana`. The draft had attached it to SB lines, and its chapter 3 content is unchanged.

**Totals:** 19 entries: 14 `direct`, 5 `inferred` and 0 `speculative`.

---

## Revisions applied after review

These were applied on 2026-12-19 from `translation.reviewerReport`, which is unchanged.
They are also recorded in `translation.revisionsAfterReview`.
Status stays `awaiting-human`, the version stays `1.0.0-rc1` and the overlay stays at 1.4.0.

- **`ETANA-WOH-SBK:r.5` (the Reviewer's revise verdict).** The English now reads "(Through) the entrance of the gate of Sin, Shamash, Adad and [Ishtar] [we passed]; […] [I and you(?)]."
  It was "… [we passed]; [I and you(?)] […]".
  1883-01-18, 489 4′ reads [...] a-na-ku u at-[x]. The loss on both tablets comes before *anāku*, and at-[x] ends the line, so the gap now stands before the fill, as at r? 4.
  The existing `fill-notation-edition-dependent-etana` entry covers this change, so no glossary entry changed. The line's note now says this.
- **`ascent-2` label.** The label now opens "'upon the feathers of my wings put …', 'upon my side put …'" (r? 12′–13′) and reads "he lifted(?) him".
  "Upon my breast" is r? 17 in `dream-2`, and the "(?)" follows r? 17′ and r? 22′.
  `source-akk-4.json` has the same label change.
- **`dream-2` label.** The label now reads "the gate of Anu, Enlil … [Ea(?)]". No "and" is written in the r? 3 gap.
  `source-akk-4.json` has the same label change.
- **`translation.fillConvention`.** The stem-rule list now has "r? 16′ 'arm(?)'" in place of "'side(?)'", which matches the English and overlay clause (3).
  The label table above records the Editor's pass as it was.

**Not changed. These two stay flagged for the founder:**
- `ETANA-WOH-SBM:r.17'`, "irtaḫi(?)", which gives a word in transliteration.
- `ETANA-WOH-SBH:r.6'`, "the scribal art(?)", where the interior loss is filed under the stem rule.

No other English changed.

**Founder ruling 2026-12-19: r 6′ gap.** `ETANA-WOH-SBH:r.6'` now reads "[…]" (was "[…] the scribal art(?)"): ṭup-⸢šar⸣-[x]-⸢ti⸣ has one lost sign inside a word that 1879-07-08, 43 does not fix elsewhere, so it is a gap, as r 8′ ba-[x]-⸢mu⸣; the note names *ṭupšarrūti* "the scribal art" as the probable word, and `colophon-formulae-nineveh-etana`, `fill-notation-edition-dependent-etana` clauses (3)–(4) and `translation.fillConvention` say the same (overlay stays 1.4.0).
