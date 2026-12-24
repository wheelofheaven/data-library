# Jubilees, chapter 8: editor report

Copy text: EAP286/1/1/409 (15th century), called 409. Control: EAP286/1/1/414 (1505–1506), called 414. "Charles" is the 1895 edition; A B C D are his manuscripts.
Status after this pass: `editor-review`, version `2.0.0-rc1`. All questions are decided and removed from the JSON. No glossary was edited. No speculative entries, no Wheel of Heaven notes.

Looked at on the images of 409: 108a (lower part), 108b, 109a, 110a (upper and middle part), 110b (middle part), 111a (upper part), 111b (upper part). Of 414: the numbers in 8:7 and 8:10, "Gog" (8:25) and "and the land of Ham" (8:30). "Sinai" in 414 (8:19) was not checked on the image; it rests on the one reader.

Read in Dillmann's Lexicon in this pass: ዐለወ, አዕለወ, ረስዐ, ሰገል, ሰረገላ, ሕፅን, ሰሜን, ደቡብ, ሙፃእ, ዕፃ, ቅድሳት. The search for ደደክ and መርቄ failed (search limit), and one for ማእኩል found nothing; for these the translator's reading of Dillmann was used and not checked again. Other words were not looked up.

## For the founder

1. **8:10, correction of the transcription.** `text` has ዘ፬ "of the fourth", with a mark of doubt. On the image (109a.6) the sign has a pointed top. So have the signs for 1 at 98a.12, 98b.22, 102b.20, 104b.10–12 and in the same line. The only certain 4 so far (102b.25) has a flat top and a pointed foot. The stroke at the left is an extra stroke of the pen.
   - The English now has "the first week" without brackets, and the note says how the sign was read.
   - Recommendation: change ፬ to ፩ in `source-gez-8.json` and in `text`, and "za-4" to "za-1" in the transliteration, keeping the mark of doubt. I left them alone, because `text` must stay identical to the source. Until then text and English disagree in this one number.
2. **8:6, date of Shelah's marriage.** 409, 414 and Charles's manuscripts have "in the year, in the thirtieth jubilee", with no number after "year". "In the thirty-first jubilee" is Dillmann's conjecture.
   - Recommendation: keep the text of the manuscripts. The note says that something is probably lost and gives the conjecture and its effect (Shelah about 67 at his marriage instead of about 18).
3. **8:12, the clause on Japheth.** 414 and Charles have "everything towards the north is for Japheth, and everything towards the south is for Shem". 409 has only the second half.
   - It was probably lost by an eye-skip from one ዘመንገለ to the next. The loose "and" before "for Shem" may be a remnant.
   - Recommendation: do not supply it. The sentence is complete without it, and Japheth's northern land is described in 8:25–29. The note gives the lost words.

## Supplied words (four)

- 8:7 "[third]", from Charles. 409 and 414 both have a clear ፴ (30); a week has seven years, and 8:8 goes on with the sixth. 414 cannot help here. Same confusion of tens and units as in 4:33 and 7:17.
- 8:19 "[Sinai]", from 414. ቢና is clear on the image; one letter wrong. No Mount Bina is known, and 4:26 names Sinai.
- 8:25 "[Gog]", from 414. ሕግ "law" is clear on the image and gives no sense in a list of lands.
- 8:30 "[and the land of Ham]", from 414. 409 says "that land is cold, like burning heat it is". This contradicts itself, and the next sentence needs a hot land and a cold one. ከመ "like" is what is left of ካም "Ham".

Brackets taken out:

- 8:7 "[a son]". The object is missing in 409 and in 414. ወለደት፡ሎቱ can stand by itself: "She gave birth for him in its fifth year, and he named him Eber."
- 8:10 "[first]". See above.

## Main decisions

1. **8:3, three doubtful words.**
   - ወአዕለዋ: "copied it". Dillmann has "transcribe" for this very passage and allows "distort" as an alternative; the note says so. 8:4 ("he wrote it down") supports the choice.
   - ወረስዐ፡እምውስቴታ: "went astray through it". ረስዐ is "forget" and also "err, act impiously". "Forgot" gives no sense with the fear of Noah in 8:4. The note gives "sinned".
   - ሰገለ: "the omens of the sun and the moon and the stars". Dillmann: divination, omen, augury, astrology. 409 gives good sense, so "chariot" (414, C) is only in the note. "Saw the divination" was not natural English; now "observed the omens". Charles's "they made" is a conjecture and is not used.
