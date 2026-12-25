# 1 Enoch, chapters 2–5: reviewer report

Reviewer: claude-opus-5-6 acting as woh-reviewer, 2026-12-24. Drafts reviewed: 2.0.0-rc1.
Each verse was judged from the Greek or Ge'ez first; the editor report was opened afterwards. It changed no verdict. Ge'ez statements were checked on the page images of Charles 1906, pp. 6, 8, 10 and 12, his Greek and notes on pp. 7, 9 and 11, and the gap also on the enlargement. Of the codex, page 28 lines 8–21, page 29 lines 1–7 and lines 15–21 were looked at in enlargement; the rest of the transcription was not re-read. No dictionary was consulted.

**14 verses. Approve 12. Revise 2 (5:5, 5:8), notes only. Flag 0.**
No correction to the English text. No lens in any verse or note. No speculative entries and no glossary references to review.

Form, checked by script: valid JSON; 3, 1, 1 and 9 verses; text identical to source and supplement; transliteration word counts equal; brackets balanced.

## Corrections

**5:5, note:**

Current: The codex is rough here, and “it” must mean “your life”. The Ge'ez version has “and the years of your life you will lose”; Dillmann and Lods, reported in R. H. Charles's edition of 1906, corrected the Greek to “and the years of your life will perish”, which may well be the older wording. The Ge'ez also has “you will curse” instead of “you have cursed”, and it does not have “or peace”.

-> Proposed: The codex is rough here; “it” most likely means “your life”. The Ge'ez version has “and the years of your life you will lose”; Dillmann and Lods, reported in R. H. Charles's edition of 1906, corrected the Greek to “and the years of your life will perish”, which may well be the older wording. The Ge'ez also has “you will curse” instead of “you have cursed”, and its manuscripts have neither “the years of your ruin” nor “or peace”.

Reason: (a) The verb has no expressed subject, so “must” says too much. (b) The list of differences leaves out the largest one. Charles prints “the years of your ruin” in the Ge'ez in brackets, with the remark “Added in accordance with G” (p. 8, note 37): the manuscripts do not have it.

**5:8, note, last sentence:**

Current: Instead of the words about light and understanding at the end, the Ge'ez has “but those who have wisdom will be humble”.

-> Proposed: The Ge'ez does not have the first sentence of this verse, and instead of the words about light and understanding at the end it has “but those who have wisdom will be humble”.

Reason: The Ge'ez begins “And then wisdom will be given to the chosen”. The whole sentence about light, grace and inheriting the earth is missing there. Gaps of this size are named in the other notes.

## Verdicts

- 2:1 approve. Past “have not changed” is right; the dative “at their feasts” is right. Ge'ez statement correct.
- 2:2 approve. The aside between dashes follows the codex without Swete's ὥς. Ge'ez: “every work of God does not change”, that is, none changes; the note is correct.
- 2:3 approve. The bracket covers exactly the Ge'ez words; “rest upon it” agrees with the singular verb and the nominatives. The note gives no false reason for the gap.
- 3:1 approve. “With the old leaves” is free and called so. “After two or three winters” is idiomatic for “from two and from three”. “But” rests on Flemming's correction, printed by Charles; the manuscripts' “which” gives the same sense.
- 4:1 approve. Translated from the Ge'ez, nothing omitted. “The earth” and the other reading are explained. The second “it” (“at their beginning”) could also refer to the earth; the note is sufficient.
- 5:1 approve. χλωρά without article is a predicate: “are green”. Only “Observe” is bracketed, as the reduced supplement requires. Quotation from the Ge'ez correct.
- 5:2 approve. “Happen” for the participle and “so does” are needed for an English sentence. Quotation from the Ge'ez correct.
- 5:3 approve. “Their works” serves both verbs. Ge'ez statement correct.
- 5:4 approve. Persons and tenses right; ὅτι opening the last sentence is our punctuation and possible. Ge'ez statements correct.
- 5:5 revise (note). English correct. The enlargement clearly shows ΚΑΤΑΤΗΣΖΩΗΣΥΜΩΝ, then a raised dot, then ΑΠΟΛΙΤΑΙ. The dot supports “against your life; it will perish”. As the codex can be construed, the correction belongs in the note.
- 5:6 approve. ΑΜΑΡ|ΤΟΙ is clear over the line break; the missing letters ωλ would stand after Τ, at the clean start of the next line, so they are not lost in the stain. “[sinners]” is the smallest correction and is marked. ΚΑΤΑΛΥΣΙΝ ΚΑΤΑΡΑΝ is rendered without a verb, as it stands, and Radermacher's verb is rightly left out. The Ge'ez gap named in the note is correct (Charles, p. 10, note 5, and p. 11, notes 6 and 7).
- 5:7 approve. Ge'ez “joy” confirmed.
- 5:8 revise (note). English correct. ΚΑΤΑΛΗΘΕΙΑΝ is clear on the enlargement. The phrase is ordinary Greek (“in truth”), so it is not a slip without sense, and rule 1 keeps it. “In” for the second dative carries over from the first. “Neither through impiety nor through pride” confirmed.
- 5:9 approve. All clauses present. “Will be judged” and “by punishment or by wrath” confirmed in the Ge'ez.

## Remarks on the source files (not edited)

1. **2:1, `collation_geez_charles1906`:** “Observe (most manuscripts: he observed / I observed, a corrupt form) everything in heaven” -> “Observe (Charles's correction; the manuscripts have 'they observed') every work in heaven”. ጠየቁ is third person plural, and Charles's note 1 on p. 6 says “Em. from ጠየቁ of MSS.”, so no manuscript has the imperative here. No note in the chapter is affected.
2. **5:1, `collation_geez_charles1906`:** “The first words, 'Observe how', stand only in the Ge'ez (supplement: 'Observe how the trees cover themselves with green leaves and bear fruit')” -> “The first word, 'Observe', stands only in the Ge'ez (supplement). The Ge'ez reads: 'Observe how the trees are covered with green leaves and bear fruit'”. The supplement is now only ጠይቁ, and “how” is in the codex (πῶς).
3. **5:5, `collation_geez_charles1906`:** “(manuscripts also: will perish)” -> “(other manuscripts: you will perish)”. The other form is also second person plural.
4. **Chapters 2, 3 and 5, `source.method`:** “pp. 2-5” belongs to chapter 1. -> chapters 2 and 3: “pp. 6-7”; chapter 5: “pp. 8-12”.

## Editor report

The decisions agree with my reading. Three of the four points for the lead have been carried out since (reason for the gap in 2:3, ላዕሌሀ, supplement of 5:1); the raised dot in 5:5 is now recorded in `uncertainWords`.

## For the founder

1. 5:5: keep the codex, “against your life; it will perish”, with the revised note.
2. 5:6: accept “[sinners]” in brackets, with the note. Who rejoices remains uncertain.
3. 5:8: keep the codex, “neither in truth nor in pride”, with the revised note.
