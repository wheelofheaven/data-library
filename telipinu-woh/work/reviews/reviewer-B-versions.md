# Reviewer B: telipinu-woh, chapters 4 and 6

claude-opus-5-5 acting as woh-reviewer (B), 2026-12-21. Line verdicts were formed on source, word aid, notes and overlay; the two editor reports were read afterwards and changed none. The point on ammel katta (4.3A.II:6p) was raised by reviewer A through the coordinator; the line had been approved before. No chapter, glossary or source file was edited.

**Verdict:** sound and cautious work, ready after small corrections. The brackets are right on almost every line. No word from another version is in the English; two segment titles do borrow from another version. No lens leakage in text or notes.

| | approve | revise | flag-for-human | lines |
|---|---|---|---|---|
| Chapter 4 | 68 | 6 | 1 | 75 |
| Chapter 6 | 82 | 4 | 1 | 87 |

Proposals: 24 (2 must, 16 should, 6 could). A line with only a 'could' or a title change counts as approved. The two flagged lines are F3.

**Basis.** TLHdig Beta 0.4 word fields and footnotes, as given in the work files. CHD, HW², HED and HEG were not consulted; anything from memory is marked.

## Must

- **4.3A.II:4p**, `i18n.en`: “[…] [sting(?)], and them [upright]”. The source line ends with ša-r[a-a] and has one loss, at the beginning; the English shows two. The lost verb belongs to the break at the head of 5′, which already has its […]. Rule: no […] where the line has none. work/check.py does not catch this, because the line has another loss.
- **4.3B.II:18**, `notes.official`: “The one who takes the tool is 'that one' of the line before; who is meant is not said.”. The current note says the subject is not preserved. The edition counts the words from 'and for him that one' (line 17) to [d]āu (line 18) as one clause (41), and apā[š] is nominative, so 'that one' is the subject.

## Should

