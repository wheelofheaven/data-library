# Reviewer B report: illuyanka-woh, chapters 1 and 2

Reviewer: claude-opus-5-5 acting as woh-reviewer (Reviewer B). Date: 2026-12-21.

**Basis.** I read every line in the transliteration first, then its English and note. I checked them against the TLHdig Beta 0.4 files (KBo 3.7, KUB 17.5, KUB 17.6, KBo 34.33+, KBo 12.83, KBo 12.84, KBo 22.99, KUB 36.54), including the bracket markup and the mrp lemma fields. I opened the editor reports after the line-by-line reading and before writing this report. They changed no verdict. The only citable authority I used is TLHdig (G. Müller, D. Prechel, E. Rieken, D. Schwemer 2026) and its notes. I consulted no Hittite dictionary or modern translation. A sense outside TLHdig is therefore unchecked here too.

## Counts

| | approve | revise | flag-for-human |
|---|---|---|---|
| Chapter 1 (84) | 68 | 16 | 0 |
| Chapter 2 (83) | 72 | 10 | 1 |
| Glossary (28) | 20 | 7 | 1 |

Of the 26 lines to revise, 17 change the English and 9 change only a note. Lens-leakage flags: none.

## Main findings

### 1. B i 14′ has a break after 'Hupashiya' (overturns the premise of F2)

The note says 'there is no gap. The scribe seems to have left it out.' The textual note says 'TLHdig closes the line without a gap after the name.' TLHdig does not. In KUB 17.5, i 14′ ends `aš-š<del_in/>a</w> <w><del_fin/></w>`: the break opens inside the last sign and closes in a separate, empty word. The project's converter dropped that empty word, so source-hit-1.json shows only `aš-š[a]`.

This markup means that more text is lost. I tested it on copies B and C, where another copy often shows what followed.

- **Bracket closed as a separate word:** text is lost after it. C i 1′–6′ (B has the missing words), C i 24′ (verb lost), C iv 2, 15, 18, 19 and 22 (A or D has them), B i 2′, 19′, 23′ and 24′ (A or C has them).
- **Bracket closed inside the word:** the next line continues with nothing missing. C i 7′–10′, 12′, 13′, 15′, 16′, 18′–20′, 23′, 25′; B i 5′, 10′, 11′, 13′, 15′, 17′, 20′.

I found no clear exception in B and C. So *uet*, 'came', which C i 10′ and H 2′ have, probably stood in the break on B. The evidence does not support a scribal omission. A photograph would settle whether there is room.

### 2. Fourteen lines hide a loss that TLHdig marks

The same dropped markup affects these lines. Their English ends as if the line were complete:

- Chapter 1: B i 14′, C i 24′, A ii 5′, A ii 9′, A ii 16′.
- Chapter 2: D iii 2′, A iii 1′, D iii 4′, A iii 2′, D iii 5′, A iii 3′, A iii 34′, A iii 35′, D iv 22′.

The Editor lists two of them (C i 24′, A iii 35′) under 'Points in the source'. **Proposed fix:** correct the converter (parse_any.py) so that it writes ' [...]' there, rebuild the source files, then add '[…]' to the English. Until then the notes should state the loss. This matters most at A iii 2′, where words may be missing after 'the heart', and at B i 14′. The duplicates[] need the same fix. For example, B i 19′ now looks as if B left out 'a house'.

### 3. Brackets otherwise follow decisions (1)–(14)

I compared brackets in the transliteration and the English by script, then read every line with a bracket. Three lines differ from the decisions: i 2 ('of'), i 26 ('her'), ii 13′ ('in the meadow'). The 14 lines of 167 that differ in having brackets on one side only are all correct by decision (8), a partly restored last sign, or a particle without English (ii 27′, iii 29′), apart from the loss at iii 35′ named above.

### 4. Witness notes

