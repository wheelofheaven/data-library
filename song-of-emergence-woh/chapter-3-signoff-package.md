# Song of Emergence, column III — sign-off package

**Book:** `song-of-emergence-woh`, chapter 3
**Title:** Song of Emergence, Column III — the Storm-god and the bull Sheri, Ea, and the curses
**Status:** `awaiting-human` · **Version:** `1.0.0-rc1` · Provisional (book ruling 2026-12-14) · compiled 2026-12-19
**Copy text:** TLHdig Beta 0.4 (Zenodo 24373727, CC BY 4.0; Müller, Prechel, Rieken, Schwemer), edition-dependent and labelled; markup converted only (`work/scripts/parse_any.py`, `build_source3.py`). Paragraph numbers from the online edition's page for tablet A (numbers only).

**Text:** KUB 33.120 iii 1′–40′ and, after a gap of about 20 lines, iii 62″–72″ (the last eight on KUB 36.31 joined to it); tablet B, KUB 36.1, right column 1′–16′, as its own lines.

The Hittitologist review and the photo check stay open, as for columns I–II. No Hittite dictionary was reachable; meanings rest on TLHdig's lemma glosses and the Translator's and Editor's knowledge, and every note says which.

## Summary

| | |
|---|---|
| Lines | 67: 51 on tablet A (9 segments, § 18″–25‴), 16 on tablet B |
| Lines resting partly on the edition's restorations | 36 |
| Fills from tablet B | 6 (iii 28′, 31′–35′): signs TLHdig restores on A that B preserves; English kept in [ ], the note names the B line |
| A–B pairing | by shared words, else by TLHdig clause id (orchestrator); each pairing names its basis |
| Overlay glossary | v1.3.0 (with chapters 3–4) — 26 entries: 15 direct, 11 inferred, 0 speculative |
| Central glossary | unchanged (pinned 6.5.0) |
| Reviewer, lines | 57 approve, 2 revise (applied), 8 flag-for-human (ruled below) |
| Reviewer, glossary | 15 approve, 2 revise, 4 flag-for-human (revisions applied; flags ruled below) |
| Lens leakage | 0 flags |
| Transliteration | every line re-rendered from the XML by the Reviewer: all match |

## Founder rulings 2026-12-19

1. Tablet B given as its own lines, with fills and parallels (option 1)
2. Two chapters, translated in parallel
3. F1: no quotation marks at iii 22′–29′
4. Bracket rule extended to every enclitic chain (iii 14′, 32′, 33′, 68″)
5. F2: {d}UTU = "the Sun-god" (gender for the Hittitologist)
6. F3: {d}EN.KI = "Enki", as written

Every reviewer flag-for-human is covered by these rulings:

