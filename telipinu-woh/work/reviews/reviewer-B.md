# Reviewer B: telipinu-woh, chapters 1 and 2

Reviewer: claude-opus-5-5 acting as woh-reviewer (B), 2026-12-21. Independent; the other review was not looked for. Verdicts were formed on source, transliteration, word aid, notes and overlay; the two editor reports were read afterwards. No chapter, glossary, meta or source file was edited. The proposals are in `reviewer-B.json`.

**Overall:** serious, honest work. The brackets are right on almost every line, and no Wheel of Heaven reading and nothing from CTH 324.2–.9 is in the English. The points below are few and local.

| | approve | revise | flag-for-human | lines |
|---|---|---|---|---|
| Chapter 1 | 88 | 14 | 3 | 105 |
| Chapter 2 | 65 | 11 | 3 | 79 |

Proposed changes: 38 (9 must, 24 should, 5 optional). A line with only an optional proposal counts as approved.

**Basis.** Lexical checks rest on the TLHdig Beta 0.4 word fields and footnotes. CHD, HW², HED and HEG were not consulted; where they are named, it is through TLHdig's footnotes. Anything I add from memory is marked.

## Changes, with exact wording

### Must

- **1.IIa:5p**, `i18n.en`: “He stops.” → “stops.”. Decision (12). In the TLHdig data the book is built on, clause 89 already begins in the second break of 4′ (tlhdigClauseIds 4′ = 87, 88, 89; 5′ = 89, 90). This is the same pattern as 2.III:1/2 (160), where the pronoun is rightly left out. The edition's web page prints 89 only at the start of 5′, so the two forms of the edition differ; the cautious form is no pronoun.
- **restoration-notation-telipinu**, `restoration-notation-telipinu:wohChoice`: “(1.Ia:9p, 1.IIa:15p, 1.II:20p, 2.III:2)” → “(1.Ia:9p, 1.IIa:5p, 1.IIa:15p, 1.II:20p, 2.III:2)”. Follows the change at 1.IIa:5p.
- **restoration-notation-telipinu**, `restoration-notation-telipinu:wohChoice`: “has one (1.IIa:3p, 1.IIa:5p)” → “has one (1.IIa:3p)”. Follows the change at 1.IIa:5p.
- **1.IIa:2p**, `notes.official`: “lines 2′–5′” → “lines 2′–4′”. No 'he' stands in 5′ after the change there.
- **2.III:1**, `i18n.en`: “[Anger](?) […]” → “[Anger](?) […] […]”. The source marks two losses ([a(?)-az ...] [...]), and the second begins clause 160. Every other line of both chapters shows both; the entry says every loss is shown.
- **2.III:34**, `notes.official`: “copy B has his name instead of the pronoun, and writes 'I made' with a word-sign.” → “copy B has his name instead of the pronoun. Of its verb only the last sign is preserved; the edition restores it as 'I made', with a word-sign.”. B iii 8′ is [DÙ-nu-u]n: the word-sign DÙ stands wholly in the restoration. The note reports it as preserved.
- **kamrushepa-and-the-taking-away-telipinu**, `kamrushepa-and-the-taking-away-telipinu:rationale`: “though copy B has 'I made' at the second place” → “though the edition restores 'I made' in copy B at the second place”. Same error: only -n survives on B iii 8′.
- **2.IV:23**, `i18n.en`: “in the cattle-shed of the cattle” → “in the cattle-shed the cattle”. 'The cattle-shed of the cattle' reads as one phrase and says something else. With 'he let go of.' on the next line the sentence is grammatical and 'let go of' is kept.
- **2.IV:24**, `i18n.en`: “he let go. And” → “he let go of. And”. Goes with the change at 2.IV:23.

### Should

