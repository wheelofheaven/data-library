# Chapter 1 Reviewer Report: Enūma eliš Tablet I:1–162

Reviewer: claude-opus-5-5 acting as woh-reviewer. Date: 2026-12-05.
Under review: `chapter-1.json` 1.0.0-rc1 (status `editor-review`), `source-akk-1.json`, overlay glossary 1.1.0, central glossary 6.5.0.
Order of work: I re-read every line against `source-akk-1.json` (translit, fills, referee confidence). I checked King 1902 and Langdon 1923 in the project's OCR (`round/enuma1/dl/luzac12.txt`, `langdon.txt`) and formed all verdicts below. Only then did I open `chapter-1-editor-report.md`. Changes made after reading it are listed in section 7.
Precedent: the reviewerReport in chapter-4/5/6.json (2026-12-02) and the sign-off package.
Note on citations: Lambert 2013, Talon 2005, Kämmerer–Metzler 2012 and Lambert 1997 are cited from memory by tablet and line. I have not checked the page numbers against the books. Every page number given here is marked "verify". CAD citations are given by volume and lemma.

## 1. Verdict

**Approve with changes.** Recommended status: **`awaiting-human`**. There are 2 lines flagged for a human, 4 lines to revise, and the glossary needs 2 revisions and 2 human decisions. None of these blocks a "1.0.0" Tablet I once the changes below are made.

Summary:
- The English stays within what the copy-text lines and their labelled fills hold. I found no case where an English word rests on King 1902 or Langdon 1923 without a listed witness.
- I counted 0 lens-leakage flags in the English.
- I agree with all eight departures from King/Langdon on the signs (I:10, 11, 26, 54, 61, 66, 121, 124). Three of them need note fixes.
- At I:162 the line should be read *im-tuk* "your venom", the modern standard reading. I give a recommended English below.
- At I:81–82 I recommend "Ashur", but this is the founder's call.

| | Count |
|---|---|
| Lines approve / revise / flag-for-human | 156 / 4 / 2 |
| Glossary entries reviewed | 10 (6 new overlay, 2 spot-checked extended, central melammu, speculative VI entry) |
| Glossary approve / revise / flag-for-human / downgrade | 5 / 2 / 2 / 1 (partial, by split) |
| Lens-leakage flags | 0 (one advisory at I:61) |

## 2. Check 1: copy text, fills, nothing imported from the composites

I checked mechanically that every bracketed English word has a `fills` record. Seven lines have fills but no bracketed English (I:24, 46, 47, 49, 74, 76, 152, 157, 162). In each case the fill is too broken to translate, or it only confirms the copy text. Leaving those fills out of the English is correct.

The Editor removed several King restorations: "May" at I:156, King's *labiš* at I:103, and *uṣṣip* at I:91. The removals are right, and each restoration now appears only in the notes. Damaged-but-readable signs are translated as ordinary text, which follows the convention.

The Neo-Babylonian copy-text runs (I:27–30, 107, 115–127) are labelled as such. I:123–127 are labelled after the referee's K.8524 row recount, and I checked that recount against the anchors given (an DINGIR.DINGIR at I:128, na-zar-bu-bu at I:131, pul-ḫa-ta at I:137). It holds.

## 3. Check 2: the eight departures from King 1902 (disputed lines)

I verified King's and Langdon's wordings in the OCR:
- King: I:11 "Ages increased"; I:26 "And Tiamat roared"; I:54 "His knees [became weak(?)], they gave way"; King l. 101 = I:121 "they will smite(??)"; King l. 104 = I:124 "unto the tempest".
- Langdon: I:61 "a curse (having power over) all things"; I:66 "whose manly parts frightfully he severed", with Langdon's text reading ku-u-ru at the line end.

The Editor characterises each of them accurately.

