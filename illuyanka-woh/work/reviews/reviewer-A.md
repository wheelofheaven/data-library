# Reviewer A: illuyanka-woh, chapters 1 and 2

Reviewer: claude-opus-5-5 acting as woh-reviewer (Reviewer A). Date: 2026-12-21. Emphasis: grammar and lexicon.

**Basis.** Every line was parsed from the transliteration and compared with TLHdig's lemma fields in the eight XML files. The verdicts were formed before the Editor's reports were read. No Hittite dictionary, published translation or photograph was consulted; anything not taken from TLHdig is marked 'from memory'. The source fields of all 167 lines equal the source files.

## Result

- Lines: 141 approve, 25 revise (19 change the English, 6 only a note), 1 flag-for-human.
- Glossary: 20 approve, 7 revise, 1 flag-for-human. No claim_type needs changing.
- Lens leakage: none. No Wheel of Heaven reading in the English, notes or overlay.
- The two tellings are not harmonised. The note at D iii 5′ draws only on later lines of the same telling.
- Recommended status: `awaiting-human`. The chapter files were not changed.

## Main finding: 14 lines hide a break at their end

TLHdig marks lost text after a partly restored word by leaving the bracket open into an empty word; its cuneiform line then ends in ▒. `parse_any.py` removes the space before a closing bracket, so 'š[a ]' became 'š[a]' and the loss vanished from the source files. In the four main copies every line with that markup ends in ▒, and of the 57 lines whose bracket closes inside the last word only two do (C i 14′ and C iv 20, which end in lost-word placeholders).

Affected: A ii 5′, ii 9′, ii 16′, iii 1′, iii 2′, iii 3′, iii 34′, iii 35′; B i 14′; C i 24′; D iii 2′, iii 4′, iii 5′, iv 22′. The Editor noticed two of them (C i 24′, iii 35′).

This overturns the premise of founder item F2. The English can show the loss with […] now. Whether the source files are regenerated is for the coordinator to decide. Other books converted with the same script may have the same fault; I did not check them systematically.

## Lines to revise

**A i 2** — (of) the [Storm-god](?) of heaven … → **[of the Storm-god](?) of heaven …**

The restored ending -aš can itself be the genitive (TLHdig DN.HITT.GEN.SG), and the draft reads it so. 'Of' is then the case ending, not a supplied word: decision (3) puts it in the bracket. The note's "'(of)' is supplied" should become: "'Of' reads the restored ending as a genitive; the form could also be the subject."

**A i 5** — English stands. Note and textual_note only: 'sleep, rest' → **'sleep'**

TLHdig's gloss is 'schlafen' (or 'festdrücken'). 'Rest' is not in TLHdig, although the note attributes it to TLHdig. 'Thrive(?)' for a verb šešd- is sound to my knowledge (from memory, not checked).

**A i 21** — English stands. Add to note: **'To' is not written here, as it is in line 24 (A-NA); 'Thus Inara: “Hupashiya, look …”' is also possible.**

The textual_note calls ḫu-u-pa-ši-ia a dative as if this were given. TLHdig has no parse, line 24 writes A-NA before the name, and the bare stem could be a vocative. TLHdig's clause 19 begins at kāša, which favours the English as it stands.

**A i 25** — English stands. Add to note: **'I will come' may only introduce the next verb ('then I will do …').**

