# Chapter 2 Editor Report

Illuyanka (CTH 321), columns III–IV. 83 lines in 18 segments.
Editor pass: 2026-12-21, claude-opus-5-5 (editor), one pass over both chapters. Revision after two reviews: 2026-12-21.

- Chapter: `chapter-2.json`, `1.0.0-rc2`, status `editor-review`.
- Glossaries: central `6.5.0` (read only, no entry for illuyanka or purulli); book overlay `_translation-glossary.json` `1.0.1`.
- Editorial questions: 45 of 45 resolved or made founder items (F1, F3).
- Notes: `notes.official` rewritten for a general reader on 63 lines; the other 20 need none. `commentary` is empty. `textual_note` keeps the Translator's parse, with the Editor's additions marked.
- English changed on 4 lines in rc1 and on 15 lines in rc2.
- No published translation was consulted.

## Speculative entries requiring sign-off

None. No Wheel of Heaven reading is in the English, the notes or the overlay.

## Founder items

### F1. Lines of other copies beside a damaged line of A

**Issue.** The Ullikummi rule gives a line of another copy only where A is lost. In this book the source file also gives one beside a line of A that has lost words the copy preserves. There are ten such lines: B i 4′, C i 25′, C i 26′, C i 27′ (chapter 1); D iii 4′, D iii 5′, D iv 7′, D iv 8′, D iv 9′, D iv 22′ (chapter 2). The English repeats a few words there ('adorned herself', 'came', 'And').

**Options.**
1. **Keep the ten lines, each translated as its own copy writes it, with a note saying why it stands there and what it repeats. (Recommended; in the text.)**
2. Remove them and quote the copy in the note of A's line, as strictly by the Ullikummi rule. Without them the text has no 'and he began to cry out', no 'defeated' (iii 1′) and no beginning of the gods' question.
3. Carry the copy's words into A's line, bracketed. This would be a composite text.

### F3. The number in the colophon (iv 29′)

**Issue.** DUB 1{KAM} QA-T[I] can be 'one tablet, finished' or 'the first tablet, finished'.

**Options.**
1. **'One tablet, finished,' with 'the first tablet' in the note. (Recommended after review; in the text.)** The tablet says that it is finished, and the edition gives no second one. 'The first tablet' would make a reader expect a continuation. Both Reviewers prefer this wording.
2. 'The first tablet, finished,' as in the Song of Emergence and the Song of Ullikummi. The three colophons would read alike. In those books, however, the ordinal has support that is missing here: 'not finished' in the colophon, or further tablets.

TLHdig parses the number as a cardinal, but it does so for {KAM} numbers in general in these files (also UD 20{KAM}, C i 23′), so that does not decide. The Editor's first version recommended option 2 and is changed.

## Answers to the reviews

Reports: `work/reviews/reviewer-A.md`, `work/reviews/reviewer-B.md`. Every revise and every flag is answered.

### The loss marks

Both Reviewers found that the converter had dropped TLHdig's mark for further lost text. The coordinator rebuilt the source files, and the English now shows […] on every such line. The fault had led the first version to say that copy B has no gap at B i 14′. That statement is withdrawn. The verb can have stood in the break, so the line reads '[And] Hupashiya […]', with 'came' from C and H in the note. **Founder item F2 is dissolved.**

### Lines

| Line | Reviewer | Answer | Reason |
|---|---|---|---|
| D iii 2′, iii 1′, D iii 4′, iii 2′, D iii 5′, iii 3′ | A, B revise | Accepted | […] added on all six lines; the notes name the loss. The note at iii 2′ says that the eyes are not named. |
| iii 18′ | A revise; B approve | Accepted | The -a of šakuwa=ššet=a is written, as at B i 18′, so 'and' takes no parentheses. |
| iii 31′ | A revise (note) | Accepted | 'The word for the serpent'. |
| iii 33′ | A revise; B approve | Accepted | The printed text has <ma>. kāšma is TLHdig's first parse and avoids 'and … but' in one clause. The other readings are in the note. |
| iii 34′ | A, B revise | Accepted | 'Thus Kell[a] […]:', the same form as ii 9′. |
| iii 35′ | A, B revise | Accepted | […] added. |
| D iv 2′ | A revise; B approve | Accepted | The singular form does not agree with 'gods', and TLHdig gives 'später' for the same word at iii 15′. |
| iv 18′ | B revise (note); A the same remark | Accepted | C has 'and' for 'but'. |
| D iv 22′ | A, B revise | Accepted | […] added. |
| iv 29′ | A, B flag | Accepted as provisional text | See F3. |
| iv 16′ | A optional | Accepted | 'of all,': no written form carries 'them'. |
| iii 4′, D iv 8′ | B optional | Accepted | Word order explained for a reader who starts here; C's missing 'the anointed priest' named. |
| iv 12′, iv 22′ | A, remarks on approved lines | Accepted | In textual_note. |
| D iv 5′, iv 31′, iii 22′ | B, section 6 (from memory) | Accepted | 'Supplies for a cult' dropped. -ziti rests on TLHdig's reading of the next name. 'Again' dropped, because TLHdig gives 'noch' and 'dann'. |

