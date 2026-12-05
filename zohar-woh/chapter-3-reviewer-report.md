# Chapter 3 Reviewer Report

**Book:** Zohar (ZHR-WOH), pass 1: Idra Rabba, Sulam §§1–71 (Zohar III 127b–130b)
**Copy text:** Toronto, Friedberg MSS 5-015, fols. 263v–266v (diplomatic transcription `source-arc-3.json`)
**Reviewed:** chapter `1.0.0-rc1` (status `editor-review`), overlay `_translation-glossary.json` 1.0.0, central glossary 6.5.0 (cited entries only)
**Reviewer:** claude-opus-5-5 acting as woh-reviewer, 2026-12-05
**Order of work:** each unit's transcription (`arc`, expansions, marginalia, collation, uncertain lines) was re-read and checked against the English and the note. The overlay and the cited central entries came next. The Editor's report was opened only after the verdicts below were formed. Changes made after reading it are listed in §7.

## 1. Overall verdict: **approve-with-changes**

The chapter is careful, source-honest work. A Zohar scholar would find it defensible. The English follows the Friedberg text throughout, and it does not fall back on the Mantua / Sulam text. Received readings appear only in the notes, and doubtful letters are marked. Where the manuscript is corrupt (§§13, 18, 24, 36, 47), the English keeps it as written and the note says so. That is the right discipline under the oldest-witness rule. The technical terms are rendered in ways current Zohar scholarship accepts. The lens discipline holds:
- there is no `framework` label;
- TBWTT-5:51 is cited once, at §0;
- the Elohim difference is stated at §7;
- the dating is given directly at §0;
- the one comparison (§12) is apparatus-only and labelled speculative.

I found **no lens leakage in the English**: a reader who knew nothing of the project would not detect it from the translation.