- Correct against duplicates[]: F at i 1, 3, 5, 9; E at i 11; D at i 19; C at B i 6′, 11′, 15′; B and G at C i 15′; C and D in column IV.
- Wrong or incomplete: B i 14′ (finding 1), C i 14′ (H also has 'on top'; the gloss of {d}KAL), iv 18′ (C has 'and because').
- The ten lines of other copies are all labelled, and each note says why the line is there and what it repeats. They are clear once the note is read. Nothing in the English itself shows that the copy changes.
- Optional: several restored words are preserved on another copy, and only the internal textual_note says so (A i 27; B i 11′, 12′, 13′; C i 16′, 18′, 19′). The Ullikummi rule asks the line's note to name the copy. Either add half a sentence to each, or record that this book keeps fills in textual_note.
- Optional: D iv 8′. Copy C has *UM-MA* twice, and by the markup test it goes straight from 'to' (iv 1) to 'Tahpurili' (iv 2), without 'the anointed priest'. The note could say so.
- Optional: i 3 quotes F as 'they speak thus'; F has only the first sign of the verb, so '[they speak]'.
- Optional: i 19 cites copy D from KBo 34.33, the piece whose join is disputed. Only chapter 2 mentions the dispute.

### 5. Reading as a general reader

- The hardest passage is chapter 2, iii 1′–3′: '[The serpent] / defeated. [And] / And [the heart] / took. And [him] / And him the Storm-god'. With '[…]' at each break the reader at least sees that these are fragments of two copies.
- Chapter 1, i 28 to B i 5′ and ii 6′ to C i 27′ repeat words in the same way. The notes explain it.
- The word order (object before verb) is explained once at i 12. That is enough in chapter 1. A reader who starts with chapter 2 has no such note; I suggest one at iii 4′.
- iv 9′–13′ is one long chain without a main clause. That is how the tablet reads.
- 'He' is explained where it is unclear (ii 23′, ii 25′, iii 6′, iv 13′). A ii 26′ has no note: add that 'it' is the loaf and that 'him' is not named.

### 6. Notes from memory without a citable work

ii 16′ 'any mass of water', C i 26′ 'weep, wail', C i 14′ 'protective deities', D iv 5′ 'supplies for a cult', iv 31′ '-ziti usually read', iii 22′ 'again' for *namma*, and the modern spellings at i 10 and i 20. The notes at i 23, ii 13′, iii 20′, iii 26′ and iii 30′ already say 'still to be checked', and i 5 does too. The same words belong at ii 16′, C i 26′ and D iv 5′. I give no citation, because I have not checked one.

### 7. No Wheel of Heaven reading; no harmonising

I found neither in the English, the notes or the overlay. The first telling is not used to fill the second. The reference to chapter 1 at iii 9′ concerns the verb form only.

### 8. Terms across the chapters

Consistent: serpent, Storm-god, 'keeps instructing', request, defeated, killed, anointed priest, Zaliyanu, 'Thus X:'. Not consistent: *zik=a* ('you too' i 23, 'you' C i 19′) and contrastive -a/-ma (see the glossary table).

## Founder items

**F1, lines of other copies beside a damaged line of A: keep them (option 1).** Without them the reader loses the plea to go home, 'defeated', 'took' and the start of the gods' question. Add '[…]' to the broken lines, and if the reader page allows it, show the copy's letter beside these ten lines.

**F2, B i 14′: neither option as worded.** Both assume that B has no break, and TLHdig marks one. Print '[And] Hupashiya […]' and give 'came' from C and H in the note. Do not print '(came)': parentheses are for English supplied for idiom.

**F3, the colophon: 'One tablet, finished,' (option 2), with 'the first tablet' in the note.** The tablet says that it is finished, the edition gives no second one, and TLHdig parses the number as a cardinal, though that alone does not decide. 'The first tablet' leads a reader to expect a second. The two earlier books are works of several tablets, so their wording is not a close parallel. The Akkadogram also allows the other reading, so this is the founder's choice.

## Verdicts by line

Approve means that the source was read, the English is defensible, the brackets follow the decisions, and the note is right against duplicates[].


### Chapter 1