2. **Directions.** ሰሜን = south and ደቡብ = north in every verse. Dillmann says so in both entries; he cites Jubilees 7 and what follows for ሰሜን as "south", and he explains the later exchange from Amharic usage. The geography of the chapter agrees. Explained once, in the note to 8:12, where ሰሜን first occurs.
3. **8:16, sentence division.** The draft hung "and from the east of the whole land of Eden" on to the sentence before. 409 has its stop before these words and none after them, so they now open the next sentence: "And from the east of the whole land of Eden and of the whole east it turns to the east". 414 has the stop in the other place. The passage is hard in all the witnesses, and the note says so.
4. **8:12, plural verbs.** ወየሐውሩ … ይቀርቡ is plural in 409, 414 and Charles's manuscripts, without a subject. Taken as the impersonal plural, "one goes on until one draws near". The draft's "they" pointed to nobody. The singular is Charles's conjecture.
5. **8:11, ውሉዶሙ፡ውሉዱ.** "Their children" is not translated: 414 and Charles do not have it, and it does not fit "the three of them". Taken as a slip that the scribe corrected with the next word. The note says so. "They divided" and "took" are kept from 409.
6. **8:9, በእኩይ.** "In an evil way". 409 has the adjective used as an adverb; 414 has the noun. No manuscript has "secretly". The note says that the text does not explain what was evil.
7. **8:22, 8:23.** 409 is complete and is followed. "To the right of the garden" (8:22) and "to the north" (8:23) are only in the notes. In 8:23 "edge" may have slipped in from the next clause, but it can be read.
8. **8:19, "holy; it is the holy dwelling".** 409 makes sense; "the holy of holies" is in the note.
9. **8:20, "and the Lord is with him for ever".** 409 only; kept, with a note.

## Other decisions

- 8:1 — "Cainan", because Arpachshad's son is known by this form (Luke 3:36); Kenan stays for the son of Enosh. "In the first week of years, and at its beginning" kept. ዛሱባዔ is a slip for በሱባዔ. The repeated "as his wife" is kept here and in 8:6.
- 8:5 — "he begot": 409 as it stands. On the image a space of one or two letters is empty after ወለደ; perhaps "she bore" was corrected. Abaday kept; Madai is Charles's emendation.
- 8:6 — "in the fourth year he was born" kept, although it repeats 8:5.
- 8:8 — "he was named": 409.
- 8:13 — "in the bay of the tongue". Dillmann gives the sense "bay" for ሕፅን and cites this passage.
- 8:14 — "towards the great sea": 409. "The Tongue of the Sea of Egypt": the missing construct ending is mere spelling.
- 8:15 — "it" for the feminine verbs; note.
- 8:12, 8:16, 8:25 — "the place where the water comes out" leaves open whether the source or the mouth is meant. Dillmann has "mouth" for Jubilees 8; Mount Rafa points to the source.
- 8:17 — "for them to possess for ever": clearer English.
- 8:18 — "may the Lord dwell in the dwellings of Shem": wish, as in 7:12.
- 8:21 — "Eden" kept; Edom would be written in the same way. "A blessed land had fallen to Shem" and "glorious": 409. "Media" for ማዕዳይ, like Elam, Asshur, Babylon and Susa beside it. "Basa" and "Kebtur" stay in the manuscript's form, because the witnesses differ and the identifications are only probable.
- 8:22, 8:26 — Maak and Mauq are kept apart, as 409 writes them; the note connects them.
- 8:23 — "on the right of the garden".
- 8:26 — "the waters at the edge of the sea". The order of words in 409 differs from 414; same sense.
- 8:27 — Fara, Aferag: no identification, because none is well founded.
- 8:28 — "it goes round it": 409.
- 8:29 — both "for ever" kept: 409.
- 8:30 — "burning hot", "chill", "a mixture of cold and warmth": plain English for the nouns.

`text` and the transliteration are unchanged.

## Uncertain

- 8:10: the number, although 1 is much more probable than 4. In 414 the sign is retouched and unclear and proves nothing. Among Charles's manuscripts A has the sign for 1.
- 8:3: all three words above.
- 8:16: the sentence about the east.
- 8:22: "that does not perish"; C leaves out the "not".
- Names: Karas, Afara, Fara, Aferag, Maak.

## Glossary proposals

- `three-holy-mountains-sinai-zion-eden-jubilees-8-19-convention` (overlay): 8:19 names the garden of Eden, Sinai and Zion, and no "Mount of the East"; that one is in 4:26. Correct the wording. In the Ge'ez of 409 it is Zion that is "the middle of the navel of the earth" and Sinai "the middle of the desert".
- `epiphanius-greek-witness-convention-jubilees-8-9` (overlay): remove. It makes Greek the first witness for parts of this chapter, against the rule for the new translation.
- New overlay entry: ሰሜን = south, ደቡብ = north in Jubilees 8–9 (claim_type direct; Dillmann on both words). Chapters 9 and 10 should use the same.
- New overlay entry, names in chapters 8–10: Shelah, Eber, Peleg, Cainan, Nimrod, Asshur, Media, Babylon, Susa, Gihon in the usual form; Rafa, Tina, Miat, Atel, Maak/Mauq, Gadir, Kebtur, Karas, Afara, Fara, Aferag, Qelt as in the manuscript.
- `jerusalem-as-omphalos-center-of-the-earth-1-enoch-26-cross-corpus` and `jerusalem-as-omphalos-jubilees-8-19-three-holy-mountains-cross-corpus` (central): both list 8:12. There "the middle of the earth" is Shem's portion, and Jerusalem is not named. Keep 8:12 only as a parallel.
- `har-sinai-horev-the-mountain-of-Elohim-divine-mountain-cross-corpus` (central): it lists 8:19; in 409 the name Sinai is supplied there.