Eleven required changes follow (R8–R11 come from the orchestrator's image re-check, `work/recheck-2026-12-05.json`, received during the review). Most are small note corrections. Three are English fixes in which a conjecture or emendation appears in the text without the bracket convention.

**Recommended status:** `awaiting-human`. Under the review rules, any `revise` verdict and the founder sign-off on the speculative entry each require it. Per the brief, I wrote only this file. I have not touched `chapter-3.json`, so the orchestrator should copy the verdict block (§8) into `translation.reviewerReport` and set the status.

**Limit of this review:** I had the transcription but not the IIIF images. The orchestrator's re-check (2026-12-05) has since settled §71 (ז, high), §56 (בגו?, medium), §64 (ד?', medium) and the heading (בנגידא, high); R8–R11 apply those readings. Where a verdict depends on the shape of a letter (§§56, 64, 71; the Editor's palaeographic re-check items), I judged the reading as transcribed and the convention it uses. I did not judge the letter itself.

## 2. Required changes

| # | Unit | Change | Reason |
|---|---|---|---|
| R1 | §45 note | Delete "'The middle lamp, the seventh' is the received text's Tif'eret, among the lamps the manuscript lost." Replace it with something like: "In the received text this seventh, middle lamp comes after the six lamps of the first and second whites. In the manuscript only three lamps have been named so far (§43), so the count 'seventh' does not add up, as at §18." | The sentence is internally inconsistent and unsupported. In the received text Tif'eret is one of the *second* white's three lamps (Netsaḥ, Ḥesed, Tif'eret), so it cannot also be the seventh. Also, the manuscript did **not** lose "the middle lamp, the seventh": it is in the manuscript text at §45. Any identification of the seventh lamp has to be sourced to a named commentator: check Matt, Pritzker vol. 8, notes at Zohar 3:129a–b, before naming any *sefirah*. |
| R2 | §12 note (comparison paragraph) | (a) Cite the canon passage the paragraph relies on: TBWTT-4:49, where three attempts on other planets fail and the fourth succeeds. Optionally add TBWTT-2:2 (experiments halted on the home planet) or TBWTT-5:64 (earlier prototypes supplanted). (b) Replace "earlier attempts were abandoned" with "earlier attempts failed", which is TBWTT-4:49's own word. (c) Write "Raël's *The Book Which Tells the Truth* reports …" so the account is attributed. | The reader note says "In Raël's account" but gives no locator, while the overlay rationale has one (TBWTT-4:49, 5:64). Under ADR 0021 and the independent-inquiry charter ("what each source actually reports"), the reader must be able to check the canon claim the comparison stands on. These are not TBWTT-5:51 citations, so the "once only" rule is not affected. |
| R3 | §44 note (and the §39 and §61 notes on homoeoteleuton) | "The scribe's eye jumped" → "a copyist's eye jumped (in this manuscript or in its exemplar)". If Vat. ebr. 186, the listed collation witness, has been or can be checked at fol. 122v–123r, report whether it shares the omission. | Nothing shows that Shabtai Balbo himself made the skip rather than inheriting it. Matt's apparatus groups manuscripts by shared omissions, so whether ט1 stands alone here is the useful fact. The analysis itself is right: the skip runs from *ḥiwwara tinyana* to *ḥiwwara telitaʾa*, landing on *lahiṭ* (see §5 below). |
| R4 | §71 English | "which all are called [?] in Ze'ir Anpin" → "which all [doubtful word] in Ze'ir Anpin". Give the possible readings in the note: *itqerun* 'are called' (the Editor's conjecture, which needs one letter dropped and a *vav* added); *itbaqqaran* 'are examined, visited' (if ר is ת, which the uncertain-line note allows); the received *mitdabqan* 'cleave'. | The transcribed letters are א-י-ר?-ב?-ק-ר-ן. "Are called" is a conjectural emendation, not the manuscript and not the received text. The overlay convention reserves "[word?]" for a conjectural rendering and "[doubtful word]" for an unreadable one. Here "are called [?]" looks like a reading of the manuscript when it is a correction of it. Sokoloff (*DJBA*) and Jastrow, s.v. בקר (Ithpa.), support the second option as a real Aramaic form. |
| R5 | §1 English and note | "One who cries out every day is calling" → mark the conjecture: "[One who cries out?] every day is calling". In the note, give the lexical basis: *de-rama* from *rmy* 'throw', with *rmy qala* 'raise the voice', or alternatively 'the one on high'. | The manuscript's *de-rama kol yoma qarei* is not obviously "one who cries out". As it stands, the English reads like a smoothing toward the received "the herald calls every day". Jastrow s.v. רְמֵי gives 'to throw', and the idiom *rami qala* means 'to raise the voice'. That supports the rendering, but it is a choice and should be marked as one. |
| R6 | §29 English | "Down to his shoulders, would you think? Rather" → "Down to his shoulders, [would you think? Rather]", or use the overlay's "[word?]" form. | The note already says the compressed *deʿt?l?a* is read as a contraction of *daʿtakh ella*. The letters ת and ל are both marked doubtful in the source. This is the same kind of conjecture the overlay marks at §30 ("[contemplate?]"), so it should carry the mark in the English too. |
| R8 | §71 English and note | "they are shown grace [?] and not shown grace [?], and the master of masters, and they are not shown grace [?] to all" → **"And behold, in every arrangement of the Ancient of Days they are seen and not seen, and the master of masters, and they are not seen by all."** In the note, drop the *n*/*z* discussion. Say that the verb is *itḥazun* 'are seen' (re-check 2026-12-05) and that the sentence matches §31 ('seen and not seen'). Keep "'And the master of masters' stands for the received 'seen by the masters of measures'". | The re-check reads ז in all three places, with high confidence, against the scribe's certain ז and נ forms on the same page. The words are איתחזון / איתחזון / אתחזון. The R4 change to the first doubtful word of §71 (איר?ב?קרן) still applies. |
| R9 | §56 English and note | "and they are two, in three [?] colours" → **"and they are two, within [?] colours"**. Note: "'Within [?]' renders *be-go* (read from the image with medium confidence), not a numeral. The received text has *be-terei* 'in two colours'. Two dots above the word in a later ink key the marginal variant ס״א (*be-terei* / *kitre'*). That variant is not adopted." Delete the "in three / numeral two" sentence. | The re-check reads ב + ג + ו, 'within', with medium confidence, not *be-gimel* and not the numeral ב׳. The English must follow the reading the image supports, keeping [?] because the confidence is medium. The Aramaic *tarei be-go gawwanei* is elliptical, so "two, within colours" is the literal rendering. |
| R10 | §64 note | "'Four [?] spirits' reads a doubtful numeral (*r?'* or *d'*)" → "'Four [?] spirits' reads the numeral *d'* 'four' (re-checked on the image, medium confidence)." The English "four [?]" stays. | The note now matches the corrected transcription. |
| R11 | §0 English and note | "the prince [?] who is called Miqshah" → **"the prince who is called Miqshah"**. In the note, delete "*Nagida* 'prince' has a doubtful letter". | The re-check confirms בנגידא with high confidence, so the [?] no longer reflects the source. |
| R7 | §0 note | "gathers nine companions in a circle" → "gathers his companions (nine in the received text; this manuscript names eight, §4)". | Internal consistency: the §4 note says the manuscript names eight. |

## 3. Optional suggestions

- **O1 (§19 note and overlay `zeir-anpin-small-face-zohar`).** "In later Kabbalah Ze'ir Anpin is identified with the six sefirot centred on Tif'eret" is true, but it implies the mapping is only later. Tishby (*Wisdom of the Zohar*, vol. 1, Part I, the section on the faces, Attiqa / Arikh Anpin / Ze'ir Anpin) already reads the Idra's faces with sefirotic equivalents inside the Zohar. Hellner-Eshed (*Seekers of the Face*, 2021, the chapters on the two faces) stresses that the Idra's own language mostly avoids sefirotic terms. Suggested wording: "Zohar scholarship (Tishby) and the later Kabbalah identify Ze'ir Anpin with the six sefirot centred on Tif'eret; the Idra's own language here does not make that mapping." The note on §5 (Attiqa = Keter) could cite Tishby or Scholem (*Kabbalah*, 1974, the 'Zohar' chapter) in the same way.
- **O2 (§0, "Text").** The statement that the received text is itself an editorial product is well supported. Daniel Abrams, *Kabbalistic Manuscripts and Textual Theory* (Magnes, 2010), argues that the "book" of the Zohar took shape in the 16th-century printings. Boaz Huss, *The Zohar: Reception and Impact* (Littman, 2016), chs. 1–2, makes the same point. Citing one of them in the §0 note and in the rationale of `manuscript-readings-convention-zohar` would strengthen the main justification for translating Friedberg rather than the vulgate.
- **O3 (§12 note).** The charter's own verb is "investigates": "the Wheel of Heaven project investigates the hypothesis …". It says that "project adoption … [does not] substitute for evidence". "Holds as adopted and revisable" is not wrong, but "investigates" alone is closer to ADR 0021 and avoids sounding like a statement of belief inside a Zohar note.
- **O4 (§3 note).** The collation lists *ba-idra qaddisha* 'the holy Idra' as a manuscript addition (received *be-idra*), but the note does not mention it.
- **O5 (§4 note).** The English "entered the field" silently treats the manuscript's *ke-ḥaqla* 'like / as a field' as *be-ḥaqla*. Either mention it in the note, as is done for *ke-felugta* at §33 and *ki-sheʾar* at §36, or render it "entered as into a field".
- **O6 (§11 note).** *Shurei ʿatrin*: as well as 'beginnings' (*sherei*), *shura* 'wall' is possible. The chapter itself renders *sh?ura* as 'wall' at §49. One clause in the note would show that the choice was weighed.
- **O7 (§20).** "A payment of Torah [?]": the doubtful *ʾaww?rita* is at least as close to the printed variant *ʾoraʾuta* 'lights' as to *oraita*. Consider "[doubtful word]" with both options in the note.
- **O8 (§55 English).** The Hebrew baraita is set in double quotation marks like scripture. Use a different mark, or no quotation marks after "[Hebrew]", so that it is not read as a verse.
- **O9 (§70 note).** *Rav'* carries an abbreviation stroke. Say so, because it supports reading "Rav [Hamnuna] the Elder" as an abbreviation, not as a different person.
- **O10 (`nose-vocabulary-pardashqa-zohar`).** Before release, check "meaning not settled" against Liebes' Zohar lexicon (*Peraqim be-Millon Sefer ha-Zohar*, PhD diss., Hebrew University, 1976) and Matt's note at 3:130b. Keep the transliteration whatever is found.

## 4. Check-by-check findings

### (1) Manuscript, not received text
I re-read every unit's `arc` against its English and found it faithful, apart from R4–R6. The text fields are byte-identical to `source-arc-3.json` for §§1–71. Marginal corrections are bracketed and variant glosses are not adopted (§§12, 54, 56, 59). Manuscript errors are kept, with notes:
- §13 *terein illein*;
- §18 thirteen sides announced, nine listed;
- §24 *shema* for *nima*;
- §25 720;
- §36 *ha-kos*;
- §47 *be-votsinin*.

That follows the oldest-witness rule correctly. In some places the English fills a doubtful reading with the received word: §1 "vineyard [?]", §4 "[Hands?]", §64 "four [?]", §21 "hollow [?]". In each case the `[?]` mark and the note make this visible, and the letters allow it. I accept these. The three units where the mark or the lexical basis is missing are R4–R6.

### (2) Zohar terminology
| Term | Rendering | Assessment |
|---|---|---|
| ʿAttiq Yomin / ʿAttiqa / ʿAttiqa de-ʿAttiqin | the Ancient of Days / the Ancient One / the Ancient of Ancients | Approve. This is the standard English: Matt, Pritzker vol. 8, Idra Rabba throughout; Tishby vol. 1. The overlay states the change of reference from Dan 7:9, and the Keter identification is standard (Scholem, *Kabbalah*; Tishby). |
| Arikh Anpin / Ze'ir Anpin | kept, with the §19 gloss "Long of Face / Small of Face" | Approve. Scholem, Tishby, Liebes, Matt and Hellner-Eshed all keep the names. Deriving the name from *erekh appayim* (Exod 34:6) is the text's own gloss at §19. See O1 for the sefirot sentence. |
| gulgalta | skull | Approve. This is the plain sense and Matt's rendering. |
| moḥa / qeruma | brain / membrane | Approve. The text itself makes *moḥa setimaʾa* = *ḥokhmeta setima* (§§21–22). Reading it as Ḥokhmah is standard (Tishby vol. 1). The thirty-two paths ↔ *Sefer Yetsirah* 1:1 is correct. |
| tiqqunim | arrangement(s) | Approve. *tqn* 'set in order' is the lexical core (Jastrow s.v. תָּקַן). Modern renderings vary (Matt and Hellner-Eshed prefer words in the area of 'adornment / enhancement / arraying'), and the overlay records that. Keeping one English root across noun and verb is a real gain at §12 ("arranged in arrangements"). Rejecting 'repair' as the Lurianic sense is right. |
| kings of Edom | "engraved and measured … did not endure", parsa 'curtain' | Approve. The note at §11 is accurate: Gen. Rab. 3:7 ("builds worlds and destroys them"; also 9:2); the *matqla* 'balance' of Sifra di-Tseniʿuta; the Lurianic *shevirat ha-kelim* (Scholem, *Major Trends*, Lecture 7). Hellner-Eshed (*Seekers of the Face*, the chapter on the death of the kings) and Liebes ("The Messiah of the Zohar", *Studies in the Zohar*, 1993, pp. 1–84) read the kings as unbalanced judgment before the *tiqqun*. The notes are consistent with them. Keeping *parsa* apart from the Shi'ur Qomah parasang is a good catch. |
| the whites (ḥiwwara) | "the first / second / third white", "white within white" | Approve. This is literal, and the Dan 7:9 source is correct. Keeping the ordinals exactly as written is what makes the §44 eye-skip visible. |
| the lamps (botsinin) | lamps; "Majesty, Splendour and Joy" (*hod, hadar, ḥedvah*) | Approve. The links to Ps 96:6 / 104:1 and 1 Chr 16:27 are correct. The §45 note needs R1. |
| ratson | "Favour [ratson]" with Ps 69:14 "a time of favour" | Approve. BDB and HALOT s.v. רָצוֹן give 'favour, acceptance'. Keeping it apart from the Aramaic *raʿava* 'will' is philologically right. |

Of the requested scholarship, Wolski (*A Journey into the Zohar*, 2010) deals with the Zohar's narrative frame outside this pass, so I did not need him for any verdict.

### (3) Lens discipline
- Kabbalah is nowhere presented as encoding the hypothesis. §0 says the notes read the Zohar "on its own terms". §12 says "nothing in it points to the hypothesis". **Pass.**
- The only comparison is labelled speculative, apparatus-only, and governs no English. No label is `framework`. **Pass.**
- The Elohim difference is stated at §7: in the Zohar it is a gradation, usually Binah or Gevurah/Din (cf. Zohar I 1b–2a, *mi* + *elleh* = *Elohim*; Tishby vol. 1), not a plurality of persons. At §39 it is anarthrous. **Pass.**
- The dating is direct: Castile, c. 1280–1300, Moses de León and his circle (Scholem, *Major Trends*, Lectures 5–6; Liebes, "How the Zohar Was Written", *Studies in the Zohar*, pp. 85–138), with the ascription to R. Shimon reported as tradition. **Pass.**
- TBWTT-5:51 has exactly one occurrence in the notes (§0). That note correctly assigns the 236,000-parasang figure to the Shi'ur Qomah. **Pass.**
- The §12 comparison still needs the canon locator (R2).

### (4) The §§44–45 eye-skip
**Approve the handling; revise the note wording (R1, R3).** The collation shows that the received text has *ḥiwwara tinyana* + [shines … three other lamps … Netsaḥ, Ḥesed, Tif'eret … in joy] + *ḥiwwara telitaʾa* + *lahiṭ*. The manuscript has *ḥiwwara tinyana* + *lahiṭ*. That is a skip from like phrase to like phrase (*saut du même au même*). Calling it homoeoteleuton is acceptable, since the two ordinal phrases end alike.

Translating the manuscript as written is correct under the oldest-witness rule:
- §44 is the fragment "The second white";
- §45 gives the following verbs to the second white;
- the lost words appear in the note only, with no `witness_secondary` fill.

The §44 note gives the missing text in full and points ahead to §§46–48, which count three whites again. The §45 note points back. Two fixes are needed: R3 (who made the skip) and R1 (the wrong lamp identification in the §45 note).

### (5) ∴ rendered "YHWH"
**I agree with the Editor's recommendation (A), and flag it for the founder because it touches a house term.**
- The sign stands where the Masoretic verses have the Tetragrammaton in 18 of the 20 units. At §57 it stands for Adonai, and at §67 the form differs. "YHWH" matches the Library's Bible translations, which keeps quotations traceable.
- It also matches the Pritzker practice of printing the four consonants (Matt writes "YHVH"), so it does not look odd to Zohar specialists.
- "Yahweh" (B) would vocalise a name the scribe deliberately left unwritten. In a Zohar note it would also import the project's identification of YHWH with a member of the Elohim, which is exactly the flattening that plan §6 forbids.
- "The LORD" (C) hides the §57 Adonai case.
- "[the Name]" (D) is the most diplomatic option, but it would read badly in about 30 quotations.

One caveat for the founder: printing YHWH spells out what the scribe chose not to write. The §1 note already says this, and that is enough. Recommendation: keep (A).

### (6) Overlay entries: claim-type honesty, and the veto
- The **21 `direct` entries are honest.**
  - Six are statements of the project's own editorial conventions: manuscript readings, the divine-name sign, Hebrew markers, names, the Idra title, Ps 119:126. Those are `direct` under content.md ("describing our own editorial method").
  - The rest record what the Aramaic says and its dictionary sense: Jastrow, BDB/HALOT, and for *rmy* 'cast' the Aramaic section of BDB and HALOT, with Dan 3:6 *yitrmē* 'be cast'. Each also carries the reception readings accepted in the field.
  - Reviewing `ramin-thrones-cast-dan-7-9-zohar`: 'cast' covers both the verse and the Zohar's 'cast down' reading. Keeping WoH Daniel's 'placed' unchanged is right. Approve.
  - Reviewing `elohim-divine-gradation-zohar`: the overlay states the gradation reading as the Zohar's own, which is textual fact. Approve.
  - `zeir-anpin-small-face-zohar`: approve, with the O1 wording.
- **Veto decision on `kings-of-edom-earlier-creations-comparison-zohar` (speculative): RETAINED. Not downgraded, not vetoed. Approval is conditional on R2.** The test for a speculative entry is that the lexical evidence is real and that the rationale honestly says what it goes beyond. Both are met:
  - the Idra's *gelaf ve-shiʿer … la itqayyemu … anaḥ le-hon* (§§11–12) is in the manuscript;
  - the older motif is attested (Gen. Rab. 3:7);
  - the canon passage exists: TBWTT-4:49, "three attempts failed … the fourth attempt was a success";
  - the note states that the likeness is structural only and that the Idra speaks of configurations within the Godhead.

  It is speculative rather than inferred, because no Zohar scholar makes the link. It still needs the founder's explicit sign-off as a speculative entry. **Flag-for-human** on that point only.

## 5. Disputed units: citations

| Unit | Verdict | Citation(s) |
|---|---|---|
| §1 | revise (R5) | Jastrow s.v. רְמֵי (throw; *rami qala* 'raise the voice'); m. Ber. 9:5 for Ps 119:126 'act for YHWH'. The latter is correct as noted. |
| §7 | approve | Zohar I 1b–2a (Elohim = Binah); Tishby, *Wisdom of the Zohar*, vol. 1, Part I (sefirot and divine names). |
| §11–12 | approve English; revise §12 note (R2) | Gen. Rab. 3:7, 9:2; Hellner-Eshed, *Seekers of the Face* (2021), chapter on the kings of Edom; Scholem, *Major Trends*, Lecture 7; TBWTT-4:49 (canon locator for the comparison). |
| §19 | approve; O1 | Exod 34:6; Tishby vol. 1 (the faces); Matt, Pritzker vol. 8 at 3:128b. |
| §29 | revise (R6) | Source uncertain-line F4131_0537:16; overlay convention `manuscript-readings-convention-zohar`. |
| §34–35 | approve | BDB and HALOT s.v. רָצוֹן; Ps 69:14 in the Sabbath Minḥah liturgy. |
| §39 | approve | Job 28:23 (anarthrous *ʾElohim*, singular verb); the homoeoteleuton is confirmed by the collation. |
| §44–45 | approve the handling; revise notes (R1, R3) | Collation §§43–45; Matt's variant apparatus for 3:129a–b (sigla ט1, ו22) for the shared-omission check. |
| §55 | approve | b. Ber. 20a (Joseph and the evil eye). Central `ben-porat-yosef…` correctly applied. |
| §60–61 | approve | BDB and HALOT (Aramaic) רְמָה 'throw, cast' (Dan 3:6, 7:9); KJV "cast down". |
| §63 | approve; O10 | Liebes, *Peraqim be-Millon Sefer ha-Zohar* (1976), for *pardashqa*; Matt at 3:130b. |
| §70 | approve | Isa 48:9 *eḥtom* / *ḥotem* pun (as noted). |
| §71 | revise (R4, R8) | Jastrow and Sokoloff s.v. בקר (Ithpa.); source uncertain-line F4131_0540:28; Jastrow s.v. חֲזֵי (Ithpe. 'be seen'); recheck-2026-12-05 spot 1 (ז, high); cf. §31. |
| §56 | revise (R9) | recheck-2026-12-05 spot 2 (בגו, medium); Jastrow s.v. גּוֹ 'inside'; received *be-terei*. |
| §64 | revise note (R10) | recheck-2026-12-05 spot 3 (ד׳, medium); Isa 11:2 counts four 'spirit' phrases. |

## 6. Per-unit verdicts (all 72 units)

- **approve:** §§2–11, 13–28, 30–43, 46–55, 57–63, 65–70. For each I re-read the manuscript and the English and found a faithful rendering with an accurate note. O-items are optional.
- **revise:** §0 (R7, R11), §1 (R5), §56 (R9), §64 (R10, note only), §12 (R2, note only), §29 (R6), §44 (R3, note only), §45 (R1, note only), §71 (R4, R8).
- **flag-for-human:** none on the English. Founder decisions are on the glossary level (see §7 and the glossary review in §8).

## 7. Agreement with the Editor's escalations

| Escalation | Position |
|---|---|
| Speculative §12 comparison | **Agree** to ship it as a labelled, apparatus-only note. **Disagree** that the canon locators can stay in the glossary rationale only: they must be in the reader note (R2). This adjustment was made after reading the report, which confirmed that the omission was deliberate. |
| ∴ → YHWH | **Agree** (A); founder to confirm. |
| Biblical names in usual English forms | **Agree.** The "two spellings, two referents" argument at §59 is sound, and the change is confined to this book. |
| Anarthrous "Elohim understands" at §39 | **Agree.** It follows the Hebrew and avoids the plural-verb clash. |
| *Ramin* 'cast' / 'cast down' | **Agree.** 'Set' would invert §61. |
| §§44–45 eye-skip | **Agree** with the handling. Note fixes R1 and R3 apply. |
| §71 *itḥannun* vs *itḥazun* | **Resolved by the orchestrator's re-check**: ז, 'seen'. English per R8. Separately, the first doubtful word in §71 needs R4, which the Editor did not raise. |
| §§56 and 64 numerals | **Resolved by the re-check.** §56 is not a numeral (*be-go*), so the English is per R9. §64 is *d'* 'four', so the English stays and only the note changes (R10). |
| Heading *nagida* | **Resolved by the re-check** (בנגידא, high). The [?] is removed per R11. |
| §0 heading as unit 0 | **Agree** to keep it as unit 0. This is a data-model call for the orchestrator. |
| Older witnesses (Paris héb. 839, Escorial G-I-15) | **Agree** they stay open checks under the oldest-witness rule. Paris 839 could outrank the copy text. |

## 8. Verdict block for `translation.reviewerReport` (for the orchestrator to apply)

- `reviewer`: "claude-opus-5-5 acting as woh-reviewer"
- `reviewedAt`: "2026-12-05"
- `verdicts`:
  - revise: §§0, 1, 12, 29, 44, 45, 56, 64, 71 (reasons R1–R11 above);
  - approve: all other units (reason: manuscript re-read; faithful rendering; note accurate).
- `glossaryReview`:
  - approve: 21 direct entries;
  - `kings-of-edom-earlier-creations-comparison-zohar`: flag-for-human (founder sign-off on a speculative entry; retained by the Reviewer, conditional on R2; citations Gen. Rab. 3:7, TBWTT-4:49);
  - `divine-name-sign-zohar-manuscript`: flag-for-human (house-term decision; the Reviewer recommends YHWH).
- `lens-leakage-flags`: none.
- `status`: `editor-review` → **`awaiting-human`**.