TLHdig puts uwami and iyami (line 26) in one clause (23), with no connective between them. That is the pattern of the auxiliary use of uwa- 'come' (Hoffner–Melchert's grammar treats it; from memory). The reader now sees two separate acts and is not told.

**B i 13′** — English stands. In the note, 'without the negation it means 'then'' → **'it can also mean 'then' or 'again': 'do not want to go down again' is possible'**

The note at iii 22′ says that namma can mean 'again'; this one leaves it out, and here 'again' suits the scene well (they have just come up from the hole). kattanda with TLHdig's genitive, nūmān with the present: correct.

**B i 14′** — do not want to go any longer. [And] Hupashiya — → **do not want to go any longer. [And] Hupashiya […]**

**Main finding.** The note says that 'there is no gap' and that the scribe 'seems to have left it out'. The XML has `ḫu-u-pa-ši-ia-aš-š[a` followed by an empty word holding only the closing bracket, and the sign line ends 𒊭▒. TLHdig therefore marks lost space after the name, where the verb can have stood. C i 10′ and H 2′ have uet. The dash and the scribal-omission claim must go. Proposed note: "The end of the line is lost on B. Copies C and H have 'came': 'And Hupashiya came.'"

**C i 24′** — … and his wife (and) [his] children → **… and his wife (and) [his] children […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The note already says that the verb is lost; the text should show it.

**A ii 5′** — [his](?) wife(?) → **[his](?) wife(?) […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The verb missing from C i 24′ may have stood here.

**A ii 9′** — [Thus] In[ara]: → **[Thus] In[ara …]:**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. An addressee can have stood there, as in lines i 21 and i 24.

**A ii 13′** — English stands. Textual_note: '-LI taken as a dative-locative complement' → **'-LI is an Akkadian complement (transliterated in capitals)'**

TLHdig prints -LI in capitals, so it is not a Hittite case ending. Ú.SAL-LI stands for Akkadian ušallu 'meadow, river-land' (from memory; CAD to be checked). 'In' is then supplied by the context; the note should say so.

**A ii 14′** — he. And him *nak*-… […] → **he(?). And him *nak*-… […]**

apāš is the last word of clause 58, where a verb is expected. TLHdig also lists a verb form for a-pa-a-aš ('fertig sein', 3SG.PST). The textual_note gives only the pronoun and does not mention the difficulty.

**A ii 16′** — [… …] her(?) house, [and] of the flood → **[… …] her(?) house, [and] of the flood […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. This matters for the sense: the noun that 'of the flood' depends on (compare 'the river(?)' in 20′) can have stood here. The textual_note's 'is lost, or is the river(?) of line 20′' should give the break as the first explanation.

**D iii 2′** — [But] what → **[But] what […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss.

**A iii 1′** — [The serpent] → **[The serpent] […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The person defeated may have stood here.

**D iii 4′** — defeated. [And] → **defeated. [And] […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss.

**A iii 2′** — And [the heart] → **And [the heart] […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss.

**D iii 5′** — took. And [him] → **took. And [him] […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss.

**A iii 3′** — And him the Storm-god [too](?) → **And him the Storm-god [too](?) […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The note says that the rest is lost; without […] the line reads as a complete sentence.

**A iii 18′** — and the Storm-god the heart (and) his eyes → **and the Storm-god the heart and his eyes**

A connective is written: šakuwa=ššet=a, which TLHdig analyses as -ma. The same enclitic, with the same TLHdig analysis, is a plain 'And' at B i 18′ (DINGIR{MEŠ}-ša). Parentheses are for words no written form carries. The note's "'(and)' is supplied" should go.

**A iii 31′** — English stands. Note: 'The serpent's name-word' → **'The word for the serpent'**

'Name-word' works against ruling D3, that illuyanka- is an ordinary noun.

**A iii 33′** — And this(?), that one, the Storm-god, … → **And look(?), that one, the Storm-god, *ú(?)*-… […]**

The edition supplies <ma>, and the notation reads such a supply as part of the text. With it the word is kāšma, TLHdig's first parse (the presentative REF2), beside kāša 'Look' at i 21 and B i 7′. 'This' without -ma translates the tablet's uncorrected form, not the text printed; if 'this' is kept it must be 'but this one(?)'. The other reading stays in the note.

**A iii 34′** — Thus Kell[a]: → **Thus Kell[a …]:**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. His title may have stood there, as in i 1 and the colophon. The note says nothing of this.

**A iii 35′** — When the gods → **When the gods […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The Editor saw this for iii 35′ and C i 24′ only, and concluded that the English cannot show it; it can.

**D iv 2′** — [last] […] they made, → **[last(?)] […] they made,**

appaizziyan does not agree with the plural 'gods', TLHdig has no parse, and an adverb ('afterwards') is possible, as the textual_note itself says. The doubt is one of meaning, so (?) goes inside (decision (13)). The reader's note should add: 'or 'afterwards''.

**D iv 22′** — these 3 men [in] → **these 3 men [in] […]**

TLHdig prints a break after this word (the last bracket stays open into an empty word, and its cuneiform line ends in ▒). The source conversion dropped it, so the English shows no loss. The lost word is the place-name preserved on A iv 20′.

## Flag for human

**A iv 29′** — The first tablet, finished, → I recommend **One tablet, finished,**

Founder item F3; see below.

## Founder items

**F1 (ten lines of other copies beside a damaged line of A): agree with option 1, keep them.** Each is labelled, translated as its own copy writes it, and explained in its note. Without them the text loses 'defeated', 'took' and 'began to cry out', and option 3 would make a composite text. With […] added at the ends of iii 1′ and iii 2′, the reader will also see why the next line comes from D.

**F2 (B i 14′, the missing verb): neither option; the question rests on a wrong premise.** B has a break after the name. Print '[And] Hupashiya […]', with 'came' from C and H in the note. '[came]' in the English would still carry a duplicate's word that TLHdig does not restore on B. The width of the break should be checked on the photograph.

**F3 (colophon, iv 29′): I prefer option 2, 'One tablet, finished,'.** In the Songs of Emergence and Ullikummi the ordinal is earned: those tablets are marked 'not finished', or a second tablet exists. Here the work is finished on this tablet and no second one is known, so 'the first tablet' suggests a sequel. TLHdig's cardinal does not decide it, as the Editor says. If the founder prefers one formula in all three books, the present wording is defensible with its note.

## Glossary

| Entry | Verdict | Reason |
|---|---|---|
| `restoration-notation-illuyanka` | revise | direct is right. Add: a break after a partly restored last word is shown as […] (14 lines, listed above); and [of the Storm-god](?) at i 2 under decision (3). |
| `lacuna-bracket-convention-…` | approve | Method only. |
| `dingir-prefix-prose-drop-convention` | approve | Method only. |
| `digir-sumerian-divine-lexeme-cross-corpus` | approve | TLHdig 'Gott' at each line. |
| `copy-text-and-copies-illuyanka` | revise | The sentence 'B i 14′ writes no verb after Hupashiya, without a break' is wrong (see B i 14′). The ten added lines are listed correctly. |
| `names-romanisation-illuyanka` | approve | House rule applied consistently. |
| `variant-name-spellings-illuyanka` | revise | inferred is right, but the rationale (and chapter 2's report) says that TLHdig has one lemma for the longer and shorter spellings. That holds for the god (Zali(ya)nu, DN). The mountain at ii 21′ is a separate TLHdig entry (Zaliyanu, GN), and ii 25′ has no parse. The identity of god and mountain is then wholly an inference, as the entry's third sentence rightly says. |
| `storm-god-logogram-illuyanka` | approve | TLHdig 'Wettergott' for both logograms. |
| `line-tense-and-word-order-illuyanka` | approve | Morphology checked at every cited line. |
| `speech-quotation-marks-illuyanka` | approve | Boundaries checked. i 13 is the weakest, and the rationale says why. |
| `cruxes-kept-visible-illuyanka` | revise | iii 33′ to follow the revision there; add 'he(?)' ii 14′ and '[last(?)]' D iv 2′. |
| `lexical-basis-pending-hittitologist-review-illuyanka` | approve | Honest. The list of senses beyond TLHdig could add 'look' for kāša and 'killed' for kuen- + -kan, which carry no (?) (the notes do name them). |
| `colophon-illuyanka` | flag-for-human | F3. inferred is right. |
| `illuyanka-serpent-illuyanka` | approve | The determinative and TLHdig's missing parse are checked. 'Always' and 'never' hold for these copies only: say 'in this text'. The scholarly-majority claim is properly labelled as from memory. |
| `purulli-festival-and-growth-vocabulary-illuyanka` | approve | The entry gives TLHdig's glosses correctly; the note at i 5 does not. |
| `battle-and-entreaty-vocabulary-illuyanka` | approve | Glosses match TLHdig. |
| `feast-and-drinks-vocabulary-illuyanka` | approve | Glosses match TLHdig. 'Got drunk' rightly left to the Hittitologist. |
| `inara-and-hupashiya-vocabulary-illuyanka` | approve | Glosses match TLHdig. |
| `house-on-the-rock-vocabulary-illuyanka` | approve | šuwaye- 'look' is TLHdig's only parse; the ablative 'from the window' also suits it better than 'push'. |
| `hand-of-the-king-and-flood-vocabulary-illuyanka` | approve | Add the break at the end of ii 16′ to the rationale. |
| `zaliyanu-and-rain-vocabulary-illuyanka` | approve | Add the counter-evidence named at ii 25′. |
| `heart-and-eyes-vocabulary-illuyanka` | revise | 'the heart (and) his eyes' → 'the heart and his eyes'. The restraint about iii 1′–3′ is right. |
| `sea-battle-and-son-vocabulary-illuyanka` | approve | The two senses against TLHdig are marked and labelled as from memory. |
| `anointed-priest-and-tahpurili-illuyanka` | revise | 'Taḫpurili (no parse)' is wrong for A and C: TLHdig parses {m}taḫ-pu-ri-li as a personal name (Taḫpurele / Taḫpuril[i]). Only D's {LÚ} form has no parse. |
| `order-of-the-gods-vocabulary-illuyanka` | revise | D iv 2′ '[last(?)]'; otherwise sound. |
| `lot-and-seats-vocabulary-illuyanka` | approve | Add that TLHdig lists both 'Quelle' and Arinna for D's PÚ-i. |
| `tanipiya-and-land-gift-vocabulary-illuyanka` | approve | Glosses match TLHdig. |
| `kella-closing-words-vocabulary-illuyanka` | approve | The departure from TLHdig's parse is stated. |

## Lens-leakage check

No flags. '(the wish)' i 26, '(from)' ii 25′ and '(was)' iii 26′ are visible as supplied words and explained.

## For the Hittitologist: my order

1. i 13 (verb, mood, =mu or =ma)
2. iii 29′–30′ (what the son asks for)
3. ii 16′–20′ (syntax, 'when', 'how' or 'like')
4. i 23 (ḫarp-)
5. D iv 1′–4′ (who makes whom first; appaizziyan)
6. iii 20′–21′ and 26′ (ešri-, katta)
7. iv 26′–27′ (naḫḫān)
8. ii 25′ (case of the mountain's name)


## Chapter 1: verdict per line

| Line | Verdict | Reason |
|---|---|---|
| A i 1 | approve | No verb of speaking after UM-MA. '(of)' rightly supplied: A writes nothing, F writes ŠA. |
| A i 2 | revise | See the list above. |
| A i 3 | approve | purulliyaš genitive with uttar; nu mān opens a new clause (TLHdig 3). F has no 'and when': confirmed. |
| A i 4 | approve | taranzi 3PL.PRS, with kiššan. |
| A i 5 | revise | See the list above. |
| A i 6 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 7 | approve | māi, šešzi 3SG.PRS; the festival is the object of iyanzi. 'And' after the 'when' clause is the house rule. |
| A i 8 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 9 | approve | Two nominatives; -a 'and' on the second. In the note, 'always' should be limited to this text. |
| A i 10 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 11 | approve | Nominative serpent, accusative Storm-god: the subject is right. |
| A i 12 | approve | Nominative Storm-god, ḫūmanduš accusative plural. TLHdig gives no accusative plural for DINGIR{MEŠ}-na-aš (genitive or dative); add this to the textual_note. |
| A i 13 | approve | The most doubtful line of chapter 1, and honestly marked. TLHdig lists both =ma=(a)pa and =mu=(a)pa; tiyatten is 2PL.IMP or PST ('step'), or PST of 'set'. The imperative suits an entreaty. Hittitologist to decide. |
| A i 14 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 15 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 16 | approve | palḫi can also be plural ('cauldrons of wine'): TLHdig lists NOM/ACC.PL.N, and line 17 has a plural. Worth a word in the note. |
| A i 17 | approve | palḫaš dative-locative plural with andan of line 18. |
| A i 18 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 19 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 20 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 21 | revise | See the list above. |
| A i 22 | approve | iyami 1SG.PRS; the present is right after kāša. |
| A i 23 | approve | nu=wa=mu=ššan zik=ka ḫarapḫut, 2SG.IMP.MP. 'Join(?)' goes against TLHdig's 'absondern', but -mu and -ššan support it, and it is marked. Hittitologist. |
| A i 24 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 25 | revise | See the list above. |
| A i 26 | approve | kardiyaš=taš, a genitive standing alone: '(the wish)' is rightly supplied. No gender in na-aš / -ši; the note says so. |
| A i 27 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A i 28 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 4′ | approve | Inaraš + -a + -z: correct. Added line, F1. |
| A i 29 | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 5′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 6′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 7′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 8′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 9′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 10′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 11′ | approve | ḫūmandan accusative singular; C's collective is in the note. |
| B i 12′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 13′ | revise | See the list above. |
| B i 14′ | revise | See the list above. |
| B i 15′ | approve | Accusative + instrumental. '[with a cord]' bracket right (restored case ending). |
| B i 16′ | approve | kalēliyet 3SG.PST. |
| B i 17′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| B i 18′ | approve | kuenta with -kan; ešer 3PL.PST. The note is honest about 'killed'. |
| C i 14′ | approve | peruni dative-locative; -z=ššan. Erasure and two lost words confirmed. |
| C i 15′ | approve | É-er accusative neuter, wetet 3SG.PST. |
| C i 16′ | approve | Accusative with ašašta of 17′. |
| C i 17′ | approve | ašašta 3SG.PST; n=an accusative, Inara nominative. |
| C i 18′ | approve | 3SG.PRS.IMPF, 'keeps instructing'. pāimi in 19′ is 1SG: Inara speaks. gimra allative. |
| C i 19′ | approve | zi-ig-ga carries an unrendered enclitic; G's zi-ik-ka₄- is the spelling translated 'you too' at i 23. Mention it in the textual_note. |
| C i 20′ | approve | lē + 2SG.PRS, a prohibition. |
| C i 21′ | approve | -ma on arḫa: 'but' correct. |
| C i 22′ | approve | 2SG.PRS with future sense; accusatives. |
| C i 23′ | approve | apāš=a, contrastive; 'went by' for pait. |
| C i 24′ | revise | See the list above. |
| A ii 5′ | revise | See the list above. |
| A ii 6′ | approve | Bracket and loss shown. |
| C i 25′ | approve | Inaraš=ša 'and'; gimraz ablative. Added line, F1. |
| A ii 7′ | approve | No pronoun: decision (12). |
| C i 26′ | approve | wēškiuwan dāiš 'began to'. The separate pronoun apāš=ša after a sentence about Inara marks a change of subject, which supports 'he' = Hupashiya better than 'the sense' does; add it to the textual_note. |
| A ii 8′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| C i 27′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 9′ | revise | See the list above. |
| A ii 10′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 11′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 12′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 13′ | revise | See the list above. |
| A ii 14′ | revise | See the list above. |
| A ii 15′ | approve | I-NA 'in' or 'to'; the verb is lost. |
| A ii 16′ | revise | See the list above. |
| A ii 17′ | approve | One clause with 16′ (TLHdig 61). After its noun mān can also be 'like' (as the note at iv 10′ says of the same position); add it here. |
| A ii 18′ | approve | Accusative common, object of iyaweni. |
| A ii 19′ | approve | 1PL.PRS. kuit is neuter and stands inside its clause: 'because' is the better choice. |
| A ii 20′ | approve | Nominative or genitive; noted. |
| A ii 21′ | approve | Nominal sentence. |
| A ii 22′ | approve | ḫēuš accusative plural (or nominative). |
| A ii 23′ | approve | Three TLHdig verbs; (?) kept. Ablative 'from Nerik'. |
| A ii 24′ | approve | 3SG.PRS; ḫaršin accusative. |
| A ii 25′ | approve | Acceptable because '(from)' is marked and the other reading is in the note. Against it: the ending -nu-ú is that of the subject in ii 21′, and elsewhere on this tablet the person asked is dative (-šmaš, iii 11′, 13′). Add this to the textual_note. |
| A ii 26′ | approve | n=an=ši: 'it to him'. |
| A ii 27′ | approve | Pronoun and verb both ambiguous; marked and noted. |
| A ii 28′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 29′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A ii 30′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |

Chapter 1: 72 approve, 12 revise, 0 flag-for-human.

## Chapter 2: verdict per line

| Line | Verdict | Reason |
|---|---|---|
| D iii 1′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| D iii 2′ | revise | See the list above. |
| D iii 3′ | approve | 3SG.PST; no subject written. |
| A iii 1′ | revise | See the list above. |
| D iii 4′ | revise | See the list above. |
| A iii 2′ | revise | See the list above. |
| D iii 5′ | revise | See the list above. |
| A iii 3′ | revise | See the list above. |
| A iii 4′ | approve | ŠA + genitive; the unnamed subject is noted. |
| A iii 5′ | approve | ḫašta 3SG.PST; 'she bore' is in the note. |
| A iii 6′ | approve | -aš nominative, -ma 'but'. |
| A iii 7′ | approve | Accusative daughter, genitive serpent. |
| A iii 8′ | approve | 3SG.PST. |
| A iii 9′ | approve | 3SG.PRS.IMPF, tense kept. |
| A iii 10′ | approve | 2SG.PRS. |
| A iii 11′ | approve | -šmaš dative, 'from them'; two accusatives. |
| A iii 12′ | approve | wēk 2SG.IMP. |
| A iii 13′ | approve | pait=a, -ma 'but'. |
| A iii 14′ | approve | 3SG.PST, 3PL.PST; the pronoun's ambiguity is noted. |
| A iii 15′ | approve | appezziyan + -a + -šmaš. |
| A iii 16′ | approve | apē=ya 'those too'. |
| A iii 17′ | approve | n=at neuter plural; dative + attišši. |
| A iii 18′ | revise | See the list above. |
| A iii 19′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A iii 20′ | approve | ešri- 'form' against TLHdig's 'Vlies': 'fleece' gives no sense. Marked and noted. |
| A iii 21′ | approve | Allative + 3SG.PST.MP. |
| A iii 22′ | approve | aruni and zaḫḫiya dative-locative. |
| A iii 23′ | approve | 'he [gave]': ending preserved, decision (9). |
| A iii 24′ | approve | n=an=za + accusative. |
| A iii 25′ | approve | Supine + dāiš. |
| A iii 26′ | approve | Nominal sentence; genitive + katta. 'With(?)' marked against TLHdig 'unten; unter'. |
| A iii 27′ | approve | nepiši, attišši dative-locative. |
| A iii 28′ | approve | 3SG.PST. |
| A iii 29′ | approve | anda ēp 2SG.IMP. Literal and marked; both senses in the note. Hittitologist. |
| A iii 30′ | approve | lē + 2SG.PRS; mu 'me'. Marked. |
| A iii 31′ | revise | See the list above. |
| A iii 32′ | approve | Ù DUMU-ŠU is the second object, not a second subject. The dash solves this. |
| A iii 33′ | revise | See the list above. |
| A iii 34′ | revise | See the list above. |
| A iii 35′ | revise | See the list above. |
| D iv 1′ | approve | The plural in -uš can be accusative or nominative. |
| D iv 2′ | revise | See the list above. |
| D iv 3′ | approve | -uš=ša 'and'. Order kept. |
| D iv 4′ | approve | 3PL.PST. The note is properly cautious. |
| D iv 5′ | approve | Genitive + nominative; no verb. |
| D iv 6′ | approve | Dative + DAM-SÚ, possessor construction. |
| D iv 7′ | approve | ANA + šalliš: Hittite has no comparative form. Literal sense in the note. |
| A iv 1′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A iv 2′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A iv 3′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| D iv 8′ | approve | {LÚ} on D confirmed; «nu» omitted. |
| A iv 4′ | approve | {m} on A confirmed. |
| D iv 9′ | approve | 1PL.PRS. |
| A iv 5′ | approve | A's own wording kept apart from D's. |
| A iv 6′ | approve | kuwapit 'where'. |
| A iv 7′ | approve | 1PL.PRS.MP. |
| A iv 8′ | approve | Nominative. |
| A iv 9′ | approve | 2PL.PRS.MP; plural 'you' noted. |
| A iv 10′ | approve | 3PL.PRS with a noun without a plural sign; D lacks mān. All noted. |
| A iv 11′ | approve | Relative clause; accusative Zalinun. |
| A iv 12′ | approve | wattarwa + šēr; kitta 3SG.PRS.MP. TLHdig gives D's PÚ-i as 'Quelle' and as Arinna; say so in the textual_note. |
| A iv 13′ | approve | ēšari 3SG.PRS.MP. |
| A iv 14′ | approve | Nominative plural, 3PL.PRS. |
| A iv 15′ | approve | As iv 10′. |
| A iv 16′ | approve | Genitive plural. 'Them' is supplied without parentheses; 'of all,' would be stricter (optional). |
| A iv 17′ | approve | Nominal sentence. |
| A iv 18′ | approve | Zalinui=ššaš DAM-SÚ. C writes [ku-it]-ta (TLHdig: + -ya, 'and'), against -ma on A and D; add to the textual_note. |
| A iv 19′ | approve | Nominative. |
| A iv 20′ | approve | ke-[e: last sign wholly restored, bracket right. |
| D iv 22′ | revise | See the list above. |
| A iv 21′ | approve | 3PL.PRS of three possible verbs; noted. |
| A iv 22′ | approve | C has āppan for A's āppa; name it in the textual_note. |
| A iv 23′ | approve | Nominative + ablative + participle. |
| A iv 24′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A iv 25′ | approve | Case, person, tense and brackets checked against the transliteration and TLHdig; the English agrees. |
| A iv 26′ | approve | -ma 'but'; ēšzi 'exists'. |
| A iv 27′ | approve | The impersonal participle is defensible; marked twice. Hittitologist. |
| A iv 28′ | approve | 1SG.PST. |
| A iv 29′ | flag-for-human | F3. |
| A iv 30′ | approve | ŠA governs Kella, uddanaš is genitive. |
| A iv 31′ | approve | Loss shown. |
| A iv 32′ | approve | The edition's supply printed, the tablet's form in the note. |
| A iv 33′ | approve | 3SG.PST; '(it)' supplied. |

Chapter 2: 69 approve, 13 revise, 1 flag-for-human.


## After reading the Editor's reports

No verdict changed. The reports confirmed that the Editor had seen the lost ends of C i 24′ and iii 35′ but treated them as single cases, and that F2 was written on the basis of the converted source line, not the XML.
