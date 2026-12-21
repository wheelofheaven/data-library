# Reviewer A: telipinu-woh, chapters 1 and 2

Reviewer: claude-opus-5-5 acting as woh-reviewer. Date: 2026-12-21. Status reviewed: editor-review, 1.0.0-rc1.

**Method.** Each line was parsed from the transliteration, with the TLHdig morphology as word aid, and then compared with the English. The edition pages were used only for clause numbers and footnotes on readings. The editor reports were opened after the verdicts were formed; they changed no verdict. No dictionary or grammar was at hand: every scholarly reference below is from memory and marked so.

## Result

| Chapter | Lines | approve | revise | flag-for-human |
|---|---|---|---|---|
| 1 | 105 | 97 | 8 | 0 |
| 2 | 79 | 73 | 4 | 2 |

Proposed changes in `reviewer-A.json`: 31 (2 must, 19 should, 10 optional).

**General judgement.** The translation is sound and cautious. The hardest passages (iii 13–23, iv 4–19) are well parsed. No filling from CTH 324.2–.9 was found, and no Wheel of Heaven reading, in English, notes or glossary.

**Lens leakage.** Checked line by line: no flag.

## Must

- **TELI-WOH-1.II:3p** (i18n.en): “And you(?), Telipin[u]” → “And Telipin[u]”. nu-za-ta: the pronoun -tta 'you' is only dative or accusative, never the subject, and it stands before -za in the enclitic chain; after -za only a particle can stand. TLHdig's second analysis, nu=za=(a)šta, is therefore the right one (order of the enclitic chain as in Hoffner and Melchert's grammar, from memory). 'And you(?)' reads as an address or a subject.
- **glossary:wrath-anger-offence-fury-telipinu** (wrath-anger-offence-fury-telipinu:wohChoice): “karpiš=šan, kardimiyatta=ššan” → “karpin=šan (written kar-pí-iš-ša-an), kardimiyattan=šan (written -at-ta-aš-ša-an)”. The word is the object of 'took', so it is accusative karpin; n + š is written šš. karpiš=šan divides it as a nominative, which contradicts 'his wrath I took'. TLHdig's fourth analysis also has the accusative.

## Founder items

- **F1, kurša-: option 1, 'a sheepskin bag(?)'.** anda, 'in it', introduces fat, grain, wine and the rest; a container is needed. Güterbock's 'hunting bag' is, to my knowledge, widely accepted. Keep (?) and the note on 'fleece'.
- **F2, taknaš {d}UTU: option 1, 'the Sun-goddess of the earth'.** This is the usual name, and it keeps her apart from the Sun-god of column I. The note already says that the sign does not show the gender.
- **F3, word-sign names: option 1.** 'The Mother-goddess' for both signs is supported by the dialogue. 'KAL' is acceptable for agreement with the Song of Emergence, if the note adds that the sign is also read LAMMA (now the usual form).

## Questions put in the brief

- **iii 17–19, does 'not' carry over?** Yes. In iii 17–18 the pronoun -an runs through both clauses, and the comparison ('so also his wrath … become dry') needs all four acts denied. -ma at 'not … bread' starts the second pair. The English does this without an added word.
- **arae- 'stop'.** Right. The active forms in -zzi and -et and the double example iv 4–5 decide it.
- **iv 10′.** The line has no =at on wawarkima and no verb of its own; joining it to 'the middle courtyard' follows the edition. 'Hinge(?)' stays loose in the grammar; the mark is enough.
- **penna- 'led'.** Fair. The object is one's own young, and the note gives 'drive'.
- **The verbless clause iv 25.** Correctly shown. -uš in the next clause takes up king and queen.

## Glossary

All 32 entries were read. There is no speculative entry, and none needs its claim type changed. Entries not in the table: approve; the claim type and the rationale agree with what the entry does.