| Line | Copy | Verdict | Reason and proposed wording |
|---|---|---|---|
| ILLU-WOH-1.I:1 | A i 1 | approve | — |
| ILLU-WOH-1.I:2 | A i 2 | revise | English: '[of the Storm-god](?) of heaven …'. The genitive ending -aš(?) is itself restored, so 'of' is not '(of)', supplied English, but part of the bracketed word (decision (3)). Note: replace "'(of)' is supplied" with "The restored form can be 'of the Storm-god' or the subject, 'the Storm-god'." |
| ILLU-WOH-1.I:3 | A i 3 | approve | — |
| ILLU-WOH-1.I:4 | A i 4 | approve | — |
| ILLU-WOH-1.I:5 | A i 5 | revise | Note only. TLHdig has 'schlafen' and 'festdrücken'; it has no 'rest'. Read: "TLHdig gives 'sleep' or 'press down' for the form". (The overlay already has 'sleep'.) |
| ILLU-WOH-1.I:6 | A i 6 | approve | — |
| ILLU-WOH-1.I:7 | A i 7 | revise | Note only. 'Hittite begins the main clause after when or if with nu' is too general: C i 19′ and C i 23′ in this chapter have none. Read: 'Hittite often begins …'; and 'The and is kept wherever nu is written.' |
| ILLU-WOH-1.I:8 | A i 8 | approve | — |
| ILLU-WOH-1.I:9 | A i 9 | approve | — |
| ILLU-WOH-1.I:10 | A i 10 | approve | — |
| ILLU-WOH-1.I:11 | A i 11 | approve | — |
| ILLU-WOH-1.I:12 | A i 12 | approve | — |
| ILLU-WOH-1.I:13 | A i 13 | approve | — |
| ILLU-WOH-1.I:14 | A i 14 | approve | — |
| ILLU-WOH-1.I:15 | A i 15 | approve | — |
| ILLU-WOH-1.I:16 | A i 16 | approve | — |
| ILLU-WOH-1.I:17 | A i 17 | approve | — |
| ILLU-WOH-1.I:18 | A i 18 | approve | — |
| ILLU-WOH-1.I:19 | A i 19 | approve | — |
| ILLU-WOH-1.I:20 | A i 20 | approve | — |
| ILLU-WOH-1.I:21 | A i 21 | approve | — |
| ILLU-WOH-1.I:22 | A i 22 | approve | — |
| ILLU-WOH-1.I:23 | A i 23 | approve | — |
| ILLU-WOH-1.I:24 | A i 24 | approve | — |
| ILLU-WOH-1.I:25 | A i 25 | approve | — |
| ILLU-WOH-1.I:26 | A i 26 | revise | English: '[And he] slept [with] her.' In [na-aš kat-t]i-ši only katti 'with' is restored; -ši 'her' is preserved, and in a written group only the restored element is bracketed (bracket rule; TLHdig katti=ši on B and C i 13′). |
| ILLU-WOH-1.I:27 | A i 27 | approve | — |
| ILLU-WOH-1.I:28 | A i 28 | approve | — |
| ILLU-WOH-1B.I:4p | B i 4′ | approve | — |
| ILLU-WOH-1.I:29 | A i 29 | approve | — |
| ILLU-WOH-1B.I:5p | B i 5′ | approve | — |
| ILLU-WOH-1B.I:6p | B i 6′ | approve | — |
| ILLU-WOH-1B.I:7p | B i 7′ | approve | — |
| ILLU-WOH-1B.I:8p | B i 8′ | approve | — |
| ILLU-WOH-1B.I:9p | B i 9′ | approve | — |
| ILLU-WOH-1B.I:10p | B i 10′ | approve | — |
| ILLU-WOH-1B.I:11p | B i 11′ | approve | — |
| ILLU-WOH-1B.I:12p | B i 12′ | approve | — |
| ILLU-WOH-1B.I:13p | B i 13′ | approve | — |
| ILLU-WOH-1B.I:14p | B i 14′ | revise | English: 'do not want to go any longer. [And] Hupashiya […]'. Note: "The end of the line is lost on copy B. Copies C and H have 'came' here: 'And Hupashiya came'." See finding 1. The present note ('there is no gap. The scribe seems to have left it out') is contradicted by TLHdig's markup. |
| ILLU-WOH-1B.I:15p | B i 15′ | approve | — |
| ILLU-WOH-1B.I:16p | B i 16′ | approve | — |
| ILLU-WOH-1B.I:17p | B i 17′ | approve | — |
| ILLU-WOH-1B.I:18p | B i 18′ | approve | — |
| ILLU-WOH-1C.I:14p | C i 14′ | revise | Note only. Copy H also has 'on top' (H 6′ še-er), and TLHdig glosses {d}KAL 'Hirschgott', stag-god, not 'protective deities'. Read: "copies G and H have 'on top' at this point, and G then has 'a house'. Where C names Inara, copy G writes {d}KAL, which TLHdig explains as a stag-god." |
| ILLU-WOH-1C.I:15p | C i 15′ | approve | — |
| ILLU-WOH-1C.I:16p | C i 16′ | approve | — |
| ILLU-WOH-1C.I:17p | C i 17′ | approve | — |
| ILLU-WOH-1C.I:18p | C i 18′ | approve | — |
| ILLU-WOH-1C.I:19p | C i 19′ | revise | Note wanted. zi-ig-ga is the same form as zi-ik-ka₄ in A i 23, given there as 'you too'; here it is plain 'you'. Add: "'You' is stressed in the Hittite ('you, for your part'); the same form is 'you too' in line 23." |
| ILLU-WOH-1C.I:20p | C i 20′ | approve | — |
| ILLU-WOH-1C.I:21p | C i 21′ | approve | — |
| ILLU-WOH-1C.I:22p | C i 22′ | approve | — |
| ILLU-WOH-1C.I:23p | C i 23′ | revise | Note only. The -a of a-pa-a-ša (TLHdig -ma, 'but') has no English and the reader is not told. Add: "A small word meaning 'but' stands with 'he' and is not translated." |
| ILLU-WOH-1C.I:24p | C i 24′ | revise | English: add '[…]' after 'children'. TLHdig leaves the break open after -[ŠU], and the note already says that the verb is lost. Finding 2. |
| ILLU-WOH-1.II:5p | A ii 5′ | revise | English: '[his](?) wife(?) […]'. Finding 2. |
| ILLU-WOH-1.II:6p | A ii 6′ | approve | — |
| ILLU-WOH-1C.I:25p | C i 25′ | approve | — |
| ILLU-WOH-1.II:7p | A ii 7′ | approve | — |
| ILLU-WOH-1C.I:26p | C i 26′ | revise | Note only. TLHdig gives only 'schreien'. 'Weep' and 'wail' are from memory: add 'this is still to be checked', as at the other such notes. |
| ILLU-WOH-1.II:8p | A ii 8′ | approve | — |
| ILLU-WOH-1C.I:27p | C i 27′ | approve | — |
| ILLU-WOH-1.II:9p | A ii 9′ | revise | English: '[Thus] In[ara]: […]'. Finding 2; her words may have begun on this line. |
| ILLU-WOH-1.II:10p | A ii 10′ | approve | — |
| ILLU-WOH-1.II:11p | A ii 11′ | approve | — |
| ILLU-WOH-1.II:12p | A ii 12′ | approve | — |
| ILLU-WOH-1.II:13p | A ii 13′ | revise | English: 'The Storm-god in the meadow(?) …[…]'. Ú.[SA]L-LI: the first sign and the complement are preserved, and SAL is a partly restored last element of a compound logogram, which does not bracket it (decision (8): NU.G[ÁL], KÙ.S[I₂₂]). |
| ILLU-WOH-1.II:14p | A ii 14′ | approve | — |
| ILLU-WOH-1.II:15p | A ii 15′ | approve | — |
| ILLU-WOH-1.II:16p | A ii 16′ | revise | English: '[… …] her(?) house, [and] of the flood […]'. Finding 2. Note: 'a word that may mean any mass of water' is not in TLHdig ('Flut'); add 'still to be checked' or cut. |
| ILLU-WOH-1.II:17p | A ii 17′ | revise | Note only. The edition corrects the first sign of 'set' (da!). The notation rule requires the note to say so, as i 18 does. Add: 'The first sign of set is corrected by the edition.' |
| ILLU-WOH-1.II:18p | A ii 18′ | approve | — |
| ILLU-WOH-1.II:19p | A ii 19′ | approve | — |
| ILLU-WOH-1.II:20p | A ii 20′ | approve | — |
| ILLU-WOH-1.II:21p | A ii 21′ | approve | — |
| ILLU-WOH-1.II:22p | A ii 22′ | approve | — |
| ILLU-WOH-1.II:23p | A ii 23′ | revise | Note only. TLHdig's glosses are 'hand over', 'bow', 'make wet'; 'allotted' is not one of them, so 'also gives' misleads. 'Rain' can itself be the subject (TLHdig ḫé-u-uš also nominative singular), which removes 'he'. Read: "'Allotted' is not certain: TLHdig gives 'hand over', 'bow' and 'make wet'. 'Rain' could also be the subject." |
| ILLU-WOH-1.II:24p | A ii 24′ | approve | — |
| ILLU-WOH-1.II:25p | A ii 25′ | approve | — |
| ILLU-WOH-1.II:26p | A ii 26′ | approve | — |
| ILLU-WOH-1.II:27p | A ii 27′ | approve | — |
| ILLU-WOH-1.II:28p | A ii 28′ | approve | — |
| ILLU-WOH-1.II:29p | A ii 29′ | approve | — |
| ILLU-WOH-1.II:30p | A ii 30′ | approve | — |