- **4.3B.II:18**, `i18n.en`: “[…] [may take](?) the [hoe(?)]. And […]”. Verb and object stand on one line, so English order applies (line-tense-and-word-order-telipinu; same treatment as 1.Ia:7p '[…] threw [the pillar(?)]'). As it stands the hoe seems to do the taking. ḫattaran is the object; the subject is 'that one' in line 17, same clause 41.
- **4.3A.II:6p**, `i18n.en`: “[…] [purify], and bring him to my side!”. ammel is genitive. A goal 'to me' with uwate- would be dative (=mu, ammuk), so the genitive has to depend on katta, and katta is then a postposition (TLHdig lists POSP beside ADV). 'Down' leaves the genitive without a head. For the sense compare katti=tti 'beside you' (2.IV:1, 3.2D.III:4p). Genitive + katta(n) 'with, beside' is known to me from memory as older usage; not checked. Agrees with reviewer A on 3.2D.II:8p–9p; both chapters must change together.
- **4.3A.II:6p**, `textual_note`: (full value in the JSON). Follows the change of the English.
- **the-bee-and-its-task-telipinu**, `glossary:wohChoice`: (full value in the JSON). Follows 4.3A.II:6p and 3.2D.II:8p–9p.
- **the-bee-and-its-task-telipinu**, `glossary:rationale`: (full value in the JSON). Follows the same change; the text has katta, not kattan.
- **4.3B.II:3**, `notes.official`: “The bee seems to have used up its honey on the long flight. The dictionary CHD, quoted by the edition, restores a word for 'heart' or 'inside' in the damaged place.”. The TLHdig footnote gives only CHD's reading [ŠÀ]-itza‹š›ta, not a translation. 'From the heart, from inside' is presented as CHD's sense, and nothing in the source file supports that. ŠÀ as 'heart, inside' is safe.
- **4.3E.III:6p**, `notes.official`: “Who left what is not preserved. 'He' stands on copy A.”. Rule: the note names the copy a bracketed word comes from. E has only na-[; -aš is on A iii 8′.
- **4.3E.III:11p**, `notes.official`: “Copy A preserves 'winds'. 'Abundance' is not certain; the word can also mean 'elsewhere'.”. The note is empty, although the line has two (?) and a word supported by copy A (iii 10′ IM.ḪI.A-uš).
- **4.3A.II:2p**, `label`: “CTH 324.3, A ii 2′ – A ii 6′ — Search, purify, bring him to me”. The bee is not named in these lines; that comes from the second version. A title should come from the segment itself. The note may still say 'probably to the bee'.
- **6.7A.III:8p**, `i18n.en`: “their lids (are) of lead. What”. 'What into (them) / goes' is not English. anda belongs to paizzi in the next line and can be rendered there, as šarā of 13′ is rendered in 14′. This also gives the wording of 2.IV:16–17 ('What goes in, / no longer comes up').
- **6.7A.III:8p**, `textual_note`: “ištappulli=šmit 'Deckel' + 'their'. A.BÁR-aš 'Blei' GEN. kuit=kan anda 'what in', with the verb in 9′, where 'in' is rendered. Cf. 2.IV:16.”. Follows the change of the English.
- **6.7A.III:9p**, `i18n.en`: “goes in, no longer comes up;”. Goes with 6.7A.III:8p.
- **6.8B.Vs:14p**, `i18n.en`: “And *ḫappuriya* [and what is pure, *kukuš*-…] […]”. šuppin=a is common gender accusative with 'and'; ku-ku-uš-x is unexplained and may be a verb ('crush', cf. kūkušt[a] 1.II:4p). 'Pure *kukuš*-…' makes the adjective describe that word, which would then have to be a noun. The comma leaves it open.
- **6.8B.Vs:14p**, `notes.official`: “The words after *ḫappuriya* stand on copy A. The last one is damaged; it may be a form of 'crush', and then the things before it are what is crushed.”. Goes with the change of the English, and tells the reader why it is open.
- **6.8B.Vs:14p**, `label`: “CTH 324.8, B vs 14′ – A vs 18′ — The wrong shoes; the stifled altar”. No house is stifled in this segment: the lines name the altar, the ashes, the sheep. The house comes from the first version (1.I:5p).
- **6.8A.Vs:20p**, `notes.official`: “On the tablet 'not' stands after 'eat their fill', and the edition takes the two together. By position it could also belong to 'drank'.”. The line has a real ambiguity ([i]špier! ŪL ekui[er=ma]) that only the textual note mentions. The restored =ma on 'drank' favours the edition, since it should stand on the first word of its clause.

## Could

- **4.3E.II:2**, `notes.official`: “The sign for 'god' is doubtful. Without it the word could be 'wind'.”. Line with (?) and no note; the alternative is in the textual note only.
- **4.3B.II:14**, `notes.official`: “Apart from 'the gods', the words of this line cannot be made out.”. The English does give one word.
- **4.3C.IV:4p**, `notes.official`: “In the first version the logs lie on the hearth.”. Line with (?) and no note; a reader does not see why logs follow the house.
- **6.7A.II:14**, `notes.official`: “'To' is not certain; the first version has 'on Mount Ammuna'. The rest of the sentence is lost.”. Two (?) in the line and no note; the difference from 1.IIa:10p is worth saying.
- **6.7A.II:22**, `i18n.en`: “sent(?). Go(?) […]”. i-i[t: the last sign is partly preserved and nothing else is restored; by the Editor's own rule (pa-i[t] 'went', 4.3A.III:2p) it needs no bracket. The (?) stays, because the word may go on.
- **copies-in-the-other-versions-telipinu**, `glossary:rationale`: (full value in the JSON). claim_type is direct, so it must be exact: in chapter 1 copy B supports restored signs, for example at 1.I:26p, and the note there says so.

## Founder items

- **F1: yes, correct the line.** (1) 6.7A.III:18p–19p has the same order: go on it, šāḫi, ḫappuriya, then ša-aš-za-ti-iš, with no sign damaged or corrected. (2) TLHdig note 28 (after collation) says the signs of 1.II:30p are written without a space, so the word division before ḫa-an-ti-iš is the editors'; -ša-aš-ḫa-an-ti-iš differs from ša-aš-za-ti-iš only by ḫa-an for za. (3) 'Foremost' has no good sense with 'may … be'; 'bed' has. Keep (?): it is an emendation. Say 'in a parallel sentence', not 'in the same sentence': KUB 33.8 has no 'may … be', and most of ḫappuriya is restored there. The textual_note of 1.II:30p has to follow (ḫantiš becomes the alternative). Line 31′ stays.
- **F2: accept all, with number 7 reworded.** (1) Accept, slightly clearer: 'another broken text, in chapter 6, has a verb for putting on shoes at this point of the story.' (2) Accept. (3) Accept. Same verb, glossed 'bespritzen' in 6.7A.III:17p. (4) Accept. arš- 'fließen' is glossed for 3.2B.IV:5p. Only one sign is corrected, after collation. (5) Accept, the weakest of the three: the sense is secure (regular participle before the same three nouns in 3.2B.IV:9p and, in part, 6.7A.III:4p–5p), but the form miyantili stays odd. The existing note says so and must stay. (6) Accept; working note only. (7) Reword. The verb in 4.3B.II:11 is itself doubtful (written watganu-), so the note should not state the act as a fact. Proposed ending: 'In the third version a similar line names what are probably riverbanks.' (8) Accept. If accepted, also remove (?) and the F2 remarks in the overlay: ritual-substances-and-road-telipinu, firewood-storehouse-and-pipe-telipinu, dark-earth-road-and-iron-vats-telipinu, bed-and-sweet-reed-telipinu; and in 6.7A.III:4p, 6.7A.III:17p, 3.2B.IV:5p, 3.2B.IV:9p.
- **F3: yes, 'evil fetter(?)'.** idaluš patalḫaš is nominative singular common, parallel to idaluš EME-aš: a noun naming an evil. It is not the participle patalḫant- 'fettered', but the same stem points to the sense. 'Sole of a shoe' has the determinative GIŠ in TLHdig, which both tablets lack; an ankle makes no sense among evils shut in a vat. From memory, not checked: a verb patalḫai- 'to fetter' exists, and translators read 'fetter' or 'shackle' here; no name given. Keep the (?) and the note with the edition's senses; first on the Hittitologist's list. If refused, the fallback is option 3 (the Hittite word), not 'ankle'.

## Glossary

16 of the 16 new entries are used in chapters 4 and 6. All their claim types are right; none is speculative. 14 approved; `the-bee-and-its-task-telipinu` to be revised (ammel katta); `evil-tongue-and-fetter-telipinu` waits for F3. One optional change in `copies-in-the-other-versions-telipinu`.