| Entry | Verdict | Remark |
|---|---|---|
| `names-romanisation-telipinu` (direct) | approve | Rule correct. Three lines listed have no name (optional). |
| `sun-god-and-sun-goddess-of-the-earth-telipinu` (inferred) | approve | 'To be checked' point: confirmed from memory only. The taknaš {d}UTU is regularly called the Sun-goddess of the Earth in Hittitology (e.g. V. Haas, Geschichte der hethitischen Religion, 1994; from memory). `inferred` is right. Keep the mark until someone has the book in hand. |
| `let-go-and-stop-verbs-telipinu` (inferred) | approve | 'To be checked' point: confirmed from memory. A. Kloekhorst, Etymological Dictionary of the Hittite Inherited Lexicon (2008), separates arae-(zi) 'stop, check' from arai-(i) 'rise, raise'; Puhvel's HED also has both. The endings on this tablet (-zzi, -et) are those of the first. `inferred` could be stronger, but is right while no dictionary has been opened. |
| `soul-heart-and-nature-telipinu` (inferred) | approve | 'To be checked' point: confirmed from memory. karat- is glossed 'entrails, innards' by Kloekhorst (2008). 'Nature(?)' is TLHdig's sense and is honestly marked. |
| `eya-tree-and-skin-bag-telipinu` (inferred) | revise | 'To be checked' point: from memory I know the same article: H. G. Güterbock, 'Hittite kurša- “Hunting Bag”', in A. Leonard and B. B. Williams (eds.), Essays in Ancient Civilization Presented to Helene J. Kantor, SAOC 47, Chicago 1989. A Crossref search did not find it, so 'to be checked' should stay. `inferred` is right. Record the genitives of 2.IV:29–30. |
| `wrath-anger-offence-fury-telipinu` (inferred) | revise | `inferred` is right. The division karpiš=šan is wrong (must); add the ground for 'his'; cover 2.III:1. |
| `kamrushepa-and-the-taking-away-telipinu` (inferred) | revise | `inferred` is right. 'Keeps fighting' should be 'keeps striking(?)'. |
| `kal-and-gir-logograms-telipinu` (direct) | approve | `direct` is acceptable because the entry only keeps signs. The LAMMA reading should also reach the reader's note at 2.III:32. |
| `growth-marsh-and-famine-telipinu` (inferred) | approve | `inferred` is right. Optional support for ḫaššikk-. |
| `firewood-storehouse-and-pipe-telipinu` (inferred) | approve | `inferred` is right. The argument on the scope of 'not' is sound. |
| `homecoming-king-and-queen-telipinu` (inferred) | approve | `inferred` is right. The dash states an omission the edition marks. |
| `house-gate-and-vats-telipinu` (inferred) | approve | `inferred` is right; ergative subjects agree with TLHdig. |
| `cruxes-kept-visible-telipinu` (inferred) | approve | `inferred` is right. No crux is given a false certainty. |
| `ritual-substances-and-road-telipinu` (inferred) | approve | `inferred` is right. The road of 1.II:29p–30p needs the small change given above. |
| `mother-goddess-logograms-telipinu` (inferred) | approve | `inferred` is right. The identification rests on the dialogue i 29′–31′, and the reason is stated. |
| `copy-text-and-copies-telipinu` (direct) | approve | `direct` is right. I found nothing carried from CTH 324.2–.9 into the English. The remark on the bee concerns other tablets and is true as far as I remember (KUB 33.5; KUB 33.10). |

## Outside the proposal list