### Glossary (both chapters)

| Entry | Reviewer | Answer |
|---|---|---|
| `restoration-notation-illuyanka` | A, B | Accepted: loss marks, Ú.[SA]L-LI, i 2 and i 26 added as applications. |
| `copy-text-and-copies-illuyanka` | A, B | Accepted: the sentence on B i 14′ is corrected. |
| `variant-name-spellings-illuyanka` | A | Accepted: the mountain has its own TLHdig entry; ii 25′ has no parse. |
| `cruxes-kept-visible-illuyanka` | A, B | Accepted: iii 33′ and D iv 2′ follow the text; claim_type `direct` to `inferred`, because the entry fixes senses that are not TLHdig's. 'he(?)' at ii 14′ is not added (see that line). |
| `heart-and-eyes-vocabulary-illuyanka` | A | Accepted. |
| `anointed-priest-and-tahpurili-illuyanka` | A | Accepted: TLHdig parses {m}taḫpurili as a personal name. |
| `order-of-the-gods-vocabulary-illuyanka` | A | Accepted. |
| `line-tense-and-word-order-illuyanka` | B | Accepted: treatment of -a and -ma added. |
| `inara-and-hupashiya-vocabulary-illuyanka` | B | Accepted. |
| `house-on-the-rock-vocabulary-illuyanka` | B | Accepted; 'weep' and 'wail' dropped. |
| `zaliyanu-and-rain-vocabulary-illuyanka` | B; A remark | Accepted. |
| `colophon-illuyanka` | A, B flag | F3. |
| `illuyanka-serpent-`, `hand-of-the-king-`, `lot-and-seats-`, `lexical-basis-…` | A, remarks on approved entries | Accepted. |

## Main decisions

- **iii 1′–3′ with D iii 3′–5′**: subjects and objects stay open in the English. The note at D iii 5′ says what lines 17′–19′ imply.
- **iii 22′, 24′**: 'and' after 'when' is kept; namma is 'then', because the preserved text has no earlier battle at the sea.
- **iii 31′–32′**: the word order and the dash are kept. The bracket on 'the serpent' is removed (decision (8)), as at B i 5′.
- **iii 29′–30′**: literal 'take in(?)'. The two possible requests are in the note.
- **Zaliyanu** is one form for the mountain and the god; TLHdig has one lemma for the god, Zali(ya)nu, and a separate entry for the mountain (overlay, `variant-name-spellings-illuyanka`).
- **Tahpurili**: a man's name on A, a title on D, as each copy writes it.
- **iv 14′** anda aranzi 'arrive inside'; **iv 12′** 'above the well', supported by D's PÚ; **D iv 22′** 'these 3 men', literal.
- **iv 32′** the edition's supply -LÚ(?) is printed; the note gives the tablet's bare UR.MAḪ.
- No quotation marks on the gods' question or on Tahpurili's answer.

## English changes

### Draft to rc1

| Line | Was | Now | Reason |
|---|---|---|---|
| III:31′ | And the Storm-god — [the serpent] | And the Storm-god — the serpent | k[a-an]: partly restored stem-final sign and a restored accusative ending, no bracket (decision (8)), as B i 5′ |
| D.IV:8′ | Thus the gods to the anointed priest, the *tahpurili*: | Thus the gods to the anointed priest, the *taḫpurili*: | an untranslated word keeps its Hittite spelling in italics, like *walḫi* |
| IV:16′ | of them all, of (the city of) Kashtama | of them all, Kashtama's | Kashtama goes with Zashhapuna (D iv 19′ has both on one line); 'the city of' dropped by the determinative rule |
| IV:18′ | [But] because she (is) [Zaliyanu]'s wife, | [But] because (she is) [Zaliyanu]'s wife, | no written form carries 'she' (decision (10)) |