### Chapter 2

| Line | Copy | Verdict | Reason and proposed wording |
|---|---|---|---|
| ILLU-WOH-2D.III:1p | D iii 1′ | approve | — |
| ILLU-WOH-2D.III:2p | D iii 2′ | revise | English: '[But] what […]'. Finding 2. |
| ILLU-WOH-2D.III:3p | D iii 3′ | approve | — |
| ILLU-WOH-2.III:1p | A iii 1′ | revise | English: '[The serpent] […]'. Finding 2. |
| ILLU-WOH-2D.III:4p | D iii 4′ | revise | English: 'defeated. [And] […]'. Finding 2. |
| ILLU-WOH-2.III:2p | A iii 2′ | revise | English: 'And [the heart] […]'. Finding 2. Add to the note: 'More words may be lost after heart.' The eyes, which the son later recovers, are not named in what survives here. |
| ILLU-WOH-2D.III:5p | D iii 5′ | revise | English: 'took. And [him] […]'. Finding 2. |
| ILLU-WOH-2.III:3p | A iii 3′ | revise | English: 'And him the Storm-god [too](?) […]'. Finding 2; the note already says that the rest is lost. |
| ILLU-WOH-2.III:4p | A iii 4′ | approve | — |
| ILLU-WOH-2.III:5p | A iii 5′ | approve | — |
| ILLU-WOH-2.III:6p | A iii 6′ | approve | — |
| ILLU-WOH-2.III:7p | A iii 7′ | approve | — |
| ILLU-WOH-2.III:8p | A iii 8′ | approve | — |
| ILLU-WOH-2.III:9p | A iii 9′ | approve | — |
| ILLU-WOH-2.III:10p | A iii 10′ | approve | — |
| ILLU-WOH-2.III:11p | A iii 11′ | approve | — |
| ILLU-WOH-2.III:12p | A iii 12′ | approve | — |
| ILLU-WOH-2.III:13p | A iii 13′ | approve | — |
| ILLU-WOH-2.III:14p | A iii 14′ | approve | — |
| ILLU-WOH-2.III:15p | A iii 15′ | approve | — |
| ILLU-WOH-2.III:16p | A iii 16′ | approve | — |
| ILLU-WOH-2.III:17p | A iii 17′ | approve | — |
| ILLU-WOH-2.III:18p | A iii 18′ | approve | — |
| ILLU-WOH-2.III:19p | A iii 19′ | approve | — |
| ILLU-WOH-2.III:20p | A iii 20′ | approve | — |
| ILLU-WOH-2.III:21p | A iii 21′ | approve | — |
| ILLU-WOH-2.III:22p | A iii 22′ | approve | — |
| ILLU-WOH-2.III:23p | A iii 23′ | approve | — |
| ILLU-WOH-2.III:24p | A iii 24′ | approve | — |
| ILLU-WOH-2.III:25p | A iii 25′ | approve | — |
| ILLU-WOH-2.III:26p | A iii 26′ | approve | — |
| ILLU-WOH-2.III:27p | A iii 27′ | approve | — |
| ILLU-WOH-2.III:28p | A iii 28′ | approve | — |
| ILLU-WOH-2.III:29p | A iii 29′ | approve | — |
| ILLU-WOH-2.III:30p | A iii 30′ | approve | — |
| ILLU-WOH-2.III:31p | A iii 31′ | approve | — |
| ILLU-WOH-2.III:32p | A iii 32′ | approve | — |
| ILLU-WOH-2.III:33p | A iii 33′ | approve | — |
| ILLU-WOH-2.III:34p | A iii 34′ | revise | English: 'Thus Kell[a] […]:'. Finding 2. Add to the note: 'The end of the line is lost; a title may have followed the name.' |
| ILLU-WOH-2.III:35p | A iii 35′ | revise | English: 'When the gods […]'. Finding 2; the source flag says the same of this line. |
| ILLU-WOH-2D.IV:1p | D iv 1′ | approve | — |
| ILLU-WOH-2D.IV:2p | D iv 2′ | approve | — |
| ILLU-WOH-2D.IV:3p | D iv 3′ | approve | — |
| ILLU-WOH-2D.IV:4p | D iv 4′ | approve | — |
| ILLU-WOH-2D.IV:5p | D iv 5′ | approve | — |
| ILLU-WOH-2D.IV:6p | D iv 6′ | approve | — |
| ILLU-WOH-2D.IV:7p | D iv 7′ | approve | — |
| ILLU-WOH-2.IV:1p | A iv 1′ | approve | — |
| ILLU-WOH-2.IV:2p | A iv 2′ | approve | — |
| ILLU-WOH-2.IV:3p | A iv 3′ | approve | — |
| ILLU-WOH-2D.IV:8p | D iv 8′ | approve | — |
| ILLU-WOH-2.IV:4p | A iv 4′ | approve | — |
| ILLU-WOH-2D.IV:9p | D iv 9′ | approve | — |
| ILLU-WOH-2.IV:5p | A iv 5′ | approve | — |
| ILLU-WOH-2.IV:6p | A iv 6′ | approve | — |
| ILLU-WOH-2.IV:7p | A iv 7′ | approve | — |
| ILLU-WOH-2.IV:8p | A iv 8′ | approve | — |
| ILLU-WOH-2.IV:9p | A iv 9′ | approve | — |
| ILLU-WOH-2.IV:10p | A iv 10′ | approve | — |
| ILLU-WOH-2.IV:11p | A iv 11′ | approve | — |
| ILLU-WOH-2.IV:12p | A iv 12′ | approve | — |
| ILLU-WOH-2.IV:13p | A iv 13′ | approve | — |
| ILLU-WOH-2.IV:14p | A iv 14′ | approve | — |
| ILLU-WOH-2.IV:15p | A iv 15′ | approve | — |
| ILLU-WOH-2.IV:16p | A iv 16′ | approve | — |
| ILLU-WOH-2.IV:17p | A iv 17′ | approve | — |
| ILLU-WOH-2.IV:18p | A iv 18′ | revise | Note only. Copy C differs: [ku-it]-⸢ta⸣ is 'and because' (TLHdig -ya), where A and D have 'but because' (-ma). Add: "Copy C has 'and' for 'but'." |
| ILLU-WOH-2.IV:19p | A iv 19′ | approve | — |
| ILLU-WOH-2.IV:20p | A iv 20′ | approve | — |
| ILLU-WOH-2D.IV:22p | D iv 22′ | revise | English: 'these 3 men [in] […]'. Finding 2; the place name stood in the break. |
| ILLU-WOH-2.IV:21p | A iv 21′ | approve | — |
| ILLU-WOH-2.IV:22p | A iv 22′ | approve | — |
| ILLU-WOH-2.IV:23p | A iv 23′ | approve | — |
| ILLU-WOH-2.IV:24p | A iv 24′ | approve | — |
| ILLU-WOH-2.IV:25p | A iv 25′ | approve | — |
| ILLU-WOH-2.IV:26p | A iv 26′ | approve | — |
| ILLU-WOH-2.IV:27p | A iv 27′ | approve | — |
| ILLU-WOH-2.IV:28p | A iv 28′ | approve | — |
| ILLU-WOH-2.IV:29p | A iv 29′ | flag-for-human | F3. I recommend 'One tablet, finished,' with 'the first tablet' in the note. The founder decides. |
| ILLU-WOH-2.IV:30p | A iv 30′ | approve | — |
| ILLU-WOH-2.IV:31p | A iv 31′ | approve | — |
| ILLU-WOH-2.IV:32p | A iv 32′ | approve | — |
| ILLU-WOH-2.IV:33p | A iv 33′ | approve | — |