- Segment ids are not reader text, but two of them tell the story from other versions or decide open points: `the-awakening` (nothing in 1.IIa:1p–3p speaks of waking) and `the-tree-and-the-fleece` / `in-the-fleece` (against F1's 'bag'). If ids become page anchors, rename them, e.g. `the-cities`, `the-tree-and-the-bag`, `in-the-bag`.
- For the Hittitologist's list: zaḫḫiškezzi (ii 34′), nu-za-ta (ii 3′), KASKAL-ša (ii 30′), and the genitives of iv 29–30 are not on it, or not with their grammar.

## Verdicts

### Chapter 1

| Line | Verdict | Reason |
|---|---|---|
| 1.Ia:1p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:2p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:3p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:4p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:5p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:6p | approve | Instrumental BÀD-it left as written; case of URU-ŠU open. No more can be said. |
| 1.Ia:7p | revise | [should] i18n.en: “[… the pillar(?)] threw.” → “[…] threw [the pillar(?)].”. kurakkin is accusative, the object. As printed, the English makes the pillar the thrower. The house rule gives natural order when verb and object are on one line. |
| 1.Ia:8p | approve | kēt=a 'and here / on this side'. The mark covers it. |
| 1.Ia:9p | approve | iyanniš 3SG past; no pronoun because the clause begins in the break. |
| 1.Ia:10p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.Ia:11p | revise | [should] notes.official: “The last of the lines on the fragment KBo 55.8;” → “The last line of column I on the fragment KBo 55.8;”. The fragment also carries 19 lines of column II (1.IIa), as the notes there say. |
| 1.I:1p | approve | penništen is 2PL imperative or past; stated in the note. |
| 1.I:2p | approve | lē with a 2PL form: prohibition. šāiet 3SG past. kunna is not the expected accusative kunnan, hence (?) is right. |
| 1.I:3p | approve | Instrumentals 'with the left / right'; the object is the other side. The order is right. |
| 1.I:4p | approve | parnaz=aš=kan pait: ablative and 'he'. Right. |
| 1.I:5p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:6p | approve | Middle 3PL past, logs as subject. Right. |
| 1.I:7p | approve | KI.MIN stands for the verb. Right. |
| 1.I:8p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:9p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:10p | approve | Accusatives ḫalkin, Immarnin begin the object list of pēdaš. |
| 1.I:11p | revise | [should] notes.official: “The same pair stands in the last line of the tablet.” → “The same pair stands in the last line that is preserved of column IV.”. The end of the tablet is lost after iv 35, so its last line is not known; and the second word there is restored but for its first sign. |
| 1.I:12p | approve | pait … ulišta as one clause (edition clause count): 'went (and) … wrapped himself' is defensible; andan goes with the marsh. |
| 1.I:13p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. Optional change, i18n.en: “Over him ran the duckweed(?).” → “And over him ran the duckweed(?).”. še-e-ra-aš-še- most easily contains the connective -a ('and, but') before 'him': šēr=a=šše=ššan. TLHdig leaves the chain without analysis, so this is optional. |
| 1.I:14p | approve | Present māi and present in 15p; tense shift in the note. |
| 1.I:15p | approve | Relative clause with kuieš; the main clause takes it up. Right. |
| 1.I:16p | approve | paršduš uizzi: singular, right. |
| 1.I:17p | approve | wēšaeš 'pastures' and KUR=ya andan 'in the land': right. |
| 1.I:18p | approve | kāšza kišati 'hunger arose'; ḫarkiyanzi present. Right. |
| 1.I:19p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:20p | approve | išpier 'were sated'; the second verb is parallel. Right. |
| 1.I:21p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:22p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:23p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:24p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:25p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:26p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:27p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:28p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:29p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:30p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:31p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.I:32p | approve | pait … dāiš: two finite verbs without a connective, as rendered. |
| 1.I:33p | approve | tarḫuzzi ḫāši: two 3SG presents, 'does not prevail (to) open'. Right. |
| 1.I:34p | approve | kariyet with -za and -kan, ešati past middle. Right; (?) justified. |
| 1.I:35p | approve | IŠPUR and imperatives. Right. |
| 1.I:36p | approve | -an object, both groups of gods subject. Right. |
| 1.I:37p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. Optional change, i18n.en: “and him this one goes” → “and him this one goes (and)”. nu=war=an paizzi: 'go' with an object pronoun is the 'go and do' construction; '(and)' matches 1.I:12p 'went (and)' and makes the broken line readable. |
| 1.I:38p | approve | apāšš=a=wa 'it too'. Right. |
| 1.I:39p | approve | -aš accusative plural 'them'. Right. |
| 1.IIa:1p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:2p | approve | n=uš accusative plural. Right. |
| 1.IIa:3p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:4p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:5p | approve | -še=šta 'to him' + particle, as in TLHdig. 'Stops' is right. |
| 1.IIa:6p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:7p | approve | mān 'how' or 'if', noted. |
| 1.IIa:8p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:9p | approve | 2PL imperative; =ši 'for him'. Right. |
| 1.IIa:10p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:11p | approve | tiyaddu 3SG imperative. Right. |
| 1.IIa:12p | approve | warnut 3SG past; the 2SG command 'burn!' is also possible, which the textual apparatus may record. |
| 1.IIa:13p | approve | š=an, š=aš with the old connective. Right. |
| 1.IIa:14p | approve | karpin=šan dāer 'his wrath they took'. Right. |
| 1.IIa:15p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:16p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:17p | approve | āššamuš accusative plural, noun lost. Right. |
| 1.IIa:18p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.IIa:19p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:1p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:2p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:3p | revise | [must] i18n.en: “And you(?), Telipin[u]” → “And Telipin[u]”. nu-za-ta: the pronoun -tta 'you' is only dative or accusative, never the subject, and it stands before -za in the enclitic chain; after -za only a particle can stand. TLHdig's second analysis, nu=za=(a)šta, is therefore the right one (order of the enclitic chain as in Hoffner and Melchert's grammar, from memory). 'And you(?)' reads as an address or a subject. / [should] notes.official: “partly spoken to him.” → “partly spoken to him, as line 10′ shows ('your soul').”. With 'you' gone from line 3′ the note should name where the address is certain. |
| 1.II:4p | revise | [should] notes.official: “'He' is the person who performs the ritual;” → “'He' is probably the person who performs the ritual;”. The subject is not named and the end of the line is lost; line 3′ says itself that the performer is not preserved. |
| 1.II:5p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:6p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:7p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. Optional change, notes.official: “The word is 'calming' in the edition's word list.” → “The word is 'calming' in the edition's word list; a scent that calms may be meant.”. waršula- is also understood as 'scent, vapour' (from memory, for the Hittitologist), and 'pleasant' fits that sense. |
| 1.II:8p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:9p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:10p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:11p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:12p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:13p | approve | Participle + ēštu. Right. |
| 1.II:14p | approve | karāz nominative; the possessive accusative would be written otherwise. Right. |
| 1.II:15p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:16p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:17p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:18p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:19p | approve | ŠÀ-it instrumental, Ì-ŠU object. Right. |
| 1.II:20p | approve | GEŠTIN-an accusative. Right. |
| 1.II:21p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:22p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:23p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:24p | approve | uddanaš dative-locative plural, takšanza ešdu. Right. |
| 1.II:25p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:26p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:27p | approve | n=aš common gender, the soul. Right. |
| 1.II:28p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:29p | revise | [should] i18n.en: “And, Telipinu, the one sprinkled(?) with fine oil,” → “And, Telipinu, on the one sprinkled(?) with fine oil,”. KASKAL-ša with papparaššanta is best taken as a goal (allative palša, 'to the road'), with the participle agreeing. 'The road, go!' treats it as a direct object of 'go'. TLHdig leaves the case open and does not list the allative. |
| 1.II:30p | revise | [should] i18n.en: “the road, go!” → “on the road, go!”. Goes with the change in 1.II:29p. / [should] notes.official: “'Go the road' means: walk on it.” → “'On the road' takes the word as the goal of 'go'; the edition's word list leaves its form open.”. Goes with the change in the English. |
| 1.II:31p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 1.II:32p | approve | 2SG middle imperative. Right. |
| 1.II:33p | approve | Participle + uet; the abl./instr. word is left open. Right. |
| 1.II:34p | revise | [should] i18n.en: “he [keeps fighting] the dark earth.” → “he [keeps striking](?) the dark earth.”. zaḫḫiškezzi is an active form with an object, 'the dark earth'. TLHdig's 'sich gegenseitig bekämpfen' (fight one another) is the sense of the middle; with an object the verb is 'hit, strike' (Kloekhorst 2008 s.v. zāḫ-, from memory). It also suits thunder. / [should] notes.official: “The first verb can also be past, 'he kept thundering'.” → “The first verb can also be past, 'he kept thundering'. The second is 'fight one another' in the edition's word list; with 'the earth' as its object, 'strike' is meant.”. Tells the reader that the sense departs from the lexical aid. |
| 1.II:35p | approve | auštat=an 'saw him'. Right. |
| 1.II:36p | approve | arnut and arāet 3SG; gender rests on Kamrushepa, noted. |