| Line | Copy text | Verdict | Basis |
|---|---|---|---|
| I:10 | {d}laḫ-mu {d}la-ḫa-mu šu-ta-pu-u₂-šu-nu iz-zak-ru (KAR 118) | **revise (note only)** | The English is right. The note's grammar is not. *šu-ta-pu-u₂* does not need "the initial *u-* not written". It is an ordinary Št stative 3 m. pl. of *wapû*, *šutāpû* "they were made manifest", after which *šunu izzakrū* "they were named" begins. The standard text has the Št preterite *uštāpû*, not "a form of *šūpû*". Please correct both statements. The partner reading (CAD Š/3 s.v. *šutāpû*) is correctly offered. Cite CAD A/2 s.v. *apû* (*wapû*) Št; Lambert 2013, Tablet I line 10 (pp. 50–51, verify); Talon 2005, I 10. |
| I:11 | a-di-⸢ma⸣ ir-bu-u₂ i-ši-ḫu | approve | Modern editions read *adi irbû išīḫu* as growing up and growing tall: Lambert 2013, I 11; Talon 2005, I 11; Foster, *Before the Muses* (3rd ed. 2005), I 11. King's "Ages" is obsolete. Cite CAD Š/2 s.v. *šiāḫu*. For "until/while", see CAD A/1 s.v. *adi* (conj.). |
| I:26 | Kiš fill u₃ ti-amat šu-qam-mu-mat | approve | *šuqammumu* "to be silent" (CAD Š/3 s.v.). Lambert 2013 and Talon 2005 at I 26 both have silence, not roaring. |
| I:54 | uš-ba-am-ma bir-ka-a-šu u-na-aš-šak ša-a-šu | approve | Lambert 2013, I 54, and Kämmerer–Metzler 2012, I 54, have the sitting and kissing (who kisses whom is ambiguous, as the note says). Cite CAD N/2 s.v. *našāqu*. |
| I:61 | ib-šim-ma uṣ-rat ka-li u₂-kin-⸢šu⸣ | **revise (note only)**; also the lens advisory in section 8 | "Design" is a dictionary sense (CAD U/W s.v. *uṣurtu*, "drawing, design, plan", including the magic drawing). The next line names Ea's *tû* "spell" (I:62), and several modern translators render a magic drawing or circle here (Heidel, *The Babylonian Genesis*, 1951, I 61; Speiser, ANET; cf. Talon 2005, I 61). The note should state that the incantatory sense is likely in this context and is the major alternative. Mentioning only Langdon's "curse" is not enough. The English can stay. |
| I:66 | {d}mu-um-mu ut-la-tuš da-la-biš ⸢ku⸣-[x x] | **revise (note only)** | The English is acceptable with its (?) marks. The note should add three things. (a) Other witnesses, followed by Langdon's own text, continue *ku-u-ru*, which is best taken as *kūru* "stupor, daze" (CAD K s.v. *kūru* B). (b) So the lost word does not need a verb of cutting at all. (c) As far as I know, modern editions give a dazed or limp Mummu, not a mutilation (Lambert 2013, I 66; Talon 2005, I 66; verify the exact renderings). The word stays a gap in the English, because KAR 117 does not have it. Cite CAD D s.v. *dalāpu*; CAD U/W s.v. *utlu*. |
| I:121 | ⸢ḫu⸣-⸢um⸣-mu-ra e-na-tu-u₂ (BM 66885) | approve | *ḫummuru* "crippled, shrunken" (CAD Ḫ s.v. *ḫummuru*). *ēnātu* "eyes". Lambert 2013 at I 121 likewise has the gods' eyes. King's own copy has these signs. |
| I:124 | a-na za-ki-ku šu-⸢uk⸣-[...] | approve | *zaqīqu* "wind; phantom; nothingness" (CAD Z s.v.). "To the wind" keeps the idiom open. Optional: add "nothingness" to the note. |

## 4. Check 3: the Assyrian recension (I:78, 81–84, 89, 101)