- **1.Ia:7p**, `i18n.en`: “[… the pillar(?)] threw.” → “[…] threw [the pillar(?)].”. A reader takes the pillar for the one who threw. Verb and object stand on one line, so English order applies (line-tense-and-word-order-telipinu); the lost word stays before them.
- **1.I:3p**, `notes.official`: “and the left with the right.” → “and the left with the right; 'with the right' is the edition's restoration.”. The second half of the swap rests only on [ZAG-ni-it].
- **1.I:16p**, `i18n.en`: “and a shoot does not” → “and no shoot”. 'A shoot does not / come' is stilted; 'no' keeps the negation of this line on this line.
- **1.I:17p**, `i18n.en`: “come. The pastures(?)” → “comes. The pastures(?)”. Goes with 1.I:16p.
- **1.I:22p**, `notes.official`: (empty) → “Copy B (i 6′) preserves most of 'my son'.”. fills[]: the inherited rule asks the note to name the copy that preserves restored signs. The field is empty now (old = empty string).
- **1.I:26p**, `notes.official`: “Copy B writes 'ditto'” → “Copy B (i 11′) preserves the restored sign of 'deep' and writes 'ditto'”. fills[]: not reported to the reader.
- **1.I:27p**, `notes.official`: (empty) → “Copy B (i 12′) preserves 'and'.”. fills[]: not reported. The field is empty now (old = empty string).
- **1.I:33p**, `i18n.en`: “his hammer(?), his peg(?)” → “his hammer(?) (and) his peg(?)”. Without 'and' the peg reads as an explanation of the hammer. '(and)' is supplied in the same way at 1.I:14p, 23p, 36p.
- **1.I:34p**, `notes.official`: “The goddess's name is written NIN.TU” → “The edition corrects one sign of 'covered himself'; copy B (i 19′) has the word with that sign. The goddess's name is written NIN.TU”. The tablet has -ḫu- for -ri-. The correction is confirmed by B, and neither fact is in the note.
- **1.II:24p**, `notes.official`: “is not preserved.” → “is not preserved. Copy B (ii 6′) has the end of 'as' before 'pure'.”. B ii 6′ [... ma-a-aḫ-ḫa]-an pár-ku-[i] preserves a word that A has lost; it makes line 25′ understandable.
- **1.II:26p**, `notes.official`: “Honey is what is sweet.” → “Honey is what is sweet; Telipinu's soul is to become sweet like honey and soft like ghee.”. The English '(is) sweet, as ghee (is) soft' can be read as if the ghee explained the sweetness.
- **1.II:29p**, `i18n.en`: “And, Telipinu, the one sprinkled(?)” → “And, Telipinu, (on) the one sprinkled(?)”. Without a preposition the object sounds like an address to the road ('the road, go!'). '(on)' is supplied English for the accusative of the way.
- **2.III:32**, `notes.official`: “copy B has the end of a name there, …-mish.” → “copy B has the end of a name there, …-ish, which the edition restores as …-mish.”. B iii 7′ is [{d}_-m]i-iš: the m is restored. The note at 2.III:30 makes this difference for …-ushtaya.
- **2.III:35**, `i18n.en`: “[…] … … … … […]” → “[…]… … … …[…]”. x[...] is …[…] without a space in chapter 1 (1.IIa:1p, 19p; 1.II:1p, 10p). One sign needs one form.
- **2B.III:13p**, `i18n.en`: “[…] … … … and(?) name(?) … […]” → “[…]… … … and(?) name(?) …[…]”. Spacing, as above.
- **2B.III:1pp**, `i18n.en`: “… […]” → “…[…]”. Spacing, as above (same signs as 1.II:1p).
- **2B.III:2pp**, `i18n.en`: “… […]” → “…[…]”. Spacing, as above (same signs as 1.II:1p).
- **2B.III:4pp**, `i18n.en`: “… […]” → “…[…]”. Spacing, as above (same signs as 1.II:1p).
- **2.IV:14**, `notes.official`: “Whose gate this is follows from the next line: it leads down into the earth.” → “Whose gate this is, the tablet does not say. The next line speaks of the dark earth below, so it is probably the gate of the world below.”. The next line names no owner and no way down; the note states an inference as a fact.
- **2.IV:23**, `i18n.en`: “[In] the fold” → “In the fold”. 'In' stands on ⸢A⸣-NA, which survives. At 1.I:7p–8p the Editor's rule is that anda / andan is not rendered a second time, so the restored middle of a[n-d]a-an carries no English.
- **_meta**, `_meta:descriptions.en`: “The gods search for him in vain. In the ritual that follows, his wrath, anger, offence and fury are taken from him, let out of the house and shut in vats in the dark earth; he comes home” → “An eagle and the Storm-god search for him in vain; how he is found is lost. The ritual that follows is to take his wrath, anger, offence and fury from him, let them out of the house and shut them in vats in the dark earth; he comes home”. Two searches fail and the outcome of the third is lost, so 'the gods … in vain' says too much. Letting out and shutting in are wishes on the tablet (2.IV:8–19), not events.
- **_meta**, `_meta:descriptions.en`: “the beginning and the end of the tablet are not preserved.” → “the beginning and the end of the tablet, and parts of the columns between, are not preserved.”. There are also losses at the head of column II and the end of column III.
- **_meta**, `_meta:chapterFiles[0].title`: “Telipinu leaves in anger; the land withers; the gods search; the soothing begins” → “Telipinu goes away; hunger and the search; the ritual and his coming”. Differs from the title in chapter-1.json. That one is also closer to what survives.
- **_meta**, `_meta:chapterFiles[1].title`: “the wrath is taken away and sent below the earth; Telipinu comes home” → “the ritual against the wrath, the bronze vats below, and Telipinu's return”. Differs from the title in chapter-2.json.

