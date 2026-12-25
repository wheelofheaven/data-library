# 1 Enoch, chapters 33–36: editor report

Copy text: Gunda Gunde 151, our transcription, compared line by line with the enlargements G13r2, G13v1, G13v2; nothing to correct. "Charles" is his edition of 1906, pp. 74–76, read on the page images with the apparatus. "Or. 485" (Charles's g) was read on the photographs of f. 117r and 117v. "Dillmann" is the Lexicon linguae aethiopicae (1865), read in the text of the archive.org scan.
Status after this pass: `editor-review`, version `2.0.0-rc1`. All questions are decided and removed from the JSON. No glossary or source file was edited; there are no speculative entries.

English changed in 33:2; 34:2, 3; 36:1, 3, 4. Notes on every verse except 33:2 and 36:2.
Brackets: none in the English, so the sentence about them is taken out of `sourceText` in chapter 36. The sentence about the hidden sign in the Ge'ez of chapter 33 stays.
Checked by script: valid JSON, 12 verses, `text` identical to the source files, translit word count equal, brackets and quotation marks balanced.

## For the founder

1. **34:1, "a great and glorious counsel".** The manuscript, Or. 485 and Charles have this word, which means "counsel, plan". One older manuscript and the later ones have "wonder", which is easier to understand. Recommendation: "counsel", with the other reading in the note.
2. **36:1, "the south wind goes out" or "the south goes out".** The word has both meanings, and Dillmann cites this verse under each of them. Recommendation: "the south wind": it goes out as the winds do in 34:2, and "the south goes out" says nothing to a reader. "Wind" then stands twice in the sentence; the note explains the word.
3. **36:4, "so that he may see".** Singular in our manuscript, in Or. 485, in two more older and four later manuscripts; Charles prints "they may see". It may be God or mankind. Recommendation: keep "he" and say in the note that it is not clear.

## Source summary errors

Source files not edited. Every summary of the 12 verses was compared with Charles's text, his apparatus and the photographs. "Older" and "later" are Charles's two groups.

Wrong:

1. **source-gez-36.json, 36:4, `collation_geez_charles1906`.** Current: "The manuscript has no 'and' before 'all his work' and has 'all his deed' in another case". Correct: "The manuscript has no 'and' before 'all his deed' and has these words in another case". It is one phrase, not two.
2. **source-gez-36.json, 36:1, `collation_geez_charles1906`.** Current: "Charles prints 'and there goes out from there (south) and dew and rain and wind'". Correct: "Charles prints 'and there goes out from there the south, and dew and rain and wind'". The word stands in his text between daggers, not in parentheses.

Inexact:

3. **36:4.** Current: "the later manuscripts have 'to the souls of men'". Correct: "t (an older one), a corrector of u and the later manuscripts have 'to the souls of men', m 'winds of men'" (p. 76 n. 17).
4. **36:4.** Current: "The later manuscripts and a corrector of t add 'and' before 'at all times'". Correct: "The later manuscripts except k, and a corrector of t, add …" (n. 12).
5. **33:2.** Current: "many manuscripts have 'and in the east of'". Correct: "one older manuscript (m), a corrector of t and the later manuscripts have …" (p. 74 n. 20).
6. **33:3.** Current: "t has the same suffix on another form of the word". Correct: "the first hand of t has …; its corrector has 'their exits'" (n. 29).
7. **34:1.** Current: "One older and the later manuscripts have 'wonder'". Correct: "One older manuscript (m), a corrector of t and the later manuscripts have …" (n. 47).

Incomplete:

8. **33:3, Charles.** The later manuscripts have no "holy" after "who was with me"; q and a corrector of t add a word for "is" there (n. 38). Charles's "from which" rests on a corrector of t and the later manuscripts (n. 28).
9. **33:4, Charles.** A corrector of t adds "and their works" (n. 45).
10. **34:2, Or. 485.** The verb "go out" is singular there too.
11. **34:3, Charles.** One older manuscript (m) has "and distress" without "with", which comes near his correction (p. 75 n. 14).
12. **35:1, Or. 485.** Literally "by its number, its exit": the second "number" has the suffix, and there is no "and".
13. **36:1, Charles.** His reasons are missing: the Greek word for "south" may be a mistake for one meaning "moisture", or the word was a marginal note; q omits it (n. 25).
14. **36:3, Or. 485.** A full stop stands after "the stars of heaven".
15. **36:4, both.** q has "that he may show" where others have "see" (n. 20). Or. 485 has "to the winds", as our manuscript; this stands only in the Charles summary.

Everything else in the summaries agrees with the images.

## Decisions

### Chapter 33
- 33:1 "Differing one from another": the usual sense of the phrase; the singular verb has no effect. "Faces" literally; the second verb is kept with the voices.
- 33:2 Joined to what follows, against the full stop in both manuscripts: with the stop, "to the east of these beasts" has nothing to belong to. "Where heaven rests": heaven is the subject, "on which" is not said. Dillmann gives "rest on, be supported" for this verse. "The open gates", because "where heaven rests, and the gates of heaven open" could be misread as a verb.
- 33:3 "The gates" is the object of "I counted"; "I", because "I saw" and "I wrote" stand beside it. "From which" without brackets: "from" is preserved and the blot covers the place of the relative. "Its exits" as written; heaven is the only singular before it. "Groupings" after Dillmann ("conjunctio, consertio"); not "constellations". "The holy angel who was with me" is the order of the manuscript and of 32:6.
- 33:3–4 The break stays at the verse. The scribe has a full stop after "showed me all", not before "all"; then "all" would hang on "as Uriel showed me". Charles has a full stop here.
- 33:4 "Commands" as in 21:6; "laws" would be a second word for the same thing. "Companies": the later "works" is in the note. Dillmann's "constellation" for the variant is only his guess ("ut videtur") and is left out.

### Chapter 34
- 34:1 "North": Dillmann gives north and north wind, not north-west. "Counsel", see above.
- 34:2 "Three gates" for "gates ..., three"; no change of sense. "Three" after the guide figure; note. "Opened" is another word than "open" elsewhere. The first verb is singular before a plural, which Ge'ez allows; the second is singular too and is referred to the winds. "When cold blows" is possible, but the list then breaks after its first word. A colon instead of a supplied "there is".
- 34:2 "Hoarfrost and snow": Dillmann gives "pruina, grando, gelu" and more for the first, "pruina, nix" for the second. The two overlap; this pair keeps them apart.
- 34:3 "The two gates" for "the two of them, the gates"; "other" is not in the text. "It is with force and with distress upon the earth, and they blow with force": the manuscript's wording in English order. Rough, but not without sense, so Charles's correction stays in the note.

### Chapter 35
- 35:1 "In the east" as written; note. The miswritten "gates" is a matter of spelling. "According to the number of" literally; "exits" plural, because a number is given. The note says "the manuscripts he used", since Charles reports no other direction here.

### Chapter 36
- 36:1 "The south wind", see above. No "and" before "dew", so the three words explain what the wind brings.
- 36:2 "At the ends of heaven" as written, also in Or. 485 and Charles. No note needed.
- 36:3 "Through" without brackets: Dillmann gives "pass through" with a direct object (Isaiah 13:20) and cites this verse, with a preposition, under the same sense. Our manuscript and Or. 485 agree. "Each" is not in the manuscript. The literal wording is in the note. "Was shown": so Dillmann for this verse.
- 36:4 "I blessed at all times, and I will bless" as written. "Praise his work, all his deeds": the doubled "it" is Ge'ez idiom and wrong in English. "Winds": the ordinary plural, as in 34:2; Dillmann cites no use of it for "spirits" that I found, so the note does not mention that sense. "They will praise": the vowel of the manuscript. "His hand": singular.

## Remaining uncertainty

33:3 ("its exits"); 34:1 (what "counsel" means here); 34:3 (end of the verse); 35:1 ("in the east", "its exits"); 36:4 (who "may see").

## Glossary proposals

None. `glossaryRefs` stay empty.
