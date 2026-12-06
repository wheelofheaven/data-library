# Book of the Heavenly Cow, chapters 1–4: Reviewer report

Reviewer: claude-opus-5-5 acting as woh-reviewer. Date: 2026-12-05.
Scope: `chapter-1.json` … `chapter-4.json` (status `editor-review`, 1.0.0-rc1, `verificationTier` "provisional"), `source-egy-1…4.json`, `_meta.json`, `_translation-glossary.json` 1.0.0, `work/` (build note, source corrections, reader memo), the plan `plan-heavenly-cow.md`, and core ADR 0021 (3e04ff6).
This report is the only file I wrote. I edited no chapter, source or glossary file.

**Method.**
- I re-read every unit's `egy` against its `signs` string, its `uncertain` list and its fills, variants and parallels.
- I then read the English and the notes against that.
- I formed all verdicts before I opened `chapters-1-4-editor-report.md`. The section "After reading the Editor report" records what changed when I read it.
- I could not see the images (Burton, Lefébure, Naville). So where a point turns on the plate itself, I give a philological argument from the recorded signs and send the check to a human.

**Citations.**
- Copyrighted works are cited, not quoted.
- Page numbers I cannot check here are marked "(page to verify)".
- Abbreviations used below:
  - Hornung 1982 = *Der ägyptische Mythos von der Himmelskuh* (OBO 46).
  - Lichtheim, *AEL* II (1976) = "The Destruction of Mankind", pp. 197–199 (page to verify).
  - Wente 2003 = "The Book of the Heavenly Cow", in W. K. Simpson (ed.), *The Literature of Ancient Egypt*, 3rd ed. (page to verify).
  - Guilhou 2010 = "Myth of the Heavenly Cow", *UCLA Encyclopedia of Egyptology*.
  - Guilhou 1989 = *La vieillesse des dieux*.
  - Gardiner, *EG* = *Egyptian Grammar*, 3rd ed., with its Sign-list.
  - Faulkner, *CDME*.
  - *Wb* = Erman–Grapow.

## Summary verdict