### Chapter 2

| Line | Verdict | Reason |
|---|---|---|
| 2.III:1 | approve | karpiš is nominative before n=an: a word set in front, as the dash shows. Right. |
| 2.III:2 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:3 | approve | Present tezzi; EGIR-pa 'in answer' acceptable. |
| 2.III:4 | approve | Case of Hapantali open; both readings in the note. |
| 2.III:5 | approve | warkuššuš accusative plural (with 'his' after the genitive). Right. |
| 2.III:6 | approve | dāḫḫun=za 'took for myself'. Right. |
| 2.III:7 | approve | ŠA K. UDU-ŠU 'of K.'s sheep'. Construction uncertain and noted. |
| 2.III:8 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:9 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:10 | approve | tuggaz=šet, idalu=ššit. Right. |
| 2.III:11 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:12 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. Optional change, notes.official: “The meaning of *warkuššan* is unknown.” → “The meaning of *warkuššan* is unknown; its end is probably 'his', as in 'his wrath' and 'his anger'.”. Same formula and same ending as karpiššan and kardimiyattaššan; warkuššuš in line 5 has the matching plural. |
| 2.III:13 | approve | Nominal clause; the edition counts it as one. Right. |
| 2.III:14 | approve | waršammaš dative-locative plural is the easiest case. Noted. |
| 2.III:15 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:16 | approve | warānu 3SG middle imperative of the intransitive 'burn'. Right. |
| 2.III:17 | approve | tepšuš nominative singular; =an 'it'. Right. |
| 2.III:18 | approve | The 'not' of line 17 must extend to 'make it seed': otherwise the comparison fails. English coordination leaves it as open as the Hittite. Right. |
| 2.III:19 | approve | Same for 'not' of line 18 and 'put it in the storehouse'. The '(or)' is needed. Right. |
| 2.III:20 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:21 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:22 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:23 | approve | karpiš=(m)a, 'so'. Acceptable. |
| 2.III:24 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:25 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:26 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:27 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:28 | approve | ḫatalkišni kattan 'under'. Right. |
| 2.III:29 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:30 | approve | ašanzi 'sit' or 'are', noted. |
| 2.III:31 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:32 | revise | [should] notes.official: “the edition's word list explains it as 'Stag-god'.” → “the edition's word list explains it as 'Stag-god', and the sign is also read LAMMA.”. A reader who knows other books will look for LAMMA; the edition's own web page writes it so. The glossary says this, the note does not. |
| 2.III:33 | approve | katta with dative-locative plural; (?) justified. |
| 2.III:34 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.III:35 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:9p | approve | Dative Telipinui 'from', ablative restored. Right. |
| 2B.III:10p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:11p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:12p | approve | EME-an accusative, idalun common gender: the note is right to join them. |
| 2B.III:13p | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:1pp | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:2pp | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2B.III:4pp | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:1 | approve | ḫuezta 2SG or 3SG past of ḫuittiya-; kattit=ti 'beside you' supports 'you'. |
| 2.IV:2 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:3 | approve | ḫuitti 2SG imperative. Right. |
| 2.IV:4 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:5 | approve | arāezzi 'stops': the parallel of god and pot proves the sense. |
| 2.IV:6 | approve | uttanānteš ergative plural = subject. Right. |
| 2.IV:7 | approve | arandu 3PL imperative of arae-. Right. |
| 2.IV:8 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:9 | approve | parnanza, annašnanza ergatives as subjects of tarnau. Right. |
| 2.IV:10 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:10p | approve | wawarkima has no ergative ending and =at stands on ištarniyaš; one clause with the courtyard follows the edition. (?) justified. |
| 2.IV:11 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:12 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:13 | flag-for-human | Founder item F2. Rendering and clause division are right; I support 'Sun-goddess of the earth'. |
| 2.IV:14 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:15 | approve | Neuter plural with singular arta; =šmet 'their'. Right. |
| 2.IV:16 | revise | [should] notes.official: “another scholar reads a different metal name.” → “another scholar reads the signs differently.”. The other reading is A.GAR₅ (Mazoyer 2003, 51, cited on the edition's page). It is also a writing for lead (from memory, sign list HZL), so 'a different metal name' would mislead. |
| 2.IV:17 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:18 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:19 | approve | ēpdu singular with the neuter vats. Right. |
| 2.IV:20 | approve | parna=šša 'to his house'. Right. |
| 2.IV:21 | approve | tarnaš with accusative luttai, É-er: 'let go of'. Right. |
| 2.IV:22 | approve | ḫandantati 3PL past middle. Right. |
| 2.IV:23 | approve | Subject unnamed; 'he' and the note are honest. |
| 2.IV:24 | approve | penništa 'drove': 'led' is a fair choice, and the note gives the literal sense. |
| 2.IV:25 | approve | Clause without a verb shown as such; -uš 'them' = king and queen. Right. |
| 2.IV:26 | approve | ḫuišwanni, innarauwanni dative-locative 'for'. Right. |
| 2.IV:27 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. |
| 2.IV:28 | flag-for-human | Founder item F1. The grammar is right (UDU-aš genitive; eyaz ablative in sense). 'Bag(?)' against 'fleece' is a choice for the founder; I support 'bag(?)'. |
| 2.IV:29 | revise | [should] i18n.en: “and in it grain(?), the god GÌR,” → “and in it (what is) of grain, of the god GÌR,”. ḫal-ki-aš cannot be the nominative singular, which is ḫalkiš (1.I:14p). It is genitive (TLHdig: GEN.SG first), and {d}GÌR-aš and GEŠTIN-aš fit the same case with the singular verb. The doubt mark on 'grain' hid a point of grammar; the word itself is not in doubt. / [should] notes.official: “The words 'grain', 'GÌR' and 'wine' may also mean 'what belongs to' each of them.” → “'Grain' stands in the genitive, 'of grain', and 'GÌR' and 'wine' in the next line can be read the same way: what lies there is what belongs to each of them.”. Goes with the English. |
| 2.IV:30 | revise | [should] i18n.en: “wine lies, and in it cattle” → “of wine lies, and in it cattle”. Goes with 2.IV:29. |
| 2.IV:31 | approve | MU.KAM GÍD.DA number open, noted. |
| 2.IV:32 | approve | miuš ḫalugaš nominative with SILA₄-aš genitive. Right. |
| 2.IV:33 | approve | Parsed from the Hittite; case, person, tense and clause division agree with the English. Optional change, notes.official: “none that fits for the first.” → “none that fits for the first. The second may belong with a word for hearing or obeying.”. tum(m)antiya- 'hearing, obedience' and nū- 'contentment(?)' are discussed in the dictionaries (CHD L–N; Kloekhorst 2008; from memory). To be confirmed by the Hittitologist before it is printed. |
| 2.IV:34 | approve | kunnaš wallaš nominative. Right. |
| 2.IV:35 | approve | Restored after 1.I:11p. Right. |