The facts in the I:81 note are correct:
- the Aššur copies put AN.ŠAR₂ where the Babylonian copies have {d}AMAR.UTU;
- Lahmu and Lahamu replace Ea and Damkina;
- the Marduk pun survives at I:101–102, which shows the substitution was mechanical.

Two further sources should be cited: W. G. Lambert, "The Assyrian Recension of Enūma Eliš", in H. Waetzoldt and H. Hauptmann (eds.), *Assyrien im Wandel der Zeiten* (CRRAI 39; HSAO 6, 1997), 77–79 (verify pages), and E. Frahm, "Counter-texts, commentaries, and adaptations", *Orient* 45 (2010), 3–33. Luckenbill 1921 alone is too thin. Langdon 1923's introduction has "Ansar (Asur)", so "Langdon renders 'Ašur'" should be checked against his translation of I:81 before it is printed.

**On the name: flag-for-human. My recommendation is "Ashur".** Reasons:
1. The overlay rationale says "Anshar" renders "what the tablet writes" and "Ashur" decides the identification. That contrast is false. Both are readings of the same two signs. In Sargonid-period Aššur and Nineveh texts, AN.ŠAR₂ is the ordinary spelling of the god Aššur. In this slot, on a 7th-century Aššur tablet, "Ashur" is the reading an Assyrian scribe would give.
2. "Anshar" makes the English say that the grandfather of I:12 is born again in the Apsû. The redactors meant their national god, with Anšar's genealogy given to him. Lambert 1997 and Frahm 2010 describe the recension as putting Aššur in Marduk's place.
3. Keep "Anshar" for the primordial god at I:12, 15 and 19, where the context is the theogony. The note at I:81 then says: written AN.ŠAR₂, the same signs as Anshar's name at I:12; the Assyrian theology identified the two; the Babylonian copies have Marduk.

"Anshar" is still defensible if the founder prefers it. In that case keep the note, but cut "as written" and "Anshar is therefore born twice" and replace them with: "The recension gives Aššur the genealogy of Anshar; read literally, the English shows Anshar born a second time."

The segment label should follow the ruling. The chapter label and the immutable source label may differ; record the difference in the chapter.

## 5. Check 4: I:162 (IM.TUK) and the gipāru entry

**I:162: revise.**

The two signs IM and TUK are to be read syllabically, *im-tuk*, "your venom" (*imtu* + *-ka*). That is the reading of the current critical editions for the refrain at I:162 = II:48 = III:52, 110: Lambert 2013, I 162 (verify page); Talon 2005, I 162; Kämmerer–Metzler 2012, I 162. It is also under CAD I/J s.v. *imtu* (verify). The line runs *imtuk kitmuru magšaru lišrabbib*, "may your massed venom make the mighty one weak". *Lišrabbib* is Š of *rabābu* "to be weak, slack" (CAD R s.v. *rabābu*).

The logogram readings are a pre-KAR stage of scholarship: King's *nāʾid* ("whoso is exalted") and Langdon's *gašru* (whose own note, "*gašru* is the most probable rendering of IM-TUK, but *kabtu* is a possibility", shows it is a guess). Escalation 2 treats the two analyses as equally balanced. They are not.

The copy text also supports this reading. 81-7-27,80 ends ma-ag-ša₂-⸢ra⸣. The *-a* is accusative, so *magšaru* is the object here, "the mighty one", and not "strength". See CAD M/1 s.v. *magšaru*.

Recommended English: **"[Your venom], [massed], [let it] […] the mighty one(?)!”**
- [Your venom] comes from IM.TUK on K.3938 and BM 93015.
- [massed] comes from *kit-mu-ru* on BM 93015. K.3938's *ina kit-*[…] gives "in (its) massing". Choose one wording and name the other in the note.
- [let it] comes from ⸢liš⸣- on BM 93015.
- *rabbib* is lost on every witness, so it stays "[…]".