| Chapter | Verdict | Blocking items |
|---|---|---|
| 1 Revolt and destruction | **approve-with-changes** | 1:7: speech frame on a doubtful fill. 1:20: ḥr vs ꞽb. Small rendering fixes at 1:1, 1:4, 1:6, 1:10, 1:16, 1:17, 1:20. 1:9: wrong glossary ref. |
| 2 Withdrawal on the cow | **approve-with-changes** | 2:20: 'his daughter' not supported by the signs. 2:25: 'rudder (?)/shrine (?)' resting on Budge. 2:13: speech frame. 2:23: the numeral 9. 2:10 and 2:24: transliteration fixes. 2:34: column boundaries. |
| 3 The new order | **approve-with-changes** | 3:3: a restoration from Seti inside a shrine `egy` (ḥn[ꜥ]). 3:10: 'house of life (?)'. 3:11: the commentary is too confident about a positional alignment. |
| 4 Invocation and closing | **approve-with-changes** | The `_meta.json` title claims more ('Thoth's praise', 'final rubric') than the signs secure. The units themselves are approved. |

- No chapter is rejected.
- No lens leakage was found in the English of any unit.
- The speculative entry is **not vetoed**. It is approved for founder sign-off with the changes listed under question 5.
- **Recommended status: `awaiting-human`.** Revise items and flags remain, and the speculative entry still needs the founder's sign-off by name.

Overall: the work is philologically serious and source-honest.
- The bracket convention is applied with real discipline.
- No Seti I wording was found in the English of any shrine unit.
- No Budge 1912 composite wording appears in the English, with one reading-level exception at 2:25 (below).
- The deliberate absences are the right calls under the oldest-witness rule: Nut-as-cow at 2:7, Thoth's ꞽsṯn at 3:10, Osiris at 3:7, ḥkꜣ at 3:6, Geb at 1:4.

The defects are the kind a provisional edition should fix before sign-off: confident English structure or vocabulary resting on a doubtful division, sign or count. They are not lens problems.

---

## 1. Does the English translate each unit's egy as it stands?

Yes, with the exceptions below.

**Shrine units (2:34, V1, V2, V4; chapters 3–4).**
- The Seti text sits in the notes, labelled "for comparison", and never in the English. I checked every shrine unit.
- 3:7 does not supply Osiris. 3:6 gives neither ḥkꜣ nor ḥqꜣ. 3:5 leaves Seti's 'father' out. 3:10 gives no 'deputy'. 4:1 has no ba litany. 4:4 leaves out 'save me' and 'east of the sky'.
- **One breach, at the transliteration level: 3:3.**
  - The `egy` has `ḥn[ꜥ] ẖr.t`. The shrine's `uncertain` list says the D36 "ꜥ of ḥnꜥ [is] expected from Seti col. 58 but not visible".
  - The square bracket therefore restores a lost sign from the other recension, and the English "And moreover" depends on it.
  - **Required:** change the `egy` to `ḥn[x] ẖr.t` or `ḥn[...] ẖr.t` and log it in `corrections`. Render it "And (?) moreover", or "… moreover". Say in the note that ḥnꜥ is a reading from the Seti parallel.

**Budge 1912.**
- No Budge sentence is in the English.
- **Exception, 2:25.** The source's own `uncertain` list says P8 "read ḥmw?" and the box sign "read kꜣr? from Budge's English, not from a secured spelling". So 'rudder (?)' and 'shrine (?)' bring Budge in at the level of the reading.
  - P8 is the oar (Gardiner, *EG* Sign-list P8, page to verify). The steering oar ḥmw is a different sign (P10). So 'rudder' is not even what P8 shows.
  - **Required:** use the house convention for an unread sign: "A bark … (an oar sign), (a shrine-shaped sign) … in it".
  - Say in the note that the readings ḥmw/kꜣr come from Budge's translation and are not used.
  - The Editor's resolution Q2.24 ("kept on the sign evidence") does not hold for 'rudder'.
- V12 (fnḏ 'nose') and 2:31/V16 ('Guardian of his going forth') follow Budge's sense. But the signs support them independently (D19?; ꞽr pr.t=f), and the notes say where Budge agrees. I accept them.

**Gaps stay gaps.** They do: Geb at 1:4 ('b[…]'), Nut's transformation at 2:7, the second field at 2:15, the stars' name at 2:16.
- **Exception, 2:34.** The English joins *nb* at the foot of W-09 to *sbꜣ* at the top of W-10 as "lord of the star (?)". These are separate caption columns. The `egy` carries no column marks, so the reader cannot see that the phrase crosses a column break.
- **Required:** put a column divider (` | `) in the `egy` and in the English of 2:34. Render "… lord | star (?) …", or keep the join but say in the note that it crosses W-09/W-10.

## 2. Middle Egyptian philology

### ddꞽt: 'red ochre' vs 'mandrakes' (1:17–18)
**Approve, inferred.**
- The modern consensus reads a red mineral (red ochre or haematite) from the Elephantine region: Lichtheim, *AEL* II (page to verify); Wente 2003 (page to verify); Hornung 1982, in the translation of the verses on the ochre (page to verify).
- See also *Wb* V, s.v. *ddj* (page to verify), and J. R. Harris, *Lexicographical Studies in Ancient Egyptian Minerals* (1961), s.v. *ddj* (page to verify).
- Budge's 'mandrakes' goes back to Brugsch's association with the Hebrew *dudaim* and is obsolete.
- The context supports the mineral reading: the substance is ground (nḏ), it comes from Abu, and it is mixed in to look like blood.
- 'Inferred' is honest. Because the consensus is so strong, 'direct' would also be defensible, so the conservative label is acceptable.
- Keeping '(ddꞽt)' visible is good practice.

### rmṯ 'men and women'
**Approve, direct.**
- In every Seti writing the signs show the man and the woman determinatives (A1+B1 / B1+A1 + Z3). So the rendering translates both the word and its written form.
- It is not a lens choice. The founder may still prefer 'people' or 'humankind' as a matter of style (Lichtheim: 'mankind').
- The note at 1:9 on the pun *rmṯ*/*rmyt* ('tears') is standard and correctly says that the line itself does not mention tears.

### The Eye of Ra / Hathor / Sakhmet (1:4, 1:12–15, 1:23–25)
**Approve.**
- At 1:4 *ꞽrt* is written D4 + uraeus (I12 X1 Z1). That is the Eye as the uraeus goddess, so 'my Eye' with a capital is correct.
- Feminine 'she' (ḥw=s, hꜣ=s) is correct.
- 'Goes down as Hathor', with *m* of identity, matches Lichtheim and Hornung.
- The *sḫm*/*Sḫmt* pun at 1:15 is standard.
- Leaving *šbbt (?)* untranslated is honest. Most modern translations print a word here ('mash' or similar), but the copy-text group (D58 D58 N37)(Z9 X1) is not secured.
- *ꞽmꜣtꞽ*/Imau at 1:24 is standard, and the identification of Imau with Kom el-Hisn is standard (Gardiner, *Ancient Egyptian Onomastica* I, page to verify).
- Minor point: the glossary says "Sakhmet follows the founder's brief". That is fine; Sekhmet is equally standard.

### The Heh gods (2:18–19, 2:22, V2, V4)
**Approve the rendering.**
- C11 + plural = Ḥḥw. 'The Heh gods' avoids both 'millions' and Budge's 'props'.
- In Seti's vignette the eight Heh figures holding the legs match the glossary (Hornung 1982, vignette description, page to verify).
- **Glossary defect.** `hehu-heh-gods-heavenly-cow` lists BHC-WOH-1:9 in `appliesTo`, and 1:9's `glossaryRefs` include it. But the *ḥḥ=ꞽ* at 1:9 is the verb *ḥḥꞽ* 'seek' (Faulkner, *CDME*, s.v. *ḥḥꞽ*, page to verify; *Wb* III, s.v. *ḥḥj* 'suchen', page to verify), which the English correctly renders "I am seeking". **Required:** remove 1:9 from the entry and from the unit's refs.

### Nun (1:4, 1:6, 1:9–10, 2:4–6, 3:2)
**Approve.** One English form for Nnw and Nw is right.
- 1:4: *ḥnꜥ ẖr nṯr=ꞽ Nnw*, 'together with my god Nun', is a defensible construal. Budge's time-clause reading is noted.
- The corrected ẖr (T28 D21) is right for the sign.
- Note for the record: in New Kingdom texts the group T28+D21 also writes the particle/preposition *ḫr*, so "ẖr = under" is not automatic (Černý–Groll, *A Late Egyptian Grammar*, on *ḫr*, section to verify).
  - At 1:18 *ꞽst ẖr ḥnwt* ("while the maidservants …") is exactly such a case: the English does not say 'under', and that is right.
  - **Recommend** a sentence in `source-corrections.md` saying the change records the sign group and does not decide the lexeme.

### Iunu and Abu
**Approve.**
- Iunu = Heliopolis, and *Ḥwt-ꜥꜣt* = the Great Mansion of Heliopolis: both standard.
- Abu = Elephantine: standard. Writing 'Abu (?)' because the signs are not secured is exemplary.
- W-03's *ḥqꜣ ꞽwnw šmꜥ* = 'ruler of Southern (Upper-Egyptian) Iunu', i.e. Thebes. This is correctly kept in the note as part of Tutankhamun's nomen.
- **Required at 1:6.** The source `uncertain` list says the group (O6 O29 X1) is "read Ḥwt-ꜥꜣt" with doubt, and the unit is low confidence (Naville only). But the English 'the Great House' has no (?). Add (?).

### The stars passage (sbꜣw; 2:16, 2:23, 2:33, V5)
**2:16: revise the note.**
- The English "… stars, … stars" rests on N14 Z2 read ideographically as *sbꜣw*.
- But in col. 40 each N14 Z2 follows a group that was not read: "(N5 M17)(N5 M17)" and "(G43 N24?)".
- N14 is also the determinative of named star-words, and Budge's *akhekh(u)* is one of those. Such words (*ꞽḫꜣḫw* and the like, *Wb* I, page to verify) are written with N14 Z2 as determinative.
- So the note's statement that "Budge's *akhekha* stars are not in the copy text as read" is true of the reading, but it hides a live possibility: the 'stars' may be the determinatives of an unread star-word.
- **Required:** mark 'stars (?)' in the English, or say in the note that N14 Z2 may be the determinative of the preceding unread group.

**2:23, "Nine stars".**
- The signs are N14 Z2 (Z2 Z2): a plural sign plus a quadrat of two stroke-groups.
- Read that way, the numeral could be 6, with Z2 as the plural of *sbꜣw*, as easily as 9.
- The confident "Nine" needs the stroke count checked on the Lefébure plate. **Required:** 'Nine (?) stars' until a human confirms nine strokes in a 3×3 arrangement.

**2:33 and V5.** Approve: 'star' and 'star, at rest (?)' are appropriately hedged.

### Vignette captions (V1–V19)
**Approve overall.**
- V1 *nfr nfr nfr* is TUT-primary and secure.
- V2/V4: the shrine's ḥḥ captions are paired by physical order, and the record says so honestly.
- V3 'Horus (?)' for a lone G5 is acceptable with the note that it may be part of the figure.
- V6 *ḥr.t* 'the sky' is correct (Faulkner, *CDME*, s.v. *ḥrt*, page to verify).
- V10 'your portion (?)' (*ḫrt*) is defensible.
- V12 and V16: see section 1.
- V13 and V19 '…' are correct.
- **Minor:** V9 'Me (?)' for *wꞽ* (G43 M17) needs a note. It is the dependent pronoun, and as a caption it is odd. Say so, or render '…'.

### Other philological points (unit by unit)

**1:1.**
- *m-ḫt wnn=f m nsyt* is rendered "after he had been in the kingship". The English pluperfect suggests that the reign had ended.
- *m-ḫt* + *wnn=f* means 'after he came to be / was' (Gardiner, *EG* §§ on *m-ḫt* + sḏm=f, page to verify). Modern translations read Ra as still reigning.
- **Revise:** "after he had come to be in the kingship" or "when he was in the kingship".
- *m ḫt wꜥt* 'together' is approved (Faulkner, *CDME*, s.v. *ḫt*, page to verify).

**1:4.**
- "Bring to him his court" + 1:5 "with him" makes an awkward double 'him'. *ꞽn n=f* has a reflexive dative.
- **Revise:** "Let him bring (?) his court" + "with him", or keep it and note the reflexive dative (Gardiner, *EG* §§ on the 'dative of advantage', page to verify).

**1:7 (fill, Naville, low).**
- The English opens a direct speech, "[“Bring to me … these gods …”]", on the transliteration *ꞽn n=ꞽ n ꞽ‹?› nn nṯrw*.
- The signs of col. 6 are (W25 N35) A1 N35 M17 (G43 X1) … nn nṯrw. They are equally compatible with the narrative passive *ꞽn.ꞽn.tw nn nṯrw*, 'then these gods were brought'. That is the construction the same scribe uses at 1:16 (*ꞽn.ꞽn.tw nn ꞽpwt[...]*) and 1:17 (*ꞽn.ꞽn.tw n=f nn ddꞽt*).
- The next words, "before his Majesty" (col. 7, *bꜣḥ ḥm=f*), also fit narrative, not speech.
- **Required:** drop the quotation marks. Render "[… brought (?) … these gods […] these gods …]" or simply "[… these gods […] these gods …]". Refer the word division to a human check on Naville pl. A.
- Also give *Sktt?* at 1:17 in transliteration ('the *sktt* (?)') rather than as the English name 'Sektet (?)', which a reader will take for the solar bark *sktt*.

**1:10.**
- "he sits" for a bare *ḥms* in Nun's address to Ra.
- In direct address an imperative ('sit …') is the natural reading, as in the modern translations of this line.
- **Revise:** "sit (?) …".
- "Your Eye shall be against" for circumstantial *ꞽw ꞽrt=k r* is better as "when your Eye is against" (minor).

**1:16.**
- "Like the wind (?) of the body" is a weak rendering. *šwt* 'shadow, shade' is regularly written with the feather (H6) in the New Kingdom (*Wb* IV, s.v. *šwt* 'Schatten', page to verify; Faulkner, *CDME*, s.v. *šwt*, page to verify).
- 'To run like a body's shadow' is the idiom of the modern translations. *šwt* does not mean 'wind'.
- **Revise:** "like the shadow (?) of a body", and change the note.

**1:20.** See the escalations.
- Also: "where men and women were slain" for *smꜣ rmṯ ꞽm* puts a tenseless infinitive in the past. The slaughter was still to come.
- **Revise:** "to slay men and women there" or "where men and women are slain".

**1:22.**
- "Filled with water" for *m mw*: *mw* is 'water, liquid', and the liquid is the beer just poured (1:21).
- Approve the English, but add a note.
- This also matters for the speculative note, which says "the fields are flooded with beer" while the English says 'water'. Make the two consistent.

**2:12.**
- The note says *smꜣ* "can be 'unite' or 'slay' … 'united (?)' follows Budge".
- But the col. 37 signs include F36 (lungs and windpipe), the sign of *smꜣ* 'unite' (Gardiner, *EG* Sign-list F36, page to verify). 'Slay' would be written with T30/U1 as at 1:9.
- **Revise the note:** 'united' rests on F36, not on Budge. Keep the (?) because the unit is Naville-only.

**2:13 (fill).**
- "[the Majesty of this god: “The heart (?) toward (?) …”]" sets up a speech with no verb of speaking in the fill.
- *ꞽb r* + infinitive is also the idiom 'wish to' (Faulkner, *CDME*, s.v. *ꞽb* 'heart, wish', page to verify), so "the Majesty of this god wished (?) to …" is at least as good.
- **Required:** no colon and no opening quote. Render "[the Majesty of this god … (ꞽb r) … them … me (?), see (?)] me …". Put both construals in the note.

**2:20.**
- The note says "The copy text has *sꜣt=f*, 'his daughter'", and the English builds a contrast with Budge ('a father carrying a son') on it.
- But the signs are (B1 I9): the seated woman + f, with no G39. Two lines earlier, in the same unit and col. 43, this scribe writes *sꜣt* as (G39 X1).
- B1 alone does not secure 'daughter'.
- **Required:** "… (a woman sign) … on … his head" or "his … (?)". Say in the note that the group is B1 + f without the pintail.
- Also fix the grammar of "my son carrying (?) by his father" to "my son carried (?) by his father".

**2:31 and 2:32.** Approve.

**3:1.**
- The `egy` writes *Ḏḥwtj* with *j*. Everywhere else the book uses LUT *ꞽ*. **Fix** to *Ḏḥwtꞽ*.
- The English closes the speech after "Geb.”". In the Seti parallel the column-final Geb belongs to the narrative ('Geb was brought'). Using Seti for structure would be an import, but closing the quote is itself a structural choice.
- **Recommend:** "saying […] … Geb …" with the quotation left open, plus a note.

**3:10.**
- "house of life (?)" composes the institution *pr ꜥnḫ* out of O1 + a doubtful S34? (`uncertain`: "(S34? N35)").
- In a Thoth passage that collocation leads the reader. **Revise:** "house (?) … life (?)".
- *sbꜣ.t?* (Z1 N14 X1): note that N14 also writes *dwꜣ* (morning, Duat), as an alternative.

**3:11.**
- The commentary says flatly that "the shrine puts the king into the text … inside a speech where Seti I has no royal name".
- The S-right block is aligned by position only ("no run of three words is matched"). So "where Seti I has no royal name" assumes the alignment.
- **Revise:** "If the positional alignment holds, …", and allow that S-25 may be a royal speech or framing rather than Cow text.
- The English itself is properly hedged.

**3:13.**
- "In Seti I's tradition the two figures are Eternity (*nḥḥ*) and Everlastingness (*ḏt*)". Approve, but cite it (Hornung 1982, vignette 2, page to verify), since no Seti caption was read for this book.

## 3. Is the 'provisional' labelling honest enough?

Largely yes, and better than most first editions.
- The 1:1 intro note states the reading limits plainly ("about half of the shrine's text is illegible …", "the English says no more than the signs show").
- The marks are used consistently.
- Low-confidence units are labelled.
- The units with confident English on a weak reading are the ones flagged above:
  - 1:6: Great House, no (?).
  - 1:7: speech frame.
  - 1:16: 'wind'.
  - 2:13: speech frame.
  - 2:16: 'stars'.
  - 2:20: 'daughter'.
  - 2:23: 'Nine'.
  - 2:25: 'rudder', 'shrine'.
  - 2:34: 'lord of the star'.
  - 3:3: 'And'.
  - 3:10: 'house of life'.
- After those fixes, every confident English word rests on a medium or high reading, or carries (?).

**Smaller points.**
- `bracket-convention-heavenly-cow` says "(2 units in ch. 1–2: 1:7, 2:13, and the head of 2:10)", which lists three. Fix the count.
- The source file of 1:20 is internally inconsistent: its `variants` entry says "Lefébure stands", but its `egy` follows Naville (*ꞽb?*). See the escalations.

## 4. Do the chapter titles match the witnesses?

**Chapter 1**, "Revolt and destruction: Ra's council, the Eye of Ra, the ochre beer and the reprieve". **Matches.**
- The plotting is at 1:9 (*kꜣ.n=sn mdt r=ꞽ*), the council at 1:4–10, the Eye at 1:4/12, the ochre beer at 1:17–21, and the reprieve at 1:23.

**Chapter 2**, "Withdrawal to the sky: Ra's weariness, Nut and Shu, the Heh gods, and the cow and its captions". **Matches.**
- Dropping 'Nut becomes the cow' is right.
- 'The cow' is secured by *ꞽḥt* in the rubric at 2:21.

**Chapter 3**, "The new order: Geb and the serpents, Thoth summoned". **Matches.**
- Dropping 'deputy' is right.
- 'The new order' is the conventional scholarly label (after Brugsch 1881, *Die neue Weltordnung*). It is an editor's heading, not a reading, which is acceptable.

**Chapter 4**, "Invocation and closing: the shrine's last columns, Thoth's praise, and Seti I's final rubric". **Revise.**
- 'Thoth's praise' rests on 4:3, where both the verb and *ꞽꜣw* are doubtful ("gives (?) praise (?)").
- 'Final rubric' rests on the position of Seti 93–95 and on Budge's sense. The 4:6 note itself says this sense "cannot be checked on the project's reading". Rubrication (red ink) is not recorded.
- 'Invocation' is secured only by the Seti parallels to 4:1–2 (positional).
- **Proposal:** "Closing columns: the shrine's last columns, a Thoth passage, and Seti I's last columns", or keep "Invocation and closing" with "(after the Seti I parallel)" in the chapter note.

**Consistency.** `_meta.json` carries long titles and `chapter-N.json` carries short ones ("… 2 — Withdrawal on the cow"). Make sure the reader shows one form only.

## 5. Lens discipline under ADR 0021: the two speculative notes (1:23, 2:7)

**Decision: no veto. Approve both notes for founder sign-off, with the changes below.**

**What holds.**
- Both notes are apparatus-only, labelled "(speculative)", and outside the English.
- Both state ADR 0021's framing correctly: the parent-civilization hypothesis is the object of inquiry, and the Raëlian reports are "one source …, not its authority".
- Both name the required irreducible differences:
  - 1:23: "the destroyer is the Eye of the sun god Ra … the book is a myth of the solar cycle and of kingship (Hornung 1982; Guilhou 2010)".
  - 2:7: "Ra is the sun god and his ascent becomes the sun's daily course … hands rule on earth to others …".
- The lexical evidence they cite is real: the council, the Eye, the reprieve by beer, the withdrawal on Nut's back, Shu and the Heh gods under her.

**Required changes.**

1. **1:23, Atrahasis.** The note lists "a destruction halted by the creator himself" among the features that "invite comparison with … Atrahasis". In Atrahasis the two roles belong to different gods: Enlil decrees the destruction, and Enki saves Atrahasis against the council's will. The cause also differs: the noise of humankind there, a plot against the king here. Add this as a difference, so that the note does not imply a feature the Mesopotamian text lacks.
2. **1:23, 'flooded with beer'.** Make this consistent with the English of 1:22 ('water (mw)'). For example: "the fields are flooded with the poured beer (*mw*, 'liquid', 1:22)".
3. **Both notes need a canon citation.** The reviewer charter requires a book code and chapter for Raëlian claims. Cite the passages on the decision to destroy humankind and on the spared remnant, and on the creators' withdrawal afterwards. For example: Raël, *The Book Which Tells the Truth* (TBWTT), chapter 2, the Flood section (chapter and section to verify against the house edition).
4. **2:7, placement.** The note describes the ascent on Nut's back. In this unit, what Nut becomes is in a lacuna, and 'on her (?) back' is doubtful. Add "on the evidence of the book as a whole (2:7, 2:17, 2:19, 2:21 and the vignette)", or move the note to 2:17 or 2:19.
5. **2:7, one more difference.** In the Raëlian reports the withdrawal is a policy of a group of creators. Here it is the old age and weariness of a single king-god (2:2, 2:4; Guilhou 1989 on divine old age). Add this, together with the kingship transfer, which is already in the note.

The `comparative-destruction-and-withdrawal-heavenly-cow` entry is honest about going beyond any source. The Editor's offer to drop the notes from a Provisional book is a legitimate founder option. I see no philological reason to require it.

## 6. Is every claim_type in the overlay glossary honest?

| Entry | Claim type | Verdict | Citation / reasoning |
|---|---|---|---|
| bracket-convention | direct | approve (fix the "2 units" count) | Editorial method, described accurately |
| ra / nut / shu / tefnut / geb / nun / thoth | direct | approve | Names are explicit in the signs. Seb→Geb is standard (Gardiner, *EG* Sign-list G38, page to verify) |
| eye-of-ra-hathor-sakhmet | direct | approve | Explicit in 1:12, 1:14 and 1:15; Lichtheim, *AEL* II (page to verify) |
| rmt-men-and-women | direct | approve | A1+B1 determinatives in the signs; Faulkner, *CDME*, s.v. *rmṯ* |
| ddit-red-ochre | inferred | approve | Lichtheim; Wente 2003; Harris 1961 (pages to verify) |
| iunu, abu-elephantine, egyptian-place-names | direct | approve; add (?) to 'Great House' at 1:6 | Standard identifications (Gardiner, *Ancient Egyptian Onomastica*, page to verify) |
| hehu-heh-gods | direct | **revise** | Remove 1:9 (*ḥḥꞽ* 'seek', Faulkner, *CDME*; *Wb* III, page to verify) |
| ba-and-baw | direct | approve | Žabkar, *A Study of the Ba Concept* (SAOC 34, 1968); Borghouts 1982 on *bꜣw* |
| heka-magic | direct | approve | Ritner, *The Mechanics of Ancient Egyptian Magical Practice* (SAOC 54, 1993) |
| ankh-wedja-seneb | direct | approve | Gardiner, *EG*, on the l.p.h. formula (§ to verify) |
| nswt-bity | direct | approve | Gardiner, *EG*, royal titulary excursus (page to verify) |
| m-ht-wat-together | direct | approve | Faulkner, *CDME*, s.v. *ḫt* (page to verify); Lichtheim |
| rekhyt-common-folk | direct | approve | Gardiner, *Ancient Egyptian Onomastica* I, on *rḫyt* (page to verify) |
| sdrt-hqt-sleeping-beer | direct | approve | *sḏr* 'lie down, sleep', Faulkner, *CDME* |
| sekhet-hetep-field-of-rest | inferred | approve | The pun on *ḥtp* is in the text. 'Field of Offerings' is the usual name; keeping the transliteration is honest |
| hfaw-serpents | direct | approve | I14 determinative; Faulkner, *CDME*, s.v. *ḥfꜣw* |
| djet-neheh-everlastingness | direct | approve; cite the Seti pairing | Hornung 1982 (page to verify) |
| nebkheperura-royal-framing | direct | **revise the rationale** | The name identification is direct. The clause "at S-25 the shrine puts the king inside the Cow text where Seti I has no royal name" depends on a positional alignment and should be worded as inferred, or hedged as at 3:11 |
| itn-disk | direct | approve | *ꞽtn* 'disk', Faulkner, *CDME* |
| thoth-deputy-not-on-shrine | direct | approve | A recorded absence, accurately described |
| comparative-destruction-and-withdrawal | speculative | approve-with-changes (see question 5); founder sign-off by name still required | The lexical evidence is real (the units listed). The differences are stated, with the additions in question 5 |

No entry needs `downgrade-claim-type`.

## 7. The Editor's escalations

**BHC-WOH-1:20 (face vs heart; Lefébure vs Naville). Agree that it must be escalated. My recommendation is B: read ḥr.**
- Under the house rule, Lefébure is the copy text and Naville fills only the gutter columns. The source's own `variants` entry already says "Lefébure stands".
- The same divergence recurs at col. 32, where Lefébure's D2 must be right: *ḥr psd* 'on the back' cannot be *ꞽb psd*. That points to a systematic difference in Naville's drawing of D2, not to a real heart-jar.
- Philologically, (D2 Z1) is the normal writing of the preposition *ḥr*. 'men and women, heart (?) toward (?)' gives no sense, while a prepositional *ḥr* after *rmṯ* does.
- **Required (flag-for-human):** a person checks Lefébure pl. XV col. 21 against Naville pl. A. If D2 is confirmed, change the `egy` to *ḥr?* with a logged correction, and render it "men and women, from (?) …" or "(ḥr) …".
- Budge's 'protect … against her' stays out of the English either way.

**BHC-WOH-2:10 (the fill bracket). Agree with the Editor's English (A). On the transliteration, I go further: option C.**
- The col. 35 sign string begins with Z2. Those are the visible plural strokes of *rmṯ*, whose phonetic signs and determinatives end col. 34 (D21 V13 B1 A1).
- Nothing is lost, so `[rmṯ]` misuses the lacuna bracket. It is a restoration in the very notation that should mean 'lost'.
- **Required:** re-transliterate the fill head as `‹w›` or `-w`, with a note: "plural strokes completing *rmṯ*, col. 34". Log it in `corrections`.
- The Naville plate check only needs to confirm the Z2.

**BHC-WOH-2:24 (T28 without D21). Agree with option A: change it to ẖr.**
- T28 is the phonogram *ẖr* with or without its D21 complement (Gardiner, *EG* Sign-list T28, page to verify; Faulkner, *CDME*, s.v. *ẖr*, spellings, page to verify).
- The English already reads 'under'.
- Extend the authorization, add entry 13 to `source-corrections.md` and to the source `corrections` array, and give the validator the correction map, as the Editor proposes.
- Add the caveat from question 2 (Nun): the correction records the sign group and does not decide the lexeme.

## 8. Lens-leakage flags

**None.**
- The English of all 102 units reads as a scholarly rendering of the signs.
- 'Men and women', 'the Heh gods', 'red ochre', 'might (bꜣw)' and 'disk' are lexical choices with glossary support, not interpretation.
- Lens material appears only in the two labelled speculative notes.

## After reading the Editor report

- I read `chapters-1-4-editor-report.md` only after forming the verdicts above.
- It changed **no verdict**.
- It confirmed two disagreements:
  - Q2.24: the Editor kept 'rudder (?)/shrine (?)' "on the sign evidence". The `uncertain` record says they came from Budge, and P8 is not the steering oar.
  - Q2.19: the Editor kept 'his daughter' "as written". The signs lack G39.
- The Editor's request that the founder choose a style for *rmṯ* is noted. I treat it as style, not accuracy.

## Status recommendation

**`awaiting-human`.**
- Blocking before sign-off:
  - the revise items at 1:7, 2:13, 2:20, 2:23, 2:25, 3:3 and 2:34;
  - the plate checks at 1:20 (D2 vs F34), 2:23 (the stroke count) and 2:10 (Z2 at the head of col. 35);
  - the founder's sign-off by name on the speculative entry.
- The remaining items are minor rendering and note fixes, listed by unit above.