### English changes in rc2

| Line | rc1 | rc2 | Reason |
|---|---|---|---|
| D.III:2′ | [But] what | [But] what […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| III:1′ | [The serpent] | [The serpent] […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| D.III:4′ | defeated. [And] | defeated. [And] […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| III:2′ | And [the heart] | And [the heart] […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| D.III:5′ | took. And [him] | took. And [him] […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| III:3′ | And him the Storm-god [too](?) | And him the Storm-god [too](?) […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| III:18′ | and the Storm-god the heart (and) his eyes | and the Storm-god the heart and his eyes | the enclitic -a of šakuwa=ššet=a is written, so 'and' is not supplied English; the same enclitic is 'And' at B i 18′ |
| III:33′ | And this(?), that one, the Storm-god, *ú(?)*-… […] | And look(?), that one, the Storm-god, *ú(?)*-… […] | the text printed has the edition's supply <ma>; with it the word is kāšma, TLHdig's first parse (a presentative), like kāša 'look' at i 21; the parse ka- 'this' + -ma would put 'but' beside 'and' |
| III:34′ | Thus Kell[a]: | Thus Kell[a] […]: | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21); a title can have stood there |
| III:35′ | When the gods | When the gods […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21) |
| D.IV:2′ | [last] […] they made, | [last(?)] […] they made, | the word is singular and has no parse; the doubt is one of meaning (decision (13)). The same word is 'afterwards' at iii 15′ |
| IV:2′ | [N]erik | […] [N]erik | the loss before the name is now marked in the source file |
| IV:16′ | of them all, Kashtama's | of all, Kashtama's | no written form carries 'them' |
| D.IV:22′ | these 3 men [in] | these 3 men [in] […] | TLHdig marks lost text after the last word (loss mark restored to the source file on 2026-12-21); the place-name stood there |
| IV:29′ | The first tablet, finished, | One tablet, finished, | both Reviewers' recommendation, taken over as the provisional text (founder item F3) |

## Editorial questions

Where no change is named, the draft's first option was kept.

| Line | Decision | Entry |
|---|---|---|
| D.III:2′ | Draft kept; rc2: […] added after 'what' | `heart-and-eyes-vocabulary-illuyanka` |
| D.III:3′ | Draft kept: 'he said' | `heart-and-eyes-vocabulary-illuyanka` |
| III:2′ | Draft kept; rc2: […] added | `heart-and-eyes-vocabulary-illuyanka` |
| III:3′ | Draft kept; rc2: […] added | `heart-and-eyes-vocabulary-illuyanka` |
| III:4′ | Draft kept: 'a poor man' | `heart-and-eyes-vocabulary-illuyanka` |
| III:5′ | Draft kept: 'he fathered a son' | `heart-and-eyes-vocabulary-illuyanka` |
| III:5′ | Draft kept: 'took as his wife' / 'took in marriage' | `heart-and-eyes-vocabulary-illuyanka` |
| III:9′ | Draft kept: 'keeps instructing' | `house-on-the-rock-vocabulary-illuyanka` |
| III:10′ | Draft kept: 'When you go' | `heart-and-eyes-vocabulary-illuyanka` |
| III:11′ | Draft kept: 'from them' = the wife's household | `heart-and-eyes-vocabulary-illuyanka` |
| III:12′ | Draft kept: 'request' | `heart-and-eyes-vocabulary-illuyanka` |
| III:18′ | rc2: 'the heart and his eyes' | `heart-and-eyes-vocabulary-illuyanka` |
| III:20′ | Draft kept: 'When in his form(?) back / to the former state he became well' | `sea-battle-and-son-vocabulary-illuyanka` |
| III:22′ | Draft kept: 'then' in both | `sea-battle-and-son-vocabulary-illuyanka` |
| III:26′ | Draft kept: '(was) with(?) the serpent' | `illuyanka-serpent-illuyanka`, `sea-battle-and-son-vocabulary-illuyanka` |
| III:29′ | Draft kept: 'take in(?)' | `sea-battle-and-son-vocabulary-illuyanka` |
| III:30′ | Draft kept: 'take pity(?) on' | `sea-battle-and-son-vocabulary-illuyanka` |
| III:31′ | Same English, spelling in the note; bracket removed by decision (8) | `illuyanka-serpent-illuyanka`, `battle-and-entreaty-vocabulary-illuyanka` |
| III:32′ | Word order and dash kept: 'And the Storm-god — the serpent / and his son he killed'; the bracket is removed | `battle-and-entreaty-vocabulary-illuyanka` |
| III:33′ | rc2: 'And look(?), that one, the Storm-god, *ú(?)*-…' | `sea-battle-and-son-vocabulary-illuyanka` |
| III:35′ | rc2: 'When the gods […]' | `speech-quotation-marks-illuyanka` |
| D.IV:1′ | Draft kept: 'the anointed priest' | `anointed-priest-and-tahpurili-illuyanka`, `order-of-the-gods-vocabulary-illuyanka` |
| D.IV:1′ | Draft kept: '[for] the anointed priest the [first] gods / [last(?)] […] they made, / and the [last] the first / gods they made' | `anointed-priest-and-tahpurili-illuyanka`, `order-of-the-gods-vocabulary-illuyanka` |
| D.IV:5′ | Draft kept: 'The harvest(?) … (is) abundant' | `order-of-the-gods-vocabulary-illuyanka` |
| D.IV:5′ | Draft kept: 'Zaliyanu' throughout | `order-of-the-gods-vocabulary-illuyanka` |
| D.IV:7′ | Draft kept: '(is) greater than the Storm-god of Nerik' | `order-of-the-gods-vocabulary-illuyanka` |
| D.IV:8′ | Each line as its copy writes it; the title now *taḫpurili* | `anointed-priest-and-tahpurili-illuyanka` |
| D.IV:9′ | Draft kept: none | `lot-and-seats-vocabulary-illuyanka` |
| IV:9′ | Draft kept: no quotation marks | `lot-and-seats-vocabulary-illuyanka` |
| IV:9′ | Draft kept: 'the chair of basalt(?)' | `lot-and-seats-vocabulary-illuyanka` |
| IV:10′ | Draft kept: 'when the anointed priests set(?) the lot' | `anointed-priest-and-tahpurili-illuyanka`, `lot-and-seats-vocabulary-illuyanka` |
| IV:12′ | Draft kept: 'above the well' | `lot-and-seats-vocabulary-illuyanka` |
| IV:13′ | Draft kept: 'he', open | `lot-and-seats-vocabulary-illuyanka` |
| IV:17′ | Changed: "Kashtama's", joined to Zashhapuna; 'greatest' kept | `order-of-the-gods-vocabulary-illuyanka` |
| IV:18′ | Draft kept with commas only; '(she is)' in parentheses | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| IV:19′ | Draft kept: '(is his) concubine' | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| D.IV:22′ | Draft kept; rc2: […] added | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| IV:21′ | Draft kept: '[are(?)]' | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| IV:22′ | Draft kept: 'from then on(?)' | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| IV:25′ | Draft kept: 'a house and a threshing floor, 3 houses of servants' | `tanipiya-and-land-gift-vocabulary-illuyanka` |
| IV:26′ | Draft kept: 'But there is a tablet' | `kella-closing-words-vocabulary-illuyanka` |
| IV:27′ | Draft kept: 'And for me / (there is) reverence(?) [for the word](?)' | `kella-closing-words-vocabulary-illuyanka` |
| IV:29′ | Founder item F3; provisional since rc2: 'One tablet, finished,' | `colophon-illuyanka` |
| IV:31′ | Draft kept: 'Piha-LÚ' | `restoration-notation-illuyanka` |
| IV:32′ | Draft kept: 'UR.MAH-LÚ(?)' | `restoration-notation-illuyanka` |

## For the Hittitologist, most important first

1. anda ēp- (iii 29′): 'include me' or 'seize me with him'; genzuwai- (iii 30′)
2. ešreš-ši … karuiliyatta (iii 20′–21′): 'form' against TLHdig 'fleece'; the syntax
3. {MUŠ}illuyankaš katta (iii 26′): 'with', 'down with' or 'under'
4. D iv 1′–4′: who makes whom first and last; appaizziyan (singular)
5. ammugga INIM-naš naḫḫān (iv 26′–27′)
6. kuit … šašanza (iv 18′–19′): the sentence and its main clause
7. āppa parā=pat (iv 22′)
8. {LÚ} or {m} taḫpurili: title or name; which copy is original
9. ḫalkueššar (D iv 5′): 'harvest', or something given to the god
10. pūl dai- (iv 10′, 15′): set, cast or draw; mān 'when' or 'like'
11. kāš(ma) apāš … ú(?)-[ (iii 33′): 'look' or 'this one'
12. {NA₄}ŠU.U (iv 9′, 12′): basalt or another stone
13. ke-e 3 LÚ{MEŠ} (D iv 22′) and ašanzi (iv 21′): 'are', 'sit' or 'remain'
14. ANA … šalliš (D iv 7′) and Kashtama (iv 16′)
15. DUB 1{KAM} QATI (iv 29′): 'one tablet' or 'first tablet'
16. The join KBo 34.33 + KUB 12.66 (rejected by J. L. Miller)

## Senses that are not TLHdig's

No statement in the notes or the overlay rests on memory alone. These senses are taken from the context and are named as such: 'form' (ešri-), 'with' (katta), 'take pity' (genzuwai-), 'look' (kāšma), 'killed' (kuen- with -kan).

## Points in the source

- iii 35′ and the other lines with a lost end: settled by the coordinator on 2026-12-21; the source file now has the loss marks.
- iv 5′–7′ and D iv 9′ differ in wording ('to the Storm-god of Nerik' / 'to Nerik'); not an error, flagged in the source.

## Glossary changes

### Central glossary

None.

### Per-translation overlay (1.0.1)

28 entries for both chapters: 10 direct, 18 inferred, 0 speculative. Cited in this chapter:

- Added: `restoration-notation-illuyanka` (claim_type: `direct`; 47 lines)
- Added: `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (claim_type: `direct`; 48 lines)
- Added: `dingir-prefix-prose-drop-convention` (claim_type: `direct`; 15 lines)
- Added: `digir-sumerian-divine-lexeme-cross-corpus` (claim_type: `direct`; 6 lines)
- Added: `copy-text-and-copies-illuyanka` (claim_type: `direct`; 55 lines)
- Added: `names-romanisation-illuyanka` (claim_type: `direct`; 19 lines)
- Added: `variant-name-spellings-illuyanka` (claim_type: `inferred`; 6 lines)
- Added: `storm-god-logogram-illuyanka` (claim_type: `direct`; 9 lines)
- Added: `line-tense-and-word-order-illuyanka` (claim_type: `direct`; 40 lines)
- Added: `speech-quotation-marks-illuyanka` (claim_type: `direct`; 19 lines)
- Added: `cruxes-kept-visible-illuyanka` (claim_type: `inferred`; 18 lines); modified in 1.0.1, was `direct`
- Added: `lexical-basis-pending-hittitologist-review-illuyanka` (claim_type: `direct`; 83 lines)
- Added: `colophon-illuyanka` (claim_type: `inferred`; 5 lines)
- Added: `illuyanka-serpent-illuyanka` (claim_type: `inferred`; 5 lines)
- Added: `battle-and-entreaty-vocabulary-illuyanka` (claim_type: `inferred`; 6 lines)
- Added: `house-on-the-rock-vocabulary-illuyanka` (claim_type: `inferred`; 1 lines)
- Added: `heart-and-eyes-vocabulary-illuyanka` (claim_type: `inferred`; 20 lines)
- Added: `sea-battle-and-son-vocabulary-illuyanka` (claim_type: `inferred`; 11 lines)
- Added: `anointed-priest-and-tahpurili-illuyanka` (claim_type: `inferred`; 7 lines)
- Added: `order-of-the-gods-vocabulary-illuyanka` (claim_type: `inferred`; 10 lines)
- Added: `lot-and-seats-vocabulary-illuyanka` (claim_type: `inferred`; 10 lines)
- Added: `tanipiya-and-land-gift-vocabulary-illuyanka` (claim_type: `inferred`; 9 lines)
- Added: `kella-closing-words-vocabulary-illuyanka` (claim_type: `inferred`; 4 lines)

## Verification (script)

refIds once each and in source order; every source field equal to the source file; brackets balanced and not nested on every line; quotation marks paired; every bracketed English word stands on a line with restored signs. Lines with restored signs and no bracket were read one by one: only a partly restored last sign, a restored accusative ending, or a particle without English is concerned. Every glossaryRef resolves, and every `appliesTo` matches the lines that cite the entry. Every line whose transliteration has '...' or '…' shows '…' in the English; there is no exception.