Note: the source translit writes "IM.TUK (for nāʾid/gašru)". The source file cannot be changed now, so record "im-tuk" as an open check for the next source revision. In the notes, render the signs as *im-tuk*. Remove I:162 from the cruxes entry (see section 6).

**gipāru (I:6 "[reed-bed]", I:77 "gipāru"): approve, inferred.**
CAD G s.v. *gipāru* and AHw s.v. *gipāru* both give the sacred-residence sense and a sense of a field or pasture of reeds in literary use. The pairing with *ṣuṣû* and *kiṣṣurū* makes a reed sense defensible. Translators differ: Heidel has "reed hut", others "meadow" or "pasture"; see Lambert 2013, I 6, for his choice (verify). Inferred is the honest label.

Optional: "reed hut" fits *kiṣṣurū* "knotted, matted" better than "reed-bed", and would avoid two marsh words in one line. Put it in the note at least.

I:77, the untranslated "gipāru": approve.

## 6. Check 6: claim_type of the overlay entries, and the vetoes

| Entry | Type | Decision | Citations / reasoning |
|---|---|---|---|
| `tablet-i-readings-on-the-copy-text-enuma-elish` | direct | **revise: split** | Direct is honest for I:11, 26, 54, 121 and 124, where modern editions agree (Lambert 2013; Talon 2005), and for I:61 as a dictionary sense. It is not honest for I:10 and I:66. There the entry itself marks the sense (?), and no consensus backs the chosen analysis. Move I:10 and I:66 into a new **inferred** entry, or downgrade the whole entry to inferred. Add the I:61 magic-drawing alternative to the rationale. |
| `tablet-i-cruxes-kept-untranslated-enuma-elish` | direct | **revise** | Direct ("this is unsecured") is fine. Remove I:162: *im-tuk* is the standard reading (section 5). Correct "IM.TUK (gašru/nāʾidu)": King read *nāʾid*, Langdon *gašru*. Cite CAD I/J s.v. *imtu* and CAD K s.v. *karru* (for I:152). |
| `assyrian-recension-anshar-and-lahmu-enuma-elish` | direct | **flag-for-human** | That the recension exists and that the substitution was made is direct (Luckenbill 1921; Lambert 1997; Frahm 2010). The rendering choice needs the founder's ruling (section 4). Whatever the ruling, fix the "as written" wording. |
| `gipar-u-reed-bed-and-sacred-residence-enuma-elish` | inferred | approve | Section 5. CAD G, AHw s.v. *gipāru*. |
| `mummu-epithet-of-tiamat-and-mummu-the-minister-enuma-elish` | direct | approve | CAD M/2 s.v. *mummu*. Keeping the epithet untranslated, rather than adopting one disputed sense, is the honest choice. Talon 2005 and Lambert 2013 at I 4 also do not use "chaos". |
| `birth-of-the-new-god-vocabulary-tablet-i-enuma-elish` | direct | approve | Dictionary senses (CAD M/2 *melammu*; CAD I/J *ilūtu*, *ilittu*; CAD N/1 *nabnītu*). The uncertain items (I:88, 100) carry (?). |
| `fill-notation-witness-filtered-enuma-elish` (extended with (?)) | direct | approve | The (?) rule is applied consistently. I spot-checked 13 of the newly marked words. |
| `divine-and-temple-names…`, `body-of-tiamat…` (karšu "mind") (extended) | direct | approve | For *karšu* "mind, inner self" in the idiom, see CAD K s.v. *karšu*. |
| Central `melammu-radiant-aura-akkadian-cross-corpus` (already in 6.5.0) | direct | **approve; no veto** | CAD M/2 s.v. *melammu*; AHw s.v. *melammu*. "Splendour" is neutral, and the rationale excludes any physical or technological reading. |
| `vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish` | speculative | **no veto on substance; flag-for-human to re-voice; downgrade not needed** | Still accurate: the lexical evidence (*lullû*, blood, the lost *ib-*[x], *dullu*), the canon references and the stated differences, as I verified on 2026-12-02. Not compliant with ADR 0021: the voice. See section 7. |