## Glossary

| Entry | claim_type | Verdict | Reason |
|---|---|---|---|
| restoration-notation-illuyanka | direct | revise | Add Ú.[SA]L-LI (ii 13′) as an unbracketed example of decision (8). Add one application: a break that TLHdig leaves open after the last word is '[…]' in the English. |
| lacuna-bracket-convention-sumerian-mesopotamian-project-standard | direct | approve | A method or a plain gloss; direct is right. |
| dingir-prefix-prose-drop-convention | direct | approve | A method or a plain gloss; direct is right. |
| digir-sumerian-divine-lexeme-cross-corpus | direct | approve | A method or a plain gloss; direct is right. |
| copy-text-and-copies-illuyanka | direct | revise | 'B i 14′ writes no verb after Hupashiya, without a break' is wrong (finding 1). The claim about the ten added lines is right. |
| names-romanisation-illuyanka | direct | approve | A method or a plain gloss; direct is right. |
| variant-name-spellings-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| storm-god-logogram-illuyanka | direct | approve | A method or a plain gloss; direct is right. |
| line-tense-and-word-order-illuyanka | direct | revise | Add how contrastive -a/-ma is treated: 'But' at C i 21′, iii 6′ and iii 13′, but untranslated at C i 19′ and C i 23′. |
| speech-quotation-marks-illuyanka | direct | approve | Direct is right for a convention. i 13 has no quotative; the entry says so. |
| cruxes-kept-visible-illuyanka | direct | downgrade-claim-type | direct to inferred. The entry fixes senses ('thrive', 'join', 'form', 'with', 'take pity') that its own rationale says are not TLHdig's and are unchecked. Those are readings, not textual facts. Also: 'in the meadow(?)' without a bracket. |
| lexical-basis-pending-hittitologist-review-illuyanka | direct | approve | A method or a plain gloss; direct is right. |
| colophon-illuyanka | inferred | flag-for-human | F3. Inferred is right. The parallel with the other two books is weak, because those colophons belong to works of several tablets. |
| illuyanka-serpent-illuyanka | inferred | approve | Checked by script: every spelling in the eight TLHdig files has {MUŠ}, none has {m} or {d}. The statement about 'most Hittitologists' is marked as from memory. |
| purulli-festival-and-growth-vocabulary-illuyanka | inferred | approve | The entry gives TLHdig's glosses correctly ('sleep', 'press down'); the note at i 5 does not. |
| battle-and-entreaty-vocabulary-illuyanka | inferred | approve | The entry names what TLHdig does not state ('killed'). |
| feast-and-drinks-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| inara-and-hupashiya-vocabulary-illuyanka | inferred | revise | '[And he] slept [with] her.' |
| house-on-the-rock-vocabulary-illuyanka | inferred | revise | 'in the meadow(?)' without a bracket. Say that 'weep' and 'wail' for wešk- are not in TLHdig ('schreien'). |
| hand-of-the-king-and-flood-vocabulary-illuyanka | inferred | approve | Inferred is right. The entry says that 'into the hand' cannot be confirmed. |
| zaliyanu-and-rain-vocabulary-illuyanka | inferred | revise | Say that 'rain' can also be nominative, and that 'allotted' is not a TLHdig gloss. |
| heart-and-eyes-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| sea-battle-and-son-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| anointed-priest-and-tahpurili-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| order-of-the-gods-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| lot-and-seats-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| tanipiya-and-land-gift-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |
| kella-closing-words-vocabulary-illuyanka | inferred | approve | The claim_type fits, and the rationale agrees with the TLHdig glosses and says where it goes beyond them. |

No entry is speculative. The inferred entries that rest on memory ('thrive', 'join', 'form', 'with', 'take pity') say so. A Hittitologist still has to confirm them.

## Status

Recommended: `awaiting-human`. I changed no chapter, glossary or source file, so the report block has still to be added to the chapter JSON by the coordinator.