### Optional

- **1.I:24p**, `notes.official`: “to line 26′.” → “to line 26′. The eagle is to search the mountains; the word order follows the lines of the tablet.”. 'The high / mountains search!' can be read as if the mountains searched.
- **1.I:32p**, `notes.official`: (empty) → “The reading 'went' is doubtful. 'His city' may be the Storm-god's or Telipinu's.”. The doubt concerns the signs (TLHdig note 8), not the sense, and no note says so. The field is empty now (old = empty string).
- **2.III:31**, `notes.official`: “are usually explained as goddesses of fate.” → “are a group of goddesses, usually explained as goddesses of fate (not in the edition's word list, to be checked).”. The word list has only 'GULš-Gottheiten'. The parse marks the sense as Translator's knowledge; the note does not.
- **2B.III:1pp**, `notes.official`: “The line count passes from 2″ to 4″.” → “The edition gives no line 3″.”. Plainer.
- **2.IV:4**, `notes.official`: “in the god's service.” → “in the god's service. He stops the god, as the next line says.”. The object stands before its subject across the line break.

## Findings by task

**1. Brackets.** Losses and restorations were compared with the transliteration by script, and every difference was read. One loss is missing (2.III:1). Restored signs without an English bracket are only determinatives, partly restored last signs and the possessive at 1.II:26p; all follow the decisions. One bracket stands on a preserved word (2.IV:23, 'In'). The two '[ ]' lines (1.II:34p, 2.III:2) are correct. Decision (12) was checked on every line that shares a clause number with a line ending in a break: only 1.IIa:5p fails. After reading the report: the Editor relied on the edition's web page there. The page does not number the second break of 4′, while the TLHdig data does. The source file follows the data, so I keep the verdict.

**2. Copies.** Three fills are not in the notes (1.I:22p, 26p, 27p). One note reports a restored sign of B as preserved (2.III:34), another a restored consonant (2.III:32). Useful evidence of B is left out at 1.I:34p and 1.II:24p. The other differences between the copies are spelling, line division, or word order without a change of sense (1.I:27p; 2.IV:15); they do not need a note. The eight lines of B are introduced clearly at 2.III:35 and 2B.III:9p, and their uncertain place is stated.

**3. Reading.** Four places mislead: 1.Ia:7p (the pillar throws), 1.II:29p–30p ('the road, go!'), 2.IV:23 ('the cattle-shed of the cattle') and 1.I:16p–17p (stilted). The likenesses of fig, olive, honey, firewood, dry waste, pipe and vats can be followed with their notes; honey and ghee need one more sentence. 'Took account of' at 1.I:21p is odd for noticing an absence, but the note explains it and the repetition matters.

**4. Notes.** Factual and short. 'Not written' does not occur. The bee is not read into 1.I:36p–39p. One inference is given as fact (2.IV:14). The claim that KUB 33.5 and KUB 33.10 name a bee could not be checked from the files at hand.

**5. Lens leakage.** None. No line reads as an interpretation because of the framework. The two places where the English goes beyond the word list, 'Sun-goddess' and 'sheepskin bag(?)', are declared and are founder items.

**6. Titles.** All are true and plain; the longest has 44 characters. Three segment ids say more than the text: `the-awakening` (no awakening is preserved in this version; the idea belongs to other versions), `firewood-and-chaff` (no chaff is named) and `in-the-fleece` (the text now has 'bag'). They are fields of the source file, so I propose no change in the JSON; if ids appear in links, the first should be renamed at the next source build. `the-wool` is a smaller case of the same kind.

**7. Consistency.** karpi- 'wrath', kardimiya- 'anger/angry', šāwar 'fury', waštul/uštul 'offence', dā- 'took', QĀTAMMA 'likewise', kitta 'lies/lie', wišuriya- 'stifled(?)' and KI.MIN 'ditto' are constant in both chapters. arae- is 'stop' everywhere. tarna- is 'let go of' or 'let it go', except 2.IV:23–24 (corrected above). Only the spacing of '…[…]' differs between the chapters.

**8. Glossary.** All 32 entries reviewed: 30 approve, 2 revise (`restoration-notation-telipinu`, `kamrushepa-and-the-taking-away-telipinu`; wording only). No claim_type needs a change: the 12 `direct` entries describe conventions or plain glosses, and the 20 `inferred` ones say where they leave the word list. There is no speculative entry. Three rationales say 'from memory, to be checked' (`sun-god-and-sun-goddess-of-the-earth`, `let-go-and-stop-verbs`, `soul-heart-and-nature`), as does `eya-tree-and-skin-bag`; this is honest, but they must be checked before the book leaves Provisional.

## Founder items

- **F1 (2.IV:28), bag or fleece:** agree with 'a sheepskin bag(?)'. The repeated 'in it' supports a container, and the note gives 'fleece' as the word list's sense. Güterbock's article on *kurša-* as 'hunting bag' (SAOC 47, 1989) exists to my knowledge too, but this is also from memory: check title and pages before citing it to readers. The (?) must stay.
- **F2 (2.IV:13), sun deity of the earth:** agree with 'the Sun-goddess of the earth'. To my knowledge it is the usual name (from memory), and the note says openly that the sign shows no gender. 'Sun-god' would merge two figures.
- **F3 (1.I:29p–34p, 2.III:31–32, 2.IV:29), word-signs:** agree with option 1. 'Mother-goddess' is TLHdig's own gloss for both signs, and the dialogue needs it. Keep KAL and GÌR as signs. 'Hannahanna' should stay out of the text.

## Verdict per line

A line without a remark was read against the transliteration and word aid; English, brackets and note agree with them.

### Chapter 1

| Line | Verdict | Reason |
|---|---|---|
| 1.Ia:1p | approve |  |
| 1.Ia:2p | approve |  |
| 1.Ia:3p | approve | Only the determinative is restored; no bracket is right. |
| 1.Ia:4p | approve |  |
| 1.Ia:5p | approve |  |
| 1.Ia:6p | approve |  |
| 1.Ia:7p | revise | should: see above (English) |
| 1.Ia:8p | approve |  |
| 1.Ia:9p | approve |  |
| 1.Ia:10p | approve |  |
| 1.Ia:11p | approve |  |
| 1.I:1p | approve |  |
| 1.I:2p | approve | Conjunction and first sign restored: whole group bracketed. The verb is kept in Hittite because TLHdig does not analyse it. |
| 1.I:3p | revise | should: see above (note) |
| 1.I:4p | approve |  |
| 1.I:5p | approve | First signs restored: bracket right. TLHdig gives wišuriya- as "drücken"; the note says so. |
| 1.I:6p | approve |  |
| 1.I:7p | approve |  |
| 1.I:8p | approve |  |
| 1.I:9p | approve |  |
| 1.I:10p | approve |  |
| 1.I:11p | approve |  |
| 1.I:12p | approve | One clause (29) with 13′; no pronoun at 13′ is right. |
| 1.I:13p | approve |  |
| 1.I:14p | approve |  |
| 1.I:15p | approve | "They" takes up the relative clause; nothing is lost. |
| 1.I:16p | revise | should: see above (English) |
| 1.I:17p | revise | should: see above (English) |
| 1.I:18p | approve |  |
| 1.I:19p | approve |  |
| 1.I:20p | approve | Middle signs restored, negation preserved: bracket right. |
| 1.I:21p | approve |  |
| 1.I:22p | revise | should: see above (note) |
| 1.I:23p | approve |  |
| 1.I:24p | approve | optional: see above (note) |
| 1.I:25p | approve |  |
| 1.I:26p | revise | should: see above (note) |
| 1.I:27p | revise | should: see above (note) |
| 1.I:28p | approve |  |
| 1.I:29p | flag-for-human | F3 |
| 1.I:30p | flag-for-human | F3 |
| 1.I:31p | approve |  |
| 1.I:32p | approve | optional: see above (note) |
| 1.I:33p | revise | should: see above (English) |
| 1.I:34p | revise | should: see above (note); F3 |
| 1.I:35p | approve | Loss and restored verb are both shown. |
| 1.I:36p | approve | Ending -iš-ta preserved; no pronoun, the clause begins in the break. |
| 1.I:37p | approve |  |
| 1.I:38p | flag-for-human | the bee: the versions named (KUB 33.5, KUB 33.10) are not in the work folder, so I could not check the claim. It agrees with what I know, from memory; check it in TLHdig (CTH 324.2, 324.3) before publication |
| 1.I:39p | approve | "Separately" is not the TLHdig gloss (Stirn); it is marked. |
| 1.IIa:1p | approve |  |
| 1.IIa:2p | revise | must: see above (note) |
| 1.IIa:3p | approve | Clause 86 begins on this line: "he" is right. |
| 1.IIa:4p | approve |  |
| 1.IIa:5p | revise | must: see above (English) |
| 1.IIa:6p | approve | Ending restored: bracket right. |
| 1.IIa:7p | approve |  |
| 1.IIa:8p | approve | Last sign wholly restored: verb and pronoun bracketed, decisions (1) and (9). |
| 1.IIa:9p | approve |  |
| 1.IIa:10p | approve |  |
| 1.IIa:11p | approve |  |
| 1.IIa:12p | approve | Clause 99 begins in the break: no pronoun, right. |
| 1.IIa:13p | approve |  |
| 1.IIa:14p | approve | "His" goes against the particle in TLHdig; defended by uštul=šet in the next line, declared in the overlay. |
| 1.IIa:15p | approve | No pronoun at the head; [(…)] for the possible loss. |
| 1.IIa:16p | approve |  |
| 1.IIa:17p | approve | Middle sign restored; no pronoun. Right. |
| 1.IIa:18p | approve | Decision (14) applied correctly; the note rests on TLHdig note 15 (CHD Š 92a). |
| 1.IIa:19p | approve |  |
| 1.II:1p | approve |  |
| 1.II:2p | approve |  |
| 1.II:3p | approve |  |
| 1.II:4p | approve | TLHdig note 17 prefers the past; CHD P reads a present. The parse says so. |
| 1.II:5p | approve |  |
| 1.II:6p | approve |  |
| 1.II:7p | approve |  |
| 1.II:8p | approve |  |
| 1.II:9p | approve |  |
| 1.II:10p | approve |  |
| 1.II:11p | approve |  |
| 1.II:12p | approve |  |
| 1.II:13p | approve |  |
| 1.II:14p | approve | Verb kept in Hittite; corrected first sign is in the parse only. |
| 1.II:15p | approve |  |
| 1.II:16p | approve |  |
| 1.II:17p | approve |  |
| 1.II:18p | approve |  |
| 1.II:19p | approve |  |
| 1.II:20p | approve | Clause 135 begins in the break: no pronoun, right. |
| 1.II:21p | approve |  |
| 1.II:22p | approve | B ii 3′ has ZI-[: the note is right. |
| 1.II:23p | approve |  |
| 1.II:24p | revise | should: see above (note) |
| 1.II:25p | approve |  |
| 1.II:26p | revise | should: see above (note) |
| 1.II:27p | approve |  |
| 1.II:28p | approve | Clumsy but true to ŠA … -KA; the note explains it. |
| 1.II:29p | revise | should: see above (English) |
| 1.II:30p | approve | The HW² emendation is reported from TLHdig note 28. |
| 1.II:31p | approve |  |
| 1.II:32p | approve |  |
| 1.II:33p | approve |  |
| 1.II:34p | approve | [ ] at the edge is a damaged edge without lost text: no […], right. |
| 1.II:35p | approve |  |
| 1.II:36p | approve | "She" from clause 156, begun in 35′; restored ending of the second verb brackets its pronoun. Right. |

### Chapter 2

| Line | Verdict | Reason |
|---|---|---|
| 2.III:1 | revise | must: see above (English) |
| 2.III:2 | approve | Clause 160 begins in the break: no pronoun. [ ] at the edge correctly not shown. |
| 2.III:3 | approve |  |
| 2.III:4 | approve | [tend](?): doubt on the restoration, outside the bracket, decision (13). |
| 2.III:5 | approve |  |
| 2.III:6 | approve |  |
| 2.III:7 | approve |  |
| 2.III:8 | approve |  |
| 2.III:9 | approve |  |
| 2.III:10 | approve | (?) for the doubtful sign túl; right. |
| 2.III:11 | approve |  |
| 2.III:12 | approve | Restored ending: "[I took]" with its pronoun. Right. |
| 2.III:13 | approve |  |
| 2.III:14 | approve | The case of waršammaš is open; the note says so. |
| 2.III:15 | approve |  |
| 2.III:16 | approve |  |
| 2.III:17 | approve | The thing compared is lost at the end of 16; no "chaff" in the text. Right. |
| 2.III:18 | approve | "Not" stands where the tablet has it; the note explains its reach. |
| 2.III:19 | approve | "(or)" is supplied English and marked. |
| 2.III:20 | approve |  |
| 2.III:21 | approve |  |
| 2.III:22 | approve |  |
| 2.III:23 | approve |  |
| 2.III:24 | approve |  |
| 2.III:25 | approve |  |
| 2.III:26 | approve |  |
| 2.III:27 | approve |  |
| 2.III:28 | approve |  |
| 2.III:29 | approve |  |
| 2.III:30 | approve | The note separates what B preserves from what is restored. |
| 2.III:31 | approve | optional: see above (note); F3 |
| 2.III:32 | revise | should: see above (note); F3 |
| 2.III:33 | approve |  |
| 2.III:34 | revise | must: see above (note) |
| 2.III:35 | revise | should: see above (English) |
| 2B.III:9p | approve |  |
| 2B.III:10p | approve | The sign ša is partly restored: whole word bracketed. |
| 2B.III:11p | approve |  |
| 2B.III:12p | approve | Adjective of a lost or following noun; the note leaves it open. |
| 2B.III:13p | revise | should: see above (English) |
| 2B.III:1pp | revise | should: see above (English); optional: see above (note) |
| 2B.III:2pp | revise | should: see above (English) |
| 2B.III:4pp | revise | should: see above (English) |
| 2.IV:1 | approve | "You" is not certain; the note gives the other reading. |
| 2.IV:2 | approve |  |
| 2.IV:3 | approve |  |
| 2.IV:4 | approve | optional: see above (note) |
| 2.IV:5 | approve | "Stop" for arae- (TLHdig "erheben") is best supported here. |
| 2.IV:6 | approve |  |
| 2.IV:7 | approve | First sign restored: bracket right; subject in line 6. |
| 2.IV:8 | approve |  |
| 2.IV:9 | approve |  |
| 2.IV:10 | approve | Divided bracket around the preserved "it" is right. |
| 2.IV:10p | approve |  |
| 2.IV:11 | approve | Fill from B iv 2′ is in the note. |
| 2.IV:12 | approve |  |
| 2.IV:13 | flag-for-human | F2 |
| 2.IV:14 | revise | should: see above (note) |
| 2.IV:15 | approve |  |
| 2.IV:16 | approve | The other reading of the metal (Mazoyer 2003, 51) is reported. |
| 2.IV:17 | approve |  |
| 2.IV:18 | approve |  |
| 2.IV:19 | approve |  |
| 2.IV:20 | approve |  |
| 2.IV:21 | approve |  |
| 2.IV:22 | approve |  |
| 2.IV:23 | revise | must: see above (English); should: see above (English) |
| 2.IV:24 | revise | must: see above (English) |
| 2.IV:25 | approve | The omission < > is shown by the dash; nothing supplied. |
| 2.IV:26 | approve |  |
| 2.IV:27 | approve |  |
| 2.IV:28 | flag-for-human | F1 |
| 2.IV:29 | flag-for-human | F3 (GÌR) |
| 2.IV:30 | approve |  |
| 2.IV:31 | approve |  |
| 2.IV:32 | approve |  |
| 2.IV:33 | approve | Two unread signs shown as one "…" after "the god"; KI.MIN is "ditto". Right. |
| 2.IV:34 | approve |  |
| 2.IV:35 | approve | Both nouns restored: brackets right. |