## 7. Check 5: lens notes and ADR 0021; the VI:20 note and the VI:33 entry

**I:156 note: approve.** It frames the identification as a working hypothesis under test, says the line does not state it, and says what the line does show. That meets the charter: what the source reports is kept apart from the proposed explanation. It is the only lens note in Tablet I.

**VI:20 and VI:33: I agree with the Editor's flag.** Both were signed off before ADR 0021 (2026-12-05). Both state the identification in the project's own voice: "In the Wheel of Heaven frame the Anunnaki are the Elohim"; "the great gods of Mesopotamia are the Elohim". The charter requires three things these notes lack:
- a hypothesis must not be presented as settled;
- the Messages are a source, not the authority;
- agreement between texts is not independent corroboration, and the strongest competing explanation must be stated.

These are the only notes in the book that conflict with the ADR. I recommend the wording below. I have not edited the files.

VI:20, recommended:
> **Wheel of Heaven note** (interpretive; not part of the translation). The project investigates the hypothesis that the Anunnaki of Mesopotamian tradition preserve a memory of a human-like parent civilization, the one the Raëlian Messages call the Elohim (working hypothesis, framework claim woh-claim-0002). The line does not state this. It shows a council of gods judging one of their own, and the English keeps the Babylonian name.

VI:33, recommended (the note and the entry's wohChoice/rationale should match):
> **Wheel of Heaven reading** (speculative; not part of the translation). Under the hypothesis noted at VI:20, the project asks whether this passage preserves a memory of humankind being made by such a civilization. The Messages report the makers creating "a man like ourselves, artificially" (TBWTT-2:25), in their image (TBWTT-2:26–27), and "scientifically" (ETTMTTP-3:218). The comparison is an analogy, not independent support. The motif of gods making humans from divine substance to bear the gods' toil is shared within Mesopotamian tradition (Atra-ḫasīs I, Enki and Ninmaḫ), which accounts for it without any outside event. The differences are basic: in the Messages no maker is killed and the motive is not relief from toil (VI:8, 36). The tablet names only blood, and its verb of making is lost. This reading supplies neither.

The entry's rationale should likewise replace "with the identity of the Anunnaki and the Elohim taken from the project's framework" with "under the working hypothesis woh-claim-0002". Its claim_type stays speculative. This changes a signed-off text, so the founder must authorize it. The central Anunnaki entry needs the same re-voicing; that is open check 3 of the pilot, and I agree with the Editor's proposal.

## 8. Lens-leakage check (English only)

There are no flags. "Design" (I:61) and "the shrine of designs" (I:79, GIŠ.ḪUR.MEŠ) are dictionary renderings, and *uṣurtu*/GIŠ.ḪUR is "plan, design" in the standard lexica. Even so, a reader who knows the project could take "design" as leaning towards a designer reading. That is why I require the I:61 note to give the magic-drawing alternative (section 3). The English itself can stay. "Splendour" (melammu), "the four winds", "created" for *banû* (N) and "Anshar/Ashur" carry no lens.

## 9. Other line verdicts (approve, with one-line reasons)

- **I:1–9, 12–21: approve.** The theogony follows KAR 162/118 and K.5419c fills. "The earth(?)" at I:2 is properly marked (CAD A/2 s.v. *ammatu*). I:5 [waters] and I:7–8 fills are labelled.
- **I:22–25, 27–30: approve.** The cruxes kiš(?) and ibbūtu(?) are honest. The Kiš NB copy text is labelled. I:23 and I:44 *karšu* "mind" are correct in the idiom (CAD K s.v. *karšu*).
- **I:31–53: approve.** These lines rest on the middle strip of 81-7-27,80, with K.3938, K.7871, KAR 315 and 317 as fills. Brackets match the fills. Variants (*e-pi-ta*, *ni-ḫi-iṭ*) are kept in the notes, not merged.
- **I:55–60, 62–65, 67–80: approve.** These follow KAR 117 lines. I:68 *melammu* is "splendour". I:72 *ṣerretu* "lead-rope" is right (CAD Ṣ s.v. *ṣerretu*). I:76 "they assigned" (plural *ūaddû*) is acceptable, with the singular option in the note.
- **I:78, 83, 84, 89: approve, subject to the section 4 ruling.** Lahmu and Lahamu are as written.
- **I:85–104: approve.** The (?) marks at I:87, 88, 92, 98 and 100 are honest. I:101 "Māri-iaʾūtu" is kept as a pun, which is correct. I:102 "Shamash" is right.
- **I:105–161: approve.** The NB and Aššur fragments are rendered as preserved. I:107, 119, 129, 136, 142 and 151 stay "[…]". I:141 Lahamu(?), I:143 fish-man(?) (*kulullû*, CAD K s.v.) and I:148 Qingu(?) are rightly marked. I:146 "ten" against the Babylonian "eleven" is noted. I:152 "karru(?)" is approved as a crux. I:156 is covered in section 7.

## 10. Requests to the Editor (required changes)

1. **I:162:** English → "[Your venom], [massed], [let it] […] the mighty one(?)!”". Rewrite the note on *im-tuk*. Remove the line from the cruxes entry. Record im-tuk as an open check for the source translit.
2. **I:10:** fix the note's grammar (Št stative *šutāpû*; standard *uštāpû*).
3. **I:61:** add the magic-drawing alternative and the I:62 context to the note.
4. **I:66:** add *ku-u-ru* / *kūru* "stupor" and the modern renderings to the note.
5. **`tablet-i-readings…`:** split, so that I:10 and I:66 are inferred.
6. **I:81–82, the recension entry and the segment label:** apply the founder's ruling. Whatever the outcome, cut the "as written" contrast and add Lambert 1997 and Frahm 2010.
7. **VI:20 note, VI:33 note and the speculative entry:** re-voice per section 7. This needs the founder's authorization because the texts are signed off.
8. **Housekeeping, agreeing with the Editor's open items:** update `_meta.json` for chapter 1, and remove the stale cuneiform statement from translatorNote.

## 11. Agreement with each Editor escalation (after reading the report)

| Escalation | My view |
|---|---|
| 1. AN.ŠAR₂ | **Partly disagree.** It is rightly escalated, and the note's facts are right. I recommend "Ashur", because "as written" applies equally to both readings (section 4). |
| 2. I:162 IM.TUK | **Disagree that the readings are balanced.** The Editor's leaning (B, *im-tuk*) is right, and the standard editions settle it. The case ending of the copy text's *magšara* also supports it. Revise rather than wait for a specialist. |
| 3. I:66 | **Agree** with the English. I add *kūru* to the note. |
| 4. I:10 | **Agree** with the English. The note's grammar needs fixing, and the entry should become inferred for this line. |
| 5. gipāru inferred | **Agree.** "Reed hut" is an optional improvement. |
| 6. Cruxes | **Agree**, except I:162, which leaves the list. |
| VI:20 / VI:33 flag (ADR 0021) | **Agree.** Recommended wording in section 7. |
| melammu central | **Agree.** Approve; already present in central 6.5.0. |

Adjustments after reading the Editor's report: none to the verdicts. Reading it confirmed that the Editor had also seen the *im-tuk* reading, and that the VI:20/VI:33 flag lay outside his brief.

## 12. Report block for `chapter-1.json` (non-approve verdicts; all other lines approve as in section 9)

```json
{"reviewer":"claude-opus-5-5 acting as woh-reviewer","reviewedAt":"2026-12-05T00:00:00Z",
 "verdicts":[
  {"refId":"ENUM-WOH-I:10","status":"revise","citations":["CAD A/2 s.v. apû (wapû) Št","CAD Š/3 s.v. šutāpû","Lambert 2013, Enūma eliš I 10"],"reasoning":"English right; note must analyse šu-ta-pu-u₂ as Št stative šutāpû (no unwritten u-) and give the standard form as uštāpû."},
  {"refId":"ENUM-WOH-I:61","status":"revise","citations":["CAD U/W s.v. uṣurtu","Heidel 1951, I 61","Talon 2005, I 61"],"reasoning":"'design' defensible; note must give the magic-drawing sense, likely given tû 'spell' at I:62."},
  {"refId":"ENUM-WOH-I:66","status":"revise","citations":["CAD K s.v. kūru B","CAD D s.v. dalāpu","Langdon 1923 I 66 (ku-u-ru)","Lambert 2013, I 66"],"reasoning":"English acceptable; note must add kūru 'stupor' for the lost word, so no verb of cutting is needed."},
  {"refId":"ENUM-WOH-I:162","status":"revise","citations":["CAD I/J s.v. imtu","CAD M/1 s.v. magšaru","CAD R s.v. rabābu","Lambert 2013, I 162","Talon 2005, I 162","Kämmerer–Metzler 2012, I 162"],"reasoning":"IM.TUK = im-tuk 'your venom' in the critical editions; copy-text magšara is accusative. English: '[Your venom], [massed], [let it] […] the mighty one(?)!'"},
  {"refId":"ENUM-WOH-I:81","status":"flag-for-human","citations":["Lambert 1997, CRRAI 39 (HSAO 6), 77–79","Frahm 2010, Orient 45, 3–33","Luckenbill 1921"],"reasoning":"AN.ŠAR₂ is the Sargonid spelling of Aššur; recommend 'Ashur' with the note; 'Anshar' defensible but 'as written' is a false contrast."},
  {"refId":"ENUM-WOH-I:82","status":"flag-for-human","citations":["as I:81"],"reasoning":"Follows the I:81 ruling."}],
 "glossaryReview":[
  {"glossary_id":"tablet-i-readings-on-the-copy-text-enuma-elish","status":"downgrade-claim-type","citations":["Lambert 2013","Talon 2005","CAD Š/3 s.v. šutāpû","CAD U/W s.v. utlu"],"reasoning":"Split: I:10 and I:66 to inferred; rest direct."},
  {"glossary_id":"tablet-i-cruxes-kept-untranslated-enuma-elish","status":"revise","citations":["CAD I/J s.v. imtu"],"reasoning":"Remove I:162 (im-tuk is the standard reading); correct King nāʾid / Langdon gašru."},
  {"glossary_id":"assyrian-recension-anshar-and-lahmu-enuma-elish","status":"flag-for-human","citations":["Lambert 1997","Frahm 2010"],"reasoning":"Rendering needs the founder's ruling; fix the 'as written' rationale."},
  {"glossary_id":"vi-anthropogony-as-mesopotamian-memory-of-the-elohim-woh-reading-enuma-elish","status":"flag-for-human","citations":["core ADR 0021 and independent-inquiry charter","TBWTT-2:25–27","ETTMTTP-3:218"],"reasoning":"Lexical evidence still accurate (no veto); voice states the identification as fact. Re-voice as a hypothesis with the competing explanation (section 7)."},
  {"glossary_id":"gipar-u-reed-bed-and-sacred-residence-enuma-elish","status":"approve","citations":["CAD G s.v. gipāru","AHw s.v. gipāru"],"reasoning":"Inferred is honest."},
  {"glossary_id":"melammu-radiant-aura-akkadian-cross-corpus","status":"approve","citations":["CAD M/2 s.v. melammu"],"reasoning":"Neutral dictionary rendering."}],
 "lens-leakage-flags":[]}
```