- EMRG-WOH-III:14p: The English 'leave him [alone]' brackets only the restored element of the written group [a]r-ḫa-wa-ra-an (arḫa=war=an). The founder ruling of 2026-12-19 on written groups is explicitly 'scoped to the na-aš case' (nu with…
- EMRG-WOH-III:22p: Reading checks out (menaḫḫanda mrp 'gegenüber/entgegen-', corr '!' on na; zaḫḫiya mrp zaḫḫai- 'Kampf' D/L.SG; uwanzi wē-/uwa- 3PL.PRS). But the opening quotation mark (founder item F1) rests on less than 'beginning survi…
- EMRG-WOH-III:25p: DUMU-aš mrp NOM or GEN 'Kind', both noted. {d}UTU-uš-ša mrp UTU 'Sonne(ngottheit)' DN.HITT.NOM/GEN.SG += ya. 'The Sun-god' depends on founder item F2 (the male gender is the Editor's knowledge, unchecked). Lexically defe…
- EMRG-WOH-III:29p: Reading checks out (menaḫḫanta restored except the last sign: '[against]'; zaḫḫiyanzi mrp 'sich gegenseitig bekämpfen' 3PL.PRS; parsep after). The closing quotation mark is founder item F1 (see iii 22′). The question mar…
- EMRG-WOH-III:32p: Fill verified: A [{d}E]N.⸢KI⸣, B 9′ {d}EN.⸢KI⸣ preserved. Two open points for the human: (1) 'Enki' is founder item F3. (2) '[Enki] too' leaves -a unbracketed in a word whose first signs are restored; that rests on the E…
- EMRG-WOH-III:33p: Fill verified: A [iš-t]a-ma-aš-ke-et-ta, B 10′ ⸢iš-ta⸣ preserved (damaged). The mrp1 ištamaš=ke/a- 3SG.PST.IMPF += ya CNJadd supports 'and … kept listening'. 'and [he kept listening]' brackets only the verb inside one wr…
- EMRG-WOH-B:9p: kuwat mrp 'warum?'; ḫurzakeš[i] 2SG.PRS.IMPF (last sign partly restored, no bracket needed); '(him)' supplied for the fronted object. The English 'Enki' depends on founder item F3 ({d}EN.KI has mrp ???).…
- EMRG-WOH-III:68pp: ḪUL-uešta, KAL with corr '?' kept as logograms 'KAL(?).LÍL-RI' (mrp ???), EGIR-pa 'wieder', memiškewan dāiš mrp IMPF.SUP + dai- 3SG.PST 'began to speak'. Open point: '[And] Ea' for {d}⸢A⸣.A-aš-[ša brackets only the resto…

## Open after release

Hittitologist review (ranked list in the editor report); photo check against the Mainz Fotoarchiv; words left in Hittite.

## Editor escalation report

# Chapter 3 Editor Report

Song of Emergence (CTH 344, "Kingship in Heaven"), column III of tablet A (KUB 33.120 iii 1′–40′, 62″–72″; iii 63″–70″ across the join with KUB 36.31) and the right column of tablet B (KUB 36.1 r. 1′–16′).
Editor pass: 2026-12-19, claude-opus-5-5 (editor).

- Chapter: `chapter-3.json`, now `1.0.0-rc1`, status `editor-review`. 67 lines in 9 segments.
- Central glossary pinned at `6.5.0` (read-only, grep only).
- Overlay: **not edited.** The chapter-4 Editor holds `_translation-glossary.json`, which it has written as 1.2.0 (22 entries). Every column III addition and modification is a proposal in `work/overlay-proposals-ch3.json` (21 proposals: 4 new entries, 17 modifications), built on 1.2.0. The chapter's `glossaryRefs` already use the proposed ids. `overlayGlossaryVersion` is `1.2.0`, with the proposals pending.
- Source sync: every source-carried field of the rebuilt `source-hit-3.json` is copied into the chapter. This covers:
  - `tlhdigClauseIds` on all 67 lines;
  - `editionLines` (B lines now `[]`);
  - `duplicates` with `pairing`, `parallelInA` and `alignment`;
  - `flags` (iii 35′, 37′, 40′, 67″, 72″; B 11′, 16′);
  - segment `preceding_lacuna` and `witness`.
  
  A check finds 0 mismatches against the source. The transliteration, the cuneiform and the line numbers are unchanged.
- Editorial questions: 32 of 32 resolved. Each is folded into a proposed entry or escalated below. The array is now empty.
- Notes: `notes.official` is revised on 57 of 67 lines; `commentary` stays empty, as in columns I–II.
  - No note cites a question number any more. Each "asked in Q…" is replaced by the decision.
  - A iii 26′, 27′, 28′, 29′, 30′ and 38′ now have, or extend, a *Tablet B.* paragraph that names the B line and its pairing basis.
  - B 1′, 2′, 5′, 6′ and 16′ no longer say "no counterpart". Each names its A line and says it was placed by TLHdig clause id (approximate).
  - Notes compare clause ids only with clause ids (`tlhdigClauseIds`), never A's `editionLines` with B's ids.
- `textual_note` is kept as the Translator's transliteration-side note. It is corrected on 11 lines where it was no longer true: iii 10′, 33′, 35′, 38′, 67″; B 1′, 2′, 5′, 6′, 10′, 16′.
- English is changed on 5 lines (iii 10′, 22′, 29′, 33′; B 10′). See "English changes".
- Segment labels are rewritten as sense labels from the English. `source-hit-3.json` is **not** touched. Its labels stay structural, and whether to copy the sense labels there, as in column II, is the orchestrator's call.
- Status cannot go past `editor-review` until:
  - the Hittitologist review is done (founder ruling 2026-12-14);
  - the founder has ruled on F1–F3 below.

## Speculative entries requiring sign-off

None.
None of the four proposed new entries is `speculative`, and none carries the Wheel of Heaven lens. All four are `inferred`.
The bird, the gold, the pot of beer, the curses and the "mind as much as the land" are translated as TLHdig glosses them. The notes do not interpret them.
The English, the notes, the labels and the proposals contain no Elohim, extraterrestrial, technology or genetic vocabulary. These words occur in the file only in the founder ruling that forbids them.

---

## Founder items

All three items were ruled by the founder on 2026-12-19 (F1: no quotation marks; F2: "the Sun-god"; F3: "Enki" as written).
The text below is the pre-ruling escalation, kept for the record; "Revisions applied after review" at the end supersedes it.

### F1. Quotation marks for iii 22′–29′ (Q02)

**Entry:** `line-tense-and-aspect-rendering-song-of-emergence` (proposed extension)

**Issue:** Column III has one speech whose beginning and end both survive.
- It is introduced at iii 21′: '(he) spoke to [the bull] Sheri:'. A paragraph ruling follows.
- It runs from iii 22′ to the ruling after iii 29′. The next speaker begins § 21″, and B names him (B 6′).
- The two precedents point different ways:
  - Column I set quotation marks for complete speeches.
  - Column II has none, because the ends of its speeches are lost (founder F3).

**Provisional resolution (applied):** “ ” at the start of iii 22′ and the end of iii 29′. Every other speech in column III has a lost end, so it gets no marks and a colon follows each verb of speaking.

**Options considered:**
- **A:** no quotation marks in column III (the column II practice; the Translator's default).
- **B (applied, recommended):** quotation marks for iii 22′–29′ only. One rule then covers the whole book: marks where both ends of a speech survive, none otherwise.
- **C:** B, and also read *kuieš* (iii 28′) as a relative pronoun.

**Why escalating:**
- It changes the layout from column II to column III.
- No word of iii 22′–29′ carries the quotative -*wa* in TLHdig's analysis. Whether that matters for where the speech begins is a Hittitologist point (list item 4).

**Recommendation:** B. If the founder prefers A, remove two characters (iii 22′, 29′) and one sentence from each of the notes of iii 21′, 22′ and 29′.

### F2. {d}UTU rendered "the Sun-god" (Q05)

**Entry:** `sun-god-utu-logogram-song-of-emergence` (proposed new entry, `inferred`)

**Source:** {d}UTU-*uš-ša* (iii 25′). TLHdig glosses it 'Sonne(ngottheit)' and analyses it as DN.HITT.NOM.SG (or GEN.SG), with -*a* 'and'.

**Options considered:**
- **A (applied, recommended):** 'the Sun-god'. The logogram is rendered by its sense, as for the Storm-god (F2 2026-12-14, F1 2026-12-19).
- **B:** 'the Sun-deity'. This keeps TLHdig's open gender.
- **C:** 'Utu'. This is the central entry's form for Sumerian sources. It is rejected for the same reason the Storm-god entry rejects 'Adad'.
- **D:** 'Shamash', or the Hurrian name, in the English.

**Why escalating:**
- It names a god of the cycle, as F1 and F2 of column II did.
- 'God' and not 'goddess' rests on the Translator's and the Editor's knowledge that the sun deity of this Hurrian cycle is male. That knowledge is unchecked.

**Recommendation:** A, with the gender on the Hittitologist's list. If the Hittitologist cannot confirm a male deity, B is the fallback.

### F3. {d}EN.KI rendered "Enki" (Q07)

**Entry:** `hittite-and-hurrian-names-romanisation-song-of-emergence` (proposed extension)

**Source:** [{d}E]N.⸢KI⸣-*an-na!* (A iii 32′), {d}EN.⸢KI⸣-*an-na* (B 9′). TLHdig gives no analysis.

**Issue:** The same passage writes Ea in two other ways:
- {d}A.A on A (iii 24′, 39′);
- {d}É-A-*aš* on B 10′, which TLHdig lemmatises as 'Ea'.

Whether the scribe meant one god under three spellings is an identification that neither TLHdig nor the Editor can check.

**Options considered:**
- **A (applied):** 'Enki'. The names entry reads Sumerograms for gods as their names, as with Enlil and Ninlil. The note says the identity with Ea is open.
- **B:** 'Ea'. This gives one god for three spellings and would let the reader see one figure in iii 24′–39′ and B 9′–10′.
- **C:** 'EN.KI' kept as a logogram, as with A.GILIM and KA.ZAL.

**Why escalating:** It is an identification, not a reading, and it concerns a god who matters across the cycle and the site, as F2 (Ea for {d}A.A) did.

**Recommendation:** A for now, so that the English claims no more than the edition. Move to B if the Hittitologist confirms that {d}EN.KI writes Ea here (list item 1).

---

## Decisions recorded (not escalated; for confirmation at sign-off)

- **Q18, the A–B pairing.** The rebuilt source answers it.
  - Lines that share words are paired by shared words, as before.
  - B 1′, 2′, 5′, 6′ and 16′ are placed by TLHdig clause id (approximate) beside A iii 26′, 27′, 28′–29′, 30′ and 38′.
  - The notes now state each basis. Where the two kinds of evidence disagree (B 13′, ids 229–230, beside A iii 35′–36′), the note says so.
- **Fills from B (A iii 28′, 31′–35′).** The English keeps the brackets, and the note names the B line on which the signs are legible.
  - This is now recorded as a founder ruling of 2026-12-19 in `translation.founderRulings`. It is no longer listed only as a brief instruction.
  - `briefRulings` is rewritten: one item for the brief and one for the rebuilt source.
- **TLHdig analyses the draft had missed, now applied:**
  - **iii 10′.** TLHdig itself analyses *kuiš=wa=nnaš=(a)šta*. The draft called this the Translator's analysis.
    - 'us' rests on the preserved -*na-aš*. The restored *an(?)* is half of a double consonant.
    - So the (?) is removed: 'who — us —'.
  - **iii 33′, B 10′.** TLHdig's selected analysis is *ištamašket=a*, with -*a* 'and', as with -*ya* at ii 85.
    - English: iii 33′ 'and [he kept listening]'. Under the written-group ruling only the verb is bracketed, because -*a* stands in the preserved -*ta*.
    - English: B 10′ 'and he kept listening'.
  - **iii 35′.** TLHdig analyses *malantakkan* as a neuter plural with -*kkan* only. The draft's -*ta* 'you' is removed from the note and the `textual_note`.
  - **iii 38′.** TLHdig analyses IGI.GÁL-*an*=*z*=*aš* (reflexive and 'he'/'them'). The enclitics are recorded but not rendered, because their verb is lost.
  - **iii 67″.** TLHdig's own analysis *n=an=šši=kan* goes with the sign as written. The English follows the corrected text, -*aš* 'it' (TLHdig readings entry; source flag).
  - **iii 30′.** TLHdig's 'warum?' analysis is *kuwat=a=aš*, with -*aš* 'he' or 'them'. Only 'them' fits B's 2nd singular verb, so 'them(?)' is kept.
  - **iii 2′.** TLHdig's only analysis of {d}*a-nu-uš* is the plant name with -*uš* 'them'.
    - It does not fit a name written with the divine determinative, so the reading stays Anu.
    - The note no longer claims a parallel at ii 85 (only ii 23 has one).
- **Literal phrases kept:**
  - 'in the insides, within, it became evil' (iii 20′, 67″–68″). The anger idiom is named in the note only (Q09).
  - 'on the sole(?)' (iii 18′; TLHdig's gloss, not the Translator's remembered 'fetter').
  - 'the shoulder' (B 13′; TLHdig, not 'neck').
  - 'boils' (iii 72″).
  - 'let him make (it) into gold' (iii 66″).
- **Kept untranslated:** *naiannit* (iii 34′, B 11′) and *malantakkan* (iii 35′).
- **Kept as logograms:** NAM.HÉ (iii 5′) and KAL(?).LÍL-RI (iii 68″). The Translator's {d}LAMMA LÍL is in the note, marked unchecked.
- **Names:**
  - Zababa, TLHdig's lemma (iii 27′, B 3′).
  - Sheri for *še-e-ri-iš* (B 6′).
  - Ea for {d}A.A at iii 24′, 39′, 62″, 67″, 68″, and for {d}É-A on B 10′.
  - the Storm-god for {d}IŠKUR at iii 11′, 19′ and B 6′.
- **GU.ZA 'throne' (iii 9′).** The kingship entry is extended. That GU.ZA means 'chair, seat' is the Editor's knowledge.
- **tarḫ-.**
  - Without an object: 'prevails' (iii 23′).
  - With an infinitive: 'be able' (B 14′).
  - Both are in the new inferred entry, so the battle entry's claim type does not change.
- **B 6′.** No verb is supplied: 'The bull Sheri to the Storm-god [back]' (Q32).
- **Italics (Q29).** There is no markup in `i18n.en`, as in chapters 1–2.
- **iii 37′.** TLHdig's '(Rasur)' gap stands at the end of the line, after *memiškezzi*, not after the line as a line gap. The note says so.
- **Translator defaults confirmed:** Q01, Q03, Q04, Q06, Q08–Q17, Q19–Q26, Q28, Q29, Q30–Q32, each with its note. Q27's default was kept except for the (?) on 'us' (see iii 10′ above). Q02, Q05 and Q07 are applied provisionally and escalated (F1–F3).

## English changes

| Line | Before | After | Entry |
|---|---|---|---|
| iii 10′ | […] … Kumarbi, who — us(?) — | […] … Kumarbi, who — us — | restoration-notation (half a double consonant); destroy-leave-and-make-king |
| iii 22′ | [Against] (me) they come to battle; | “[Against] (me) they come to battle; | line-tense (F1, provisional) |
| iii 29′ | fight [against] (me)? | fight [against] (me)?” | line-tense (F1, provisional) |
| iii 33′ | […] [he kept listening] | […] and [he kept listening] | battle-boast-curse-and-reply (TLHdig -*a*); restoration-notation (written group) |
| B 10′ | he kept listening. Ea […] | and he kept listening. Ea […] | battle-boast-curse-and-reply (TLHdig -*a*) |

All other English is the Translator's.

## Segment labels (chapter-3.json only)

| Segment | § | Lines | Label |
|---|---|---|---|
| iii-p18 | § 18″ | iii 1′ | … or … (column III begins in a break) |
| iii-p19 | § 19″ | iii 2′–21′ | We destroy; NAM.HÉ; you destroy Kumarbi; on my throne; who — us —; when he grows(?); they make some other one; leave him alone; lord of wisdom (and) of the headwaters(?); make … king; when the Storm-god …, it became evil in the insides; (he) spoke to the bull Sheri |
| iii-p20 | § 20″ | iii 22′–29′ | Against (me) they come to battle; Kumarbi rises up(?), and Ea, … the child, and the Sun-god; I chased, I defeated, and Zababa I carried off; and who fight against (me)? |
| iii-p21 | § 21″ | iii 30′–39′ | My lord, why — them(?) —; the gods, my lord; Enki too — why; and he kept listening; naiannit not likewise; something great, a mind, as much as the land; you will come to lift; he keeps speaking; of the wise(?); Ea |
| iii-B | — | B 1′–16′ | Tablet B: and Zababa; and when(?) I carried him off to the city; now, further, me; the bull Sheri to the Storm-god back; my lord, why do you keep cursing them(?); the gods, my lord; Enki too — why do you keep cursing (him)?; and he kept listening; Ea; naiannit not likewise; something great, a mind, as much as the land; he comes; the shoulder; you are not able to lift; he keeps speaking (the right column breaks off) |
| iii-p22 | § 22″ | iii 40′ | … (about 20 lines are lost after it) |
| iii-p23 | § 23‴ | iii 62″–63″ | The combat, Ea; … in … |
| iii-p24 | § 24‴ | iii 64″–66″ | The … bird, of pure(?) …, let him release (it) inside; and the eyebrow(?); let him make (it) into gold |
| iii-p25 | § 25‴ | iii 67″–72″ | When Ea heard the words, it became evil (for him) in the insides; Ea began to speak back to KAL(?).LÍL-RI: do not keep speaking curses to me; and you keep cursing me; a pot (of) beer; and that pot boils (column III ends) |

Each label uses only words the English has, without its brackets. The parentheses at the end of a label describe the tablet, as in column II.

## Citations

- Every scholarly work named in the notes and in the proposals is cited from a TLHdig footnote in the copy-text files:
  - n. 21 (Trabazo 2002; Haas, Fs Košak 2007; it names iii 15′ as the parallel for ii 5);
  - n. 37 (Hoffner, Myths² 1998, 45: Banapi, at B 4′);
  - n. 38 (collation on a photo, at B 8′).
- TLHdig's gap notes are quoted from the files:
  - 'Lücke von ca. 20 Zeilen' after iii 40′;
  - '(Rasur)' at the end of iii 37′;
  - 'Ende Rs. III' after iii 72″;
  - after B 16′: 'Die re. Kol. bricht ab' and 'Es folgt die linke Kolumne von Exemplar B, die sich nicht in den restlichen Text einordnen lässt.'
- Every meaning in the notes is a TLHdig mrp gloss from KBo 52.10+.xml or KUB 36.1.xml (read with `python3 -I`), or it is marked as the Translator's or the Editor's knowledge.
- Marked "unchecked" (from memory):
  - Sheri as a bull of the Storm-god (iii 21′);
  - the anger idiom behind ŠÀ-*ni anda* ḪUL-*ešš-* (iii 20′);
  - 'fetter' for *patalḫa-* (iii 18′);
  - GU.ZA 'chair, seat' (iii 9′);
  - *ḫattant-* behind IGI.GÁL (iii 38′);
  - {d}LAMMA LÍL for KAL.LÍL (iii 68″);
  - GÚ 'neck' (B 13′);
  - a male sun deity in this cycle (iii 25′);
  - 'leave … alone' for *arḫa dala-* (iii 14′);
  - the intransitive 'rises' for TLHdig's 'erheben' (iii 24′);
  - the Translator's analysis of x-*ma-wa-ra-an* (iii 3′).

---

## Unresolved editorial questions

None are left open in the chapter. The lexical basis (no Hittite dictionary consulted) is carried, as in columns I–II, by `lexical-basis-pending-hittitologist-review-song-of-emergence`, and is the reason for the list below.

### Lines that most need the Hittitologist

In order of weight:

1. **iii 32′, B 9′, B 10′, iii 24′, 39′:**
   - Is {d}EN.KI Ea here (F3)?
   - How was {d}A.A read, and does it match {d}É-A?
   - The corrections in -*an-na!* and *ku-wa-ta!*.
2. **iii 25′:**
   - {d}UTU: reading, and male or female deity (F2);
   - DUMU-*aš*, nominative or genitive.
3. **iii 67″ (photo check):**
   - *na-aš!* against TLHdig's own analysis *n=an=šši=kan*;
   - the construction *n=aš=ši=kan* ŠÀ-*ni anda* ḪUL-*ešta*;
   - with iii 20′: the reading of ŠÀ-*ni* and the anger idiom.
4. **iii 21′–29′:**
   - where the speech to Sheri begins and ends (F1);
   - the absence of -*wa*;
   - the supplied '(me)';
   - *uwanzi* 'they come';
   - *kuieš*, interrogative or relative.
5. **iii 23′, B 14′, iii 27′:** *tarḫ-* without an object ('prevails' / 'is mighty') and with an infinitive ('be able').
6. **iii 30′–32′, B 7′–9′:**
   - *kuwattaš* / *kuwadaš* / *kuwata!* (TLHdig *kuwat=a=aš*, *kuwatta* 'where', *kuwa-* 'cost(?)');
   - [BE-L]Í(?), EN-*mi* and *išḫa-mi* as one title.
7. **iii 34′–35′, B 11′–12′:**
   - *naiannit*;
   - *malantakkan*;
   - *kuitki* 'something' or 'somehow';
   - the clause without a verb.
8. **iii 33′, B 10′:** the enclitic -*a* on *ištamašketta* (TLHdig's analysis, now in the English).
9. **iii 38′:**
   - IGI.GÁL-*anzaš* and its enclitics -*z=aš*;
   - *ḫattant-*.
10. **iii 68″:** {d}KAL(?).LÍL-RI.
11. **iii 2′–8′, 11′:**
    - *ḫarnink-*: present, future or hortative;
    - x-*ma-wa-ra-an*;
    - NAM.HÉ;
    - -*nik*-x;
    - *miyari=ma* 'grows(?)'.
12. **iii 9′, 16′:** GU.ZA 'throne' or 'seat'; LUGAL-*un iya*.
13. **iii 13′–14′:** *dālāi*, imperative or 3rd singular; *arḫa dala-* 'leave alone' or 'abandon'.
14. **iii 24′:** *šarā arāi*, 'rises up' or 'raises up'; the restoration [*ša(?)-r*]*a-a*.
15. **iii 64″–66″:**
    - the bird determinative rendered 'bird';
    - ŠA K[Ù …] (KÙ 'pure', or KÙ.BABBAR / KÙ.SI₂₂);
    - *anda lā-*;
    - *inira-* 'eyebrow(?)' with the (!?) correction;
    - ANA KÙ.SI₂₂ *iya-*.
16. **iii 18′:** *patalḫa-* 'sole(?)' against 'fetter'.
17. **B 13′:** *uezzi* 'comes' or 'cries out'; {UZU}GÚ 'shoulder' or 'neck'.
18. **B 4′:** *kuwapi* 'when(?)' against Hoffner's Banapi (TLHdig n. 37).
19. **B 6′:** the verb lost after E[GIR-*pa*].
20. **iii 69″–72″:**
    - *ḫurzaket=mu kuiš* (relative after its verb, or a question);
    - *nu=mu zik kuiš* EGIR-*pa*;
    - {DUG}ÚTUL KAŠ GAM-*an*;
    - *marriya-* 'boils' / 'cooks'.
21. **iii 15′:** *ḫaršummar* 'headwaters(?)', as at ii 5.
22. **Pairing:**
    - B 1′, 2′, 5′, 6′ and 16′, placed by clause id only;
    - B 13′–14′, where the clause ids and the shared words disagree.

---

## Orchestrator items (source side; not changed by the Editor)

1. **`source-hit-3.json` mixes ids and edition line numbers in three places.**
   - `source.witnesses.B` says "edition ll. 216–234, parallel to A iii 24′–38′".
   - The iii-B segment label says "the duplicate of A iii 24′–38′".
   - The problem:
     - 216–234 are TLHdig clause ids (clb id), not edition line numbers;
     - A iii 24′ is where A's edition line number (clb nr) 216 falls;
     - by clause id, and by the source's own pairing, B 1′–16′ runs beside A iii 26′–38′.
   - The chapter's `sourceText` and `bracketConvention` now say A iii 26′–38′.
   - Suggested: "clause ids 216–234, beside A iii 26′–38′".
2. **iii 37′ flag.** It reads "gap note after this line: '(Rasur)'". In the XML the `<gap c="(Rasur)"/>` is inside the line, after *memiškezzi*, and has no `t="line"`. Suggested: "at the end of the line".
3. **Segment labels.** In column II the sense labels were copied into `source-hit-2.json`. The source file says that sense labels are written by the Editor. They are in `chapter-3.json` only, ready to copy if wanted.

---

## Resolution map (Q → entry)

| Questions | Entry |
|---|---|
| Q01, Q12, Q21, Q22, Q23, Q27, Q30, Q31 | `destroy-leave-and-make-king-vocabulary-song-of-emergence` (new, `inferred`) |
| Q01, Q02 | `line-tense-and-aspect-rendering-song-of-emergence` (extended; Q02 escalated as F1) |
| Q03, Q04, Q08, Q09, Q17, Q19, Q20, Q24, Q32 | `battle-boast-curse-and-reply-vocabulary-song-of-emergence` (new, `inferred`) |
| Q04 | `battle-flight-and-dark-earth-vocabulary-song-of-emergence` (appliesTo and a pointer; claim type unchanged) |
| Q05 | `sun-god-utu-logogram-song-of-emergence` (new, `inferred`; escalated as F2) |
| Q06, Q07, Q14 | `hittite-and-hurrian-names-romanisation-song-of-emergence` (extended; Q07 escalated as F3) |
| Q09 | `bite-insides-and-burdens-vocabulary-song-of-emergence` (ŠÀ 'insides'; appliesTo) |
| Q10, Q11, Q14 | `cruxes-kept-visible-song-of-emergence` (extended) |
| Q13 | `kingship-in-heaven-and-court-vocabulary-song-of-emergence` (GU.ZA) |
| Q15, Q16, Q25, Q28 | `bird-gold-and-pot-vocabulary-song-of-emergence` (new, `inferred`) |
| Q18 | answered by the rebuilt source; `restoration-notation-single-witness-song-of-emergence` (fills, B's own brackets) |
| Q26 | `tlhdig-readings-against-older-editions-song-of-emergence` (extended; also iii 67″) |
| Q29 | chapters 1–2 practice (no markup in the English); no entry |
| (all lines) | `lexical-basis-pending-hittitologist-review-song-of-emergence` (67) |

---

## Glossary changes for review

### Central glossary

- No change. Version 6.5.0 is pinned and was read only, by grep.
- `utu-shamash-sun-god-justice-divinity-cross-corpus` and the Enki and Ea entries were read and are not applied. Their forms belong to Sumerian and Akkadian sources.

### Per-translation overlay: proposals only (`work/overlay-proposals-ch3.json`)

These are not merged. The base is 1.2.0, the chapter-4 Editor's version (22 entries), and they are to be merged when that Editor releases the file. A minor bump to 1.3.0 is suggested.
- Each proposal carries a `reason`. Modifications carry the full `entry` on the 1.2.0 base and a `delta` (`wohChoiceAppend`, `rationaleAppend`, `appliesToAdd`) to apply instead if the entry changes again before the merge.
- Every change is additive. No claim type changes and no column I, II or IV decision changes. The chapter-4 Editor's column IV rendering of {d}É-A as 'Ea' (with (?) only where the signs are marked) agrees with B 10′.

New entries:
- Added: `destroy-leave-and-make-king-vocabulary-song-of-emergence` (claim_type: `inferred`; 15 lines)
- Added: `battle-boast-curse-and-reply-vocabulary-song-of-emergence` (claim_type: `inferred`; 33 lines)
- Added: `bird-gold-and-pot-vocabulary-song-of-emergence` (claim_type: `inferred`; 5 lines)
- Added: `sun-god-utu-logogram-song-of-emergence` (claim_type: `inferred`; 1 line; F2)

Extended to column III (wording plus appliesTo):
- `restoration-notation-single-witness-song-of-emergence`: the fills ruling, B's own brackets, '…(?)', -*a* in written groups, the iii 10′ case.
- `line-tense-and-aspect-rendering-song-of-emergence`: the present in iii 2′–8′; *uwaši*, the prohibitive, *memiškewan dāiš*; provisional quotation marks (F1).
- `hittite-and-hurrian-names-romanisation-song-of-emergence`: Zababa; Enki (F3); KAL(?).LÍL-RI; NAM.HÉ; *še-e-ri-iš*.
- `ea-a-a-logogram-song-of-emergence`: iii 24′, 39′, 62″, 67″, 68″; É-A on B 10′.
- `storm-god-im-logogram-song-of-emergence`: iii 11′, 19′, B 6′.
- `kingship-in-heaven-and-court-vocabulary-song-of-emergence`: GU.ZA 'throne' (iii 9′, 16′).
- `bite-insides-and-burdens-vocabulary-song-of-emergence`: ŠÀ-*ni* (iii 20′, 67″).
- `battle-flight-and-dark-earth-vocabulary-song-of-emergence`: iii 22′, 27′, with a pointer to the new entry for intransitive and modal *tarḫ-*.
- `cruxes-kept-visible-song-of-emergence`: the column III lists.
- `tlhdig-readings-against-older-editions-song-of-emergence`: nn. 37, 38; the corrections; iii 67″.

appliesTo only:
- `lexical-basis-pending-hittitologist-review-song-of-emergence` (67)
- `lacuna-bracket-convention-sumerian-mesopotamian-project-standard` (67)
- `dingir-prefix-prose-drop-convention` (19)
- `digir-sumerian-divine-lexeme-cross-corpus` (2)
- `gifts-and-greeting-vocabulary-song-of-emergence` (iii 15′)
- `eating-stone-and-offering-vocabulary-song-of-emergence` (iii 25′)
- `prophecy-spitting-kanzura-and-nippur-vocabulary-song-of-emergence` (iii 36′, 38′)

Totals after the merge, on 1.2.0's 22 entries (15 `direct`, 7 `inferred`): 26 entries (15 `direct`, 11 `inferred`, 0 `speculative`).
Every `glossaryRef` in `chapter-3.json` resolves to a 1.2.0 entry or to a proposal. Every line that cites an entry is in that proposal's `appliesTo`.

---

## Revisions applied after review

Editor, 2026-12-19. This applies `translation.reviewerReport` (Reviewer, 2026-12-19: 57 approve, 2 revise, 8 flag-for-human on lines) and the founder's rulings of 2026-12-19.
Status stays `awaiting-human`, the version stays `1.0.0-rc1`, and `translation.reviewerReport` is untouched.
The same changes are recorded in `translation.revisionsAfterReview`.
Where the sections above give older wording (provisional quotation marks, founder items, "proposals only", the overlay at 1.2.0, "placed by clause id (approximate)", '[I defeated]'), this section supersedes them.

Reviewer count: the reviewerReport summary gives the glossary verdicts as 14 approve / 2 revise / 5 flag. The coordinator counts 15 / 2 / 4. The summary is left as written, and the verdict array should be recounted from the array itself.

### Founder rulings (2026-12-19), recorded in `translation.founderRulings`

1. **F1: no quotation marks for iii 22′–29′**, as in column II. A colon follows the verb of speaking at iii 21′.
   - The supplied '(me)' at iii 22′ and 29′ is **kept**, and the iii 22′ note says why.
   - English 'against' needs an object that the Hittite adverb *menaḫḫanda* does not write.
   - The only person this paragraph gives is the 1st singular of iii 26′–28′ ('I chased', '[I prevailed]', '[I carried off]'). Those endings are on the tablet whether or not the lines are read as a speech.
   - The supplied '(me)' stays on the Hittitologist list.
2. **Bracket rule, restated and extended** in `translation.bracketConvention` and in the overlay entry `restoration-notation-single-witness-song-of-emergence`. The restatement replaces the column II wording in place:
   - Within one word, the whole English word is bracketed when any of its signs is restored (partial last-sign restorations and English-neutral endings excepted).
   - Where one written group carries several elements translated as separate English words (the connective nu, enclitic pronouns and particles, the enclitic -a), only the English of the restored element is bracketed (founder rulings 2026-12-19).
   - The lines iii 14′ 'leave him [alone]', iii 32′ '[Enki] too', iii 33′ 'and [he kept listening]' and iii 68″ '[And] Ea' keep their bracketing, and their notes now cite the extended ruling.
3. **F2: {d}UTU = "the Sun-god"** (iii 25′). The deity's gender stays on the Hittitologist list.
4. **F3: {d}EN.KI = "Enki" as written** (iii 32′, B 9′). The notes say Enki is Ea's Sumerian name. Whether the scribe means Ea here stays on the Hittitologist list.
5. **Chapter 4 (overlay colophon entry):**
   - The colophon prints "The first tablet of the song GÁxÈ.A; not finished": 1.KAM is an ordinal and the name is given as written.
   - The note says "Song of Emergence" is the modern scholarly name; the Hittitologist is to confirm this.
   - The scribal names stay as written: 10-tashu and KAL-SUM.
   - `chapter-4.json` already carries these rulings in its notes on iv 28′–30′.

### English lines changed

| Line | Before | After | Basis |
|---|---|---|---|
| iii 22′ | “[Against] (me) they come to battle; | [Against] (me) they come to battle; | F1 |
| iii 27′ | [I defeated], and Zababa | [I prevailed], and Zababa | Reviewer revise: *tarḫ-* without a written object |
| iii 29′ | fight [against] (me)?” | fight [against] (me)? | F1 |

No other English changed. The segment label of iii-p20 now reads "I chased, I prevailed, and Zababa I carried off".

### Notes changed

- **iii 21′, 22′, 29′.** The quotation-mark wording is replaced by F1, and the reason for '(me)' is stated.
- **iii 23′, 27′, B 2′, B 3′.** These notes apply one *tarḫ-* rule:
  - with a written object, 'defeat' (i 13);
  - without one, 'prevail' (iii 23′ '[he prevails]', iii 27′ '[I prevailed]');
  - with an infinitive, 'be able' (B 14′).
  - No implied object is supplied.
  - iii 27′ no longer cites the battle-flight entry. Its textual_note now reads 'I prevailed'.
- **iii 21′, 30′, B 6′, B 7′.** None of these notes says any more that B 6′ "shows" Sheri answering. B 6′ has no verb, and the reply is inferred from EGIR-*pa* and the 2nd singular verb of B 7′ ("presumably").
- **B 10′, B 11′.** "A has no Ea after the verb" and "A has no word before *naiannit*" are now qualified "as TLHdig restores A iii 34′" (A iii 34′ begins in a break filled only by [*na-ia*]).
- **iii 25′ (F2), iii 32′ and B 9′ (F3).** These notes replace "founder item / provisionally" with the ruling.
- **iii 14′, 32′, 33′, 68″.** These notes cite the extended bracket ruling.
- **iii 2′.** "only in a threat" is now "only in threats and predictions (i 34, ii 43–45, iii 36′)", the Reviewer's wording point on the line-tense entry.
- **Source sync.** `source-hit-3.json` was rebuilt again:
  - `duplicates[].pairing` is now "TLHdig clause id" on A iii 26′–30′ and 38′, without "(approximate)".
  - `alignment` on B 1′, 2′, 5′, 6′, 16′ is synced.
  - The notes and textual_notes of A iii 26′, 27′, 29′, 30′, 38′ and B 1′, 2′, 5′, 6′, 16′ now say the same thing: TLHdig's ids agree at clause level wherever the tablets share words, with one exception (uezzi B 229 / uwaši A 230). A line pairing is approximate only because the two tablets break their lines at different places.
  - iii 36′ and B 13′ now name that exception instead of "the ids agree only roughly".
  - `translation.sourceText` and `briefRulings` are updated to match.
  - The transliteration, the cuneiform and the fills are unchanged.

### Overlay merged: `_translation-glossary.json` 1.2.0 → 1.3.0

The 1.2.0 version was never released. The changelog in `description` says so, and 1.3.0 carries both the column IV and the column III changes.

How the merge was done:
- Each modification was merged by its `delta` (appended wohChoice and rationale, added appliesTo), not by the proposal's full `entry`. The chapter-4 Editor's post-review wording (the `<space/>` sentence in the notation entry) therefore stands.
- appliesTo was recomputed from the chapter-3 `glossaryRefs` after the revisions.

Before the merge, the deltas were revised for the rulings and the review:
- **notation:** the -a sentence is replaced by the founder's restated rule and its applications. The rationale records that the Reviewer flagged the extension and that the founder ruled on it.
- **line-tense:** the provisional quotation marks are replaced by F1. "threats and predictions" is added.
- **names:** "Enki" as written (F3). The column IV "(founder item)" for 10-tashu and KAL-SUM is replaced by the ruling.
- **Ea:** "(names entry; 'Enki' as written, founder ruling)".
- **battle-flight (Reviewer revise):** the append now covers only *zaḫḫai-* 'battle' (iii 22′) and states the *tarḫ-* rule. EMRG-WOH-III:27p is not in its appliesTo.

New entries, with fixes made before insertion:
- `battle-boast-curse-and-reply-vocabulary-song-of-emergence` (inferred; Reviewer revise): one *tarḫ-* rule with iii 27′ '[I prevailed]'. "and [he kept listening]" (iii 33′) and "and he kept listening" (B 10′) now match the English. '(me)' is justified without quotation marks.
- `destroy-leave-and-make-king-vocabulary-song-of-emergence` (inferred): "But … (he) grows(?)" is now "But … he grows(?)", which matches the English "But when he grows(?)" (this was the '(he)'/'he' mismatch). "threats and predictions" is added.
- `sun-god-utu-logogram-song-of-emergence` (inferred): F2 is recorded.
- `bird-gold-and-pot-vocabulary-song-of-emergence` (inferred): unchanged.

Founder rulings recorded in existing entries: notation (bracket rule), line-tense (F1), names (F3; the scribal names), Ea (F3), and `colophon-formula-and-scribal-names-song-of-emergence`. The colophon entry now records the title line as written with the ordinal, the modern scholarly name in the note (Hittitologist to confirm), and 10-tashu and KAL-SUM as written. Its appliesTo is unchanged.

Modified by appliesTo plus column III wording: storm-god, kingship, bite, cruxes, TLHdig readings.
Modified by appliesTo only: lexical basis, lacuna convention, DINGIR determinative, DIĜIR, gifts, eating-stone, prophecy.

**Final counts: 26 entries, 15 direct, 11 inferred, 0 speculative.** 4 entries were added and 18 modified (17 proposals and the colophon entry). No claim type changed, and no entry carries the Wheel of Heaven lens.

Version note: the coordinator set the number at 1.3.0. One existing wording (the column II statement of the bracket rule) was replaced, not appended, by the founder's restatement; no decision was reversed.

### Reference check

Every `glossaryRef` in chapters 1–4 resolves to an overlay 1.3.0 entry: 301, 504, 306 and 203 refs. Every citing line is in the entry's `appliesTo`, and every `appliesTo` refId cites the entry.
`chapter-3.json` `overlayGlossaryVersion` is now `1.3.0`. `chapter-4.json` still says `1.2.0`. That is for the orchestrator or the chapter-4 Editor to bump; I did not edit it.

Speculative entries: none. Nothing here needs speculative sign-off.


## Reviewer report (summary)

Independent re-parse of all 67 lines (A iii 1′–40′, 62″–72″; B r. 1′–16′). The Reviewer rendered both XML files himself (del → [ ], laes → ⸢ ⸣, <d> → {}, corr c → !/?/!?) and checked every TLHdig mrp field before reading the editor report. Transliterations: 67/67 identical to the XML (TLHdig '?' printed '(?)', '!?' printed '(!?)', '…?' printed '…(?)', by notation); 'text' = 'translit'; cuneiform = the XML cu attribute; all source-carried fields identical to source-hit-3.json. The six fills (iii 28′, 31′–35′) were verified sign by sign against KUB 36.1: in each, B preserves exactly signs TLHdig restores on A. Every B pairing note states its basis correctly; the clause-id placements (B 1′, 2′, 5′, 6′, 16′) are better supported than 'approximate' suggests (factChecks). VERDICTS: 57 approve, 2 revise (iii 23′, 27′: tarḫ- rule incoherence), 8 flag-for-human (iii 22′, 29′ = F1 quotation marks; iii 25′ = F2 Sun-god; iii 32′, B 9′ = F3 Enki; iii 14′, 32′, 33′, 68″ = written-group ruling extended beyond its founder-stated na-aš scope). GLOSSARY (21 proposals): 14 approve, 2 revise (battle-boast, battle-flight: tarḫ-), 5 flag-for-human (sun-god F2, line-tense F1, names F3, restoration-notation scope + stale merge `entry`). No claim type needs downgrading; no speculative entry. Curses and boasts: nothing added (ḫurdai-, ḫurzak-, tarḫ-, parḫ-, arnu- rendered as glossed). Untranslated words (naiannit, malantakkan) and logograms (NAM.HÉ, KAL(?).LÍL-RI) are kept. LENS LEAKAGE: none in English, notes, labels or proposals.

## Sign-off

Signed off by zarazinsfuss on 2026-12-19 ("sign off ok"), Provisional tier. Chapter set to stable 1.0.0.
