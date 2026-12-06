# Book of the Heavenly Cow, chapters 1–4: Editor report

Editor: claude-opus-5-5 (woh-editor), 2026-12-05. Working tree: data-library worktree, folder `book-of-the-heavenly-cow-woh/` only; nothing committed.

**Outcome.** 106/106 editorial questions resolved (log below). All four chapters at `translation.status` "editor-review", `version` "1.0.0-rc1", `verificationTier` "provisional" (founder ruling 2026-12-05: all four chapters ship as Provisional). They cannot pass editor-review until the one speculative entry below is signed off by name.

## Speculative entries requiring sign-off

### `comparative-destruction-and-withdrawal-heavenly-cow`

**Source:** apparatus only; comparative notes at BHC-WOH-1:23 and BHC-WOH-2:7.
**WoH choice:** one labelled comparative note in chapter 1 (destruction halted, humanity spared) and one in chapter 2 (Ra's withdrawal to the sky), each set against the Raëlian reports of a destruction of humanity and of the creators' departure, under core ADR 0021 (the reports as a source for the parent-civilization hypothesis, not its authority). No comparative note in chapters 3–4. Governs no English.
**Why speculative:** no source states the connection; it is a cross-tradition synthesis. Each note states the irreducible differences: Ra is the sun god, the destroyer is his Eye and not a flood, the reprieve is Ra's own ruse with beer, and Egyptology reads the book as a myth of the solar cycle and of kingship (Hornung 1982; Guilhou 2010).
**Recommendation:** ship as apparatus-only (the enuma-elish-woh precedent), or drop the notes if the founder prefers no lens in a Provisional book.

---

## Unresolved editorial questions (escalated)

### `BHC-WOH-1:20`

**Issue:** Lefébure 1886, the copy text, draws a face (ḥr); Naville 1876 draws a heart (ꞽb). The referee settled ꞽb?, and the English follows the settled egy ('heart (?)').
**Options considered:** A keep ꞽb? (Naville); B ḥr per the copy text; C leave as ….
**Why escalating:** under the oldest-witness rule the copy text should normally win; only a fresh look at both plates can settle it, and the Editor may not change the reading.

### `BHC-WOH-2:10`

**Issue:** the head of the Naville fill for col. 35 is transliterated '[rmṯ]‹w›' (the referee's bracket). The Editor reads it as plural strokes completing rmṯ at the foot of col. 34 and does not carry it into the English (the draft had a nested '[men and women]').
**Options considered:** A as now (dropped); B restore the nested bracket; C re-transliterate.
**Why escalating:** the build note flags this; a check on Naville pl. B should confirm before sign-off.

### `BHC-WOH-2:24` (source)

**Issue:** 'ḫr m rd‹wy›=f' in col. 46 is written T28 G17, i.e. T28 *without* D21. T28 alone is still ẖr, so the reading is probably ẖr, but the orchestrator's authorization covers only T28+D21.
**Options considered:** A extend the authorization and change it; B leave it.
**Why escalating:** outside the authorized correction.

### Validation after the correction

`work/scripts/validate.py` compares against the referee files, which keep ḫr. It will now report Seti cols 4, 18, 35, 38, 40, 42, 45, 46, 47 and 49. Apply `work/source-corrections.md` as a correction map, or carry the correction into the referee record.

## Decisions flagged for the founder (made, not blocking)

- **Retitles** (`_meta.json` and chapter titles):
  - ch. 1 'the red beer' → 'the ochre beer' (follows ddꞽt);
  - ch. 2 drops 'Nut becomes the cow', because Nut's transformation is in a Seti I lacuna (2:7);
  - ch. 3 drops 'Thoth as Ra's deputy': no ꞽsṯn is legible on the shrine or in the project's Seti 65–66 reading. New title: 'The new order: Geb and the serpents, Thoth summoned';
  - ch. 4 drops 'the ba litany, Heka': neither is read on the shrine, and they appear only in the Seti comparison. New title: 'Invocation and closing: the shrine's last columns, Thoth's praise, and Seti I's final rubric'.
- **ddꞽt = red ochre** (inferred), replacing Budge's 'mandrakes' (modern consensus).
- **rmṯ = 'men and women'** is kept from the draft (literal for the man and woman determinatives). 'Humankind'/'people' would be equally accurate; this is a style preference the founder may want to set.
- **Ra, not Re.**
- **The bracket convention** is stated once in the chapter-1 intro note (1:1) and in `_meta.json` `englishNote`. It is: […] gaps; [word] labelled Naville fills; … visible-unread; (?) doubt; ( ) supplied English. The Translator's ‹…› in chapters 1–2 is unified on ….
- **Seti I parallels for chapters 3–4** are in each shrine unit's note, labelled 'Seti I, col. N, for comparison'. The project transliteration is given, and a rough sense is added only for the secure columns (56–62, 91). None of it is in the English.
- **Royal framing:** the west end W-01–W-08 is in the note to 2:34. The S-37 foot is in the note to 4:2, and the note to 3:1 points to both. The prenomen inside the text at 3:11 stays as text and is identified as Tutankhamun's.

## English changed (55 units)

Lexical changes, each governed by an overlay entry:
- 1:1 m ḫt wꜥt 'together';
- 1:7 rḫyt;
- 1:17–18 red ochre;
- 1:22 bꜣw 'might';
- 2:10 the fill head;
- 2:18, 2:19, 2:22 'Heh gods';
- 2:25 'disk';
- 2:34 'everlastingness';
- 3:2 'Nun';
- ꜥnḫ wḏꜣ snb 'prosperity' at 1:2, 1:4, 2:15, 2:27, V12.

The other changed units differ only by the mark change ‹…› → ….

## Glossary changes for review

### Central glossary

None edited. Proposals for cross-corpus Egyptian entries are in `work/central-glossary-proposals.json`. The central file has no Egyptian entries yet, and memphite-theology-woh and pyramid-texts-woh are planned.

### Per-translation overlay (`_translation-glossary.json` 1.0.0, created)

29 entries: 26 direct, 2 inferred, 1 speculative.

- Added: `bracket-convention-heavenly-cow` (claim_type: `direct`; 94 units)
- Added: `ra-heavenly-cow` (claim_type: `direct`; 22 units)
- Added: `nut-heavenly-cow` (claim_type: `direct`; 8 units)
- Added: `shu-heavenly-cow` (claim_type: `direct`; 7 units)
- Added: `tefnut-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `geb-heavenly-cow` (claim_type: `direct`; 3 units)
- Added: `nun-heavenly-cow` (claim_type: `direct`; 8 units)
- Added: `thoth-heavenly-cow` (claim_type: `direct`; 5 units)
- Added: `eye-of-ra-hathor-sakhmet-heavenly-cow` (claim_type: `direct`; 13 units)
- Added: `rmt-men-and-women-heavenly-cow` (claim_type: `direct`; 18 units)
- Added: `ddit-red-ochre-heavenly-cow` (claim_type: `inferred`; 2 units)
- Added: `iunu-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `abu-elephantine-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `egyptian-place-names-heavenly-cow` (claim_type: `direct`; 4 units)
- Added: `hehu-heh-gods-heavenly-cow` (claim_type: `direct`; 6 units)
- Added: `ba-and-baw-heavenly-cow` (claim_type: `direct`; 3 units)
- Added: `heka-magic-heavenly-cow` (claim_type: `direct`; 4 units)
- Added: `ankh-wedja-seneb-heavenly-cow` (claim_type: `direct`; 5 units)
- Added: `nswt-bity-heavenly-cow` (claim_type: `direct`; 2 units)
- Added: `m-ht-wat-together-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `rekhyt-common-folk-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `sdrt-hqt-sleeping-beer-heavenly-cow` (claim_type: `direct`; 2 units)
- Added: `sekhet-hetep-field-of-rest-heavenly-cow` (claim_type: `inferred`; 1 units)
- Added: `hfaw-serpents-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `djet-neheh-everlastingness-heavenly-cow` (claim_type: `direct`; 3 units)
- Added: `nebkheperura-royal-framing-heavenly-cow` (claim_type: `direct`; 3 units)
- Added: `itn-disk-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `thoth-deputy-not-on-shrine-heavenly-cow` (claim_type: `direct`; 1 units)
- Added: `comparative-destruction-and-withdrawal-heavenly-cow` (claim_type: `speculative`; 2 units)

## Source corrections (authorized)

ḫr → ẖr for T28+D21 groups: 13 occurrences in 12 log entries (chapter 1: 1:4, 1:18; chapter 2: 2:10 fill, 2:14, 2:16, 2:19 ×2, 2:23 ×2, 2:24 ×2, 2:25, 2:27). They are logged in each source file's `corrections` array and in `work/source-corrections.md`. No English changed.

## Question log

| Q | Unit | Issue (abridged) | Resolution |
|---|---|---|---|
| Q1.0 | BHC-WOH-1:1 | Glossary coverage and English apparatus. The central glossary 6.5.0 has no Egyptian entrie… | Glossary `bracket-convention-heavenly-cow`: apparatus adopted with ‹…› unified on … (Q3.0/Q4.1 convention); English of ch. 1–2 changed accordingly. |
| Q1.1 | BHC-WOH-1:1 | Divine and place names. No Egyptian proper-name convention exists. Draft: Ra, Nun, Shu, Te… | Glossary: Ra/Nun/Shu/Tefnut/Nut/Geb/Thoth entries and `egyptian-place-names-heavenly-cow`, `abu-elephantine-heavenly-cow`, `iunu-heavenly-cow`, `eye-of-ra-hathor-sakhmet-heavenly-cow`: Egyptian forms as drafted; Ra (not Re). |
| Q1.2 | BHC-WOH-1:1 | rmṯ (with man-and-woman determinatives), throughout both chapters.… | Glossary `rmt-men-and-women-heavenly-cow`: 'men and women' kept (flagged for founder preference, see below). |
| Q1.3 | BHC-WOH-1:1 | m-ḫt wnn=f m nsyt rmṯ nṯrw m ḫt wꜥ.tꞽ: Budge divides ḫt 'things' and wꜥ.tꞽ 'the One'; the … | Glossary `m-ht-wat-together-heavenly-cow`: idiom 'together'; English changed at 1:1. |
| Q1.4 | BHC-WOH-1:2 | ꜥnḫ wḏꜣ snb after ḥm=f, throughout (also 1:4, 2:15, 2:27, V12).… | Glossary `ankh-wedja-seneb-heavenly-cow`: 'life, prosperity, health'; English changed at 1:2, 1:4, 2:15, 2:27, V12. |
| Q1.5 | BHC-WOH-1:4 | ⸢b⸣[...] in the list of gods: Lefébure shows b and hatching; Naville 1876 draws the full w… | Note at 1:4 + `geb-heavenly-cow`: gap kept (b[…]); Naville's Gb in the note. |
| Q1.6 | BHC-WOH-1:4 | ḥnꜥ ḫr nṯr=ꞽ Nnw: whether Nun is one of those summoned or part of the time clause 'when I … | Note at 1:4: draft kept (Nun summoned). |
| Q1.7 | BHC-WOH-1:5 | ktkt written V31 X1 V31 X1 without ꜣ, first k read by context; and the imperative ꞽn n=k s… | Note at 1:5: 'in secret (?)' kept. |
| Q1.8 | BHC-WOH-1:6 | Low confidence (Naville only). Ḥwt-ꜥꜣt (sign group read with doubt), the unread stretch af… | Note at 1:6 + `egyptian-place-names-heavenly-cow`: 'the Great House' kept. |
| Q1.9 | BHC-WOH-1:7 | Low confidence. The opening of the unit is the Naville 1876 fill for col. 6 (Lefébure gutt… | Glossary `rekhyt-common-folk-heavenly-cow`: 'the common folk (rḫyt)'; English changed at 1:7. |
| Q1.10 | BHC-WOH-1:9 | kꜣ.n=sn mdt r=ꞽ; tpyw-ꜥ; mꜥ ṯn wꞽ ḥḥ=ꞽ; smꜣ group analysis uncertain (col. 9).… | Note at 1:9: draft kept. |
| Q1.11 | BHC-WOH-1:10 | sr? (A21 A40, doubtful) and qmꜣ (read by context); wꜣꞽw ꞽm=k.… | Note at 1:10: draft kept. |
| Q1.12 | BHC-WOH-1:11 | ḫꜣst (also 1:13); and sn‹?› ⸢ḥr⸣? read as snḏ 'afraid' without G54.… | Note at 1:11: 'mountain land' kept. |
| Q1.13 | BHC-WOH-1:12 | The Eye of Ra and Hathor: ꞽrt is feminine (ḥw=s, hꜣ=s) and 'goes down as (m) Hathor'. Pron… | Glossary `eye-of-ra-hathor-sakhmet-heavenly-cow` + commentary 1:12: 'she', 'she goes down as Hathor'. |
| Q1.14 | BHC-WOH-1:14 | ꞽꞽ.wꞽ m ḥtp (also 1:24); ꞽr.t n ⸢ꞽr⸣[...] (Eye of the one who made […]? 'what was done for… | Note at 1:14: draft kept. |
| Q1.15 | BHC-WOH-1:15 | Sakhmet: ḫpr Sḫmt pw follows sḫm 'prevail' (a pun) and makes Sakhmet the form of the ragin… | Commentary 1:15 + `eye-of-ra-hathor-sakhmet-heavenly-cow`: šbbt untranslated. |
| Q1.16 | BHC-WOH-1:16 | šwt nt ẖt (H6? doubtful) and ḏd.ꞽn without a subject.… | Note at 1:16: draft kept. |
| Q1.17 | BHC-WOH-1:17 | ddꞽt (the source writes ddꞽt, not dꞽdꞽ), the substance fetched from Abu and ground for the… | Glossary `ddit-red-ochre-heavenly-cow` (inferred): red ochre; English changed at 1:17, 1:18; chapter title 'ochre beer'. |
| Q1.18 | BHC-WOH-1:18 | nḏ 'grind' and the barley words not secured; '[…]f' with the blood determinative read as t… | Note at 1:18: 'blood (?)' kept. |
| Q1.19 | BHC-WOH-1:19 | nswt-bꞽty (also 1:21); the clause nfr ꞽꞽ r=ꞽ ꞽw=ꞽ r ‹?› ḥtp and the run ḫnt ꞽꞽꞽ (three tal… | Glossary `nswt-bity-heavenly-cow`: 'King of the South and North' kept. |
| Q1.20 | BHC-WOH-1:20 | rmṯ ꞽb? r: Lefébure draws a face (ḥr), Naville the heart-jar (ꞽb); the phrase is not secur… | Note at 1:20: 'heart (?)' kept as settled; ESCALATED (Lefébure ḥr vs Naville ꞽb). |
| Q1.21 | BHC-WOH-1:21 | Verb before .ꞽn not identified; ⸮sꜣṯ?.t.tw 'poured out' kept with doubt; nfrw grḥ; sḏrt ḥq… | Glossary `sdrt-hqt-sleeping-beer-heavenly-cow` + note 1:21: Budge-literal kept. |
| Q1.22 | BHC-WOH-1:22 | šsp? 4 (D48? over four strokes) read 'four palms' with doubt; Budge 'the meadows of the Fo… | Glossary `ba-and-baw-heavenly-cow`: 'by the might (bꜣw)'; English changed at 1:22; 'four palms (?)' kept. |
| Q1.23 | BHC-WOH-1:23 | Suspected scribal points, kept in the English: wn.ꞽn.t probably for wn.ꞽn=s (translated 's… | Note at 1:23: translated as drafted, spelling noted. |
| Q1.24 | BHC-WOH-1:24 | ꞽmꜣtꞽ (epithet or name) and the aetiology of nfrwt in ꞽmꜣw.… | Note at 1:24 + `egyptian-place-names-heavenly-cow`: draft kept. |
| Q1.25 | BHC-WOH-1:25 | ꞽpn after ḥb (N35 Y1 unexplained); ḥmwt 'maidservants'; m trw rnpt.… | Note at 1:25: draft kept. |
| Q2.0 | BHC-WOH-2:1 | ꞽn wꞽ m mr n hh n mr ḫpr ḫr trꞽ wꞽ ꞽn mr: construction not secure; the final ꞽn mr read as… | Note at 2:1: draft kept. |
| Q2.1 | BHC-WOH-2:2 | ꜥnḫ=ꞽ n=ꞽ (oath, cf. 1:14), sp n ꞽwtꞽw, and n wn ꜥnd ꜣwt ꜥ=ꞽ; wr r (col. 27, D21 as comple… | Note at 2:2: draft kept. |
| Q2.2 | BHC-WOH-2:3 | ḏd.t.n (relative form, possibly for ḏd.ꞽn; kept as written) and m bh, a verb the referee d… | Note at 2:3: draft kept. |
| Q2.3 | BHC-WOH-2:4 | n ꞽw ꞽꞽ=ꞽ r ꞽṯt wꞽ ky: ꞽṯ read with doubt (V15?), clause not secure.… | Note at 2:4: draft kept. |
| Q2.4 | BHC-WOH-2:5 | Low confidence. sꜣ Šw ꞽrt=k n ꞽt=f: ꞽrt=k as 'your Eye' (Budge 'be thou the Eye for thy fa… | Note at 2:5: draft kept. |
| Q2.5 | BHC-WOH-2:6 | Low confidence. ꞽḫ m-ꜥ ꞽr=f (m-ꜥ read with doubt) and Nut's reply in the lacuna.… | Note at 2:6: draft kept. |
| Q2.6 | BHC-WOH-2:7 | Nut as the cow. The egy has ḫpr Nwt [...]: what Nut becomes is lost in Seti I; Budge resto… | Commentary 2:7 + `nut-heavenly-cow`: 'Nut became […]', no restoration; 'stood (?)'; ch. 2 title drops 'Nut becomes the cow'. |
| Q2.7 | BHC-WOH-2:8 | Low confidence. '[…]ḫr=n' read as sḫr 'overthrow' from the fallen-man determinative; ḫf‹?›… | Note at 2:8: draft kept. |
| Q2.8 | BHC-WOH-2:9 | Low confidence. ꜥḥꜥ.n ꞽr=f tꜣ m kkw: ꞽr=f as the particle (r=f) or as 'he made'; Ḥwt-ꜥꜣt (… | Note at 2:9: draft kept. |
| Q2.9 | BHC-WOH-2:10 | Low confidence. The unit ends in the Naville 1876 fill for col. 35 (Lefébure gutter), whos… | Glossary `bracket-convention-heavenly-cow` + note 2:10: referee's [rmṯ] (plural strokes completing col. 34's rmṯ) not carried into the English; English changed; ESCALATED for a check on Naville pl. B. |
| Q2.10 | BHC-WOH-2:11 | Low confidence (Naville only). The aetiology of slaughter/sacrifice (šꜥt): sꜣ?, tp?, ḫt‹w›… | Note at 2:11: literal fragments kept. |
| Q2.11 | BHC-WOH-2:12 | Low confidence (Naville only). smꜣ=f st Nwt: smꜣ 'unite' or smꜣ 'slay' (same transliterati… | Note at 2:12: draft kept. |
| Q2.12 | BHC-WOH-2:13 | Low confidence. The unit opens with the Naville 1876 fill for col. 37; šꜣq? doubtful; Budg… | Note at 2:13: literal fragments kept. |
| Q2.13 | BHC-WOH-2:14 | Low confidence. ꜣꜣ? and ꞽ ḥw? not secured; m ꜥšꜣ rmṯ 'among the multitude of men and women… | Note at 2:14: draft kept. |
| Q2.14 | BHC-WOH-2:15 | Low confidence. The puns of the Field of Offerings and Field of Reeds: ḥtp 'be at rest, be… | Glossary `sekhet-hetep-field-of-rest-heavenly-cow` (inferred): 'field of rest (sḫt ḥtp)' kept. |
| Q2.15 | BHC-WOH-2:16 | Low confidence. The aetiology of the stars: sbꜣw twice; nꞽwt? 'town', rꞽ rꞽ? and the claus… | Note at 2:16: 'stars (sbꜣw)'. |
| Q2.16 | BHC-WOH-2:17 | Low confidence. wn.ꞽn st Nwt ḥr sd‹ꜣ› 'Nut was trembling'; m qꜣ‹w› read as 'because of the… | Note at 2:17: draft kept. |
| Q2.17 | BHC-WOH-2:18 | Ḥḥw (also 2:19, 2:22; captions V2, V4 ḥḥ): the supports of the sky / the Heh gods; ḥw? rea… | Glossary `hehu-heh-gods-heavenly-cow`: 'the Heh gods' (draft 'Heh-supports' replaced at 2:18, 2:19, 2:22). |
| Q2.18 | BHC-WOH-2:19 | Transliteration point (not an emendation): in Seti cols. 41-50 the referee writes ḫr for t… | Authorized source correction ḫr→ẖr applied (13 occurrences, work/source-corrections.md); English already 'under'. One T28-without-D21 case ESCALATED. |
| Q2.19 | BHC-WOH-2:20 | r ꜥt? (D21 D21 D36 X1) read with doubt; ms? 'carry'; the egy has sꜣt=f 'his daughter' on h… | Note at 2:20: as written ('his daughter'). |
| Q2.20 | BHC-WOH-2:21 | Rubric: ḏd.tw rꜣ pn ‹?› ‹?›t ꞽḥt; the words between rꜣ pn and ꞽḥt (Budge 'over [a figure o… | Note at 2:21: rubric with … kept. |
| Q2.21 | BHC-WOH-2:22 | Ḥḥw nt / Ḥḥw n (Budge 'Heh-enti') and m ḥr 'in front of'; the measure/colour words after r… | Note at 2:22 + `hehu-heh-gods-heavenly-cow`. |
| Q2.22 | BHC-WOH-2:23 | sbꜣw 9 ḥr ẖt (stars on the cow's belly); mnty 'the two thighs'; ꞽt after ẖt and tꞽw? ꞽ not… | Note at 2:23: draft kept. |
| Q2.23 | BHC-WOH-2:24 | Colour word (Budge 'green qenat colour') not read; rd‹wy›=f 'his legs' read with doubt (Bu… | Note at 2:24: 'his legs (?)'. |
| Q2.24 | BHC-WOH-2:25 | ḥmw? (P8) and kꜣr? (box sign) were read from Budge's English, not from a secured spelling;… | Glossary `itn-disk-heavenly-cow`: 'the disk (?)' (English changed); rudder (?)/shrine (?) kept on the sign evidence (P8, shrine sign). |
| Q2.25 | BHC-WOH-2:26 | Low confidence. ꞽꜣbt? (arch with cord, not identified) 'left' or 'east'; mnḏ‹wy› 'udders';… | Note at 2:26: 'on the left (?)'. |
| Q2.26 | BHC-WOH-2:27 | Low confidence: col. 49-50 captions only partly read (rwt, wꞽ ꞽm=ꞽ, dꞽ=ꞽ ꞽr, the bark, ꜥnḫ… | Note at 2:27: literal fragments kept. |
| Q2.27 | BHC-WOH-2:28 | sꜣw … =sn 'guarding … their' (Budge 'They keep ward'); ꞽꞽ at the head not read.… | Note at 2:28: draft kept. |
| Q2.28 | BHC-WOH-2:29 | mꜣꜥ.t as the goddess Maat or 'truth'; ꜥq=sn 'they enter'; ꞽ-ḥwt(?) and ww(?) doubtful.… | Note at 2:29: 'Maat'. |
| Q2.29 | BHC-WOH-2:30 | twt 'figure, image'; ꞽꜣb… read 'left'; ḫ.t(?) on Budge's evidence (plain circles, Aa1).… | Note at 2:30: draft kept. |
| Q2.30 | BHC-WOH-2:31 | ꞽr pr.t=f (also V16); tꜣ ꞽḥ.t(?) 'the cow' with the Late Egyptian article, the forked sign… | Note at 2:31: 'Guardian of his going forth'. |
| Q2.31 | BHC-WOH-2:32 | ꞽꜣw 'old one' and ꞽꜣw / ꞽꜣw.t 'praise' (G1 M17 with a kneeling figure, possibly transposed… | Note at 2:32: draft kept. |
| Q2.32 | BHC-WOH-2:33 | ḥr.w(?) pt 'upper sky' and sbꜣ 'star' (cf. the stars, 2:16, 2:23, V5); r-ꞽm(ꞽ)-w(?) 'betwe… | Note at 2:33: draft kept. |
| Q2.33 | BHC-WOH-2:34 | Low confidence, TUT-primary by position: the shrine's own deity captions W-09-W-18, no Set… | Note at 2:34 + `djet-neheh-everlastingness-heavenly-cow`: kept, ḏ.t → 'everlastingness (?)' (English changed); royal framing in note. |
| Q2.34 | BHC-WOH-2:V1 | nfr nfr nfr on the shrine (Seti V1 the same); Budge gives no rendering.… | Note at V1: 'Good, good, good'. |
| Q2.35 | BHC-WOH-2:V2 | ḥḥ written with the god with raised arms (C11): the god Heh or 'million'; pairing of the s… | Glossary `hehu-heh-gods-heavenly-cow` + note V2: 'Heh', physical-order pairing. |
| Q2.36 | BHC-WOH-2:V3 | A single falcon: a caption ḥr or a figure.… | Note at V3: 'Horus (?)'. |
| Q2.37 | BHC-WOH-2:V4 | As V2: ḥḥ on the shrine, Seti V4 keeps only '… n'; first sign damaged.… | Note at V4: as V2. |
| Q2.38 | BHC-WOH-2:V5 | Low confidence. sbꜣ 'star'; ḥtp(?) on an unidentified bar-with-object sign; reading direct… | Note at V5: draft kept. |
| Q2.39 | BHC-WOH-2:V6 | ḥr.t: 'the sky' or 'the Upper One' (feminine).… | Note at V6: 'The sky'. |
| Q2.40 | BHC-WOH-2:V7 | Low confidence. ꞽr(?) and the eye-like sign beside M17 not certain.… | Draft kept (…). |
| Q2.41 | BHC-WOH-2:V8 | Low confidence (Naville only, small drawing). zꜣ=ꞽ(?) 'my son'; the lower group may belong… | Note at V8: draft kept. |
| Q2.42 | BHC-WOH-2:V12 | fnḏ(?) (D19?) 'nose' and pw(?); matches Budge's 'Life, strength, and health be to thy nost… | Note at V12 + `ankh-wedja-seneb-heavenly-cow`. |
| Q2.43 | BHC-WOH-2:V13 | Low confidence (Naville only): no sign identified.… | Note at V13: …. |
| Q2.44 | BHC-WOH-2:V14 | Low confidence: cobra-and-circle group unresolved before m ḏd.… | Draft kept ('… saying'). |
| Q2.45 | BHC-WOH-2:V19 | Low confidence: figures and signs not settled.… | Note at V19: …. |
| Q2.46 | BHC-WOH-2:V10 | ḫr.t(?)=k (plain circle N5 or Aa1) and the ankh row order.… | Note at V10: 'Your portion (?)'. |
| Q2.47 | BHC-WOH-2:V15 | zꜣ=k ꞽm(?): 'your son there' (Budge 'Thy son is with me').… | Note at V15: 'Your son there (?)'. |
| Q3.0 | BHC-WOH-3:1 | Bracket and gap convention for this draft (no Egyptian entry exists in central glossary 6.… | Glossary `bracket-convention-heavenly-cow`: convention adopted for the whole book. |
| Q3.1 | BHC-WOH-3:1 | Divine names: no Egyptian name entries exist. Draft uses the forms in _meta.json chapter t… | Glossary `nun-heavenly-cow` etc.: Ra/Geb/Thoth; 'Nu' → 'Nun' (English changed at 3:2). |
| Q3.2 | BHC-WOH-3:1 | Royal framing columns: this chapter's `framing` array is empty. The shrine's framing colum… | Note at 3:1 (chapter note) pointing to the framing at 2:34 and 4:2; prenomen at 3:11. |
| Q3.3 | BHC-WOH-3:1 | Low-confidence unit (S-01–S-02). 'nꞽs m⸢ꜥ⸣ n=ꞽ': the damaged mꜥ has no counterpart read in… | Note at 3:1: 'Call out (?)' kept. |
| Q3.4 | BHC-WOH-3:2 | Shrine wording vs Seti 56–57: (1) 'ḏd.ꞽ' is written without n (Seti ḏd.ꞽn); translated neu… | Note at 3:2: 'their powers (?)' kept. |
| Q3.5 | BHC-WOH-3:3 | ḥfꜣw (I14 snake determinative), the serpents of Geb. No glossary entry. Budge 1912: 'worms… | Glossary `hfaw-serpents-heavenly-cow`: 'serpents'. |
| Q3.6 | BHC-WOH-3:3 | Shrine wording vs Seti 58: (1) 'nb.t n ḥfꜣ.t ḥfꜣw=k' has a feminine ḥfꜣ.t before ḥfꜣw=k (S… | Commentary 3:3: 'mound (?)' kept. |
| Q3.7 | BHC-WOH-3:4 | Shrine has 'ḫ.t nb.t r ḫ rḫ=sn' where Seti 58 has 'ḫ.t nb.t rḫ=sn' (extra 'r ḫ', untransla… | Note at 3:4: 'in every'. |
| Q3.8 | BHC-WOH-3:5 | Low-confidence unit (S-09). Only 'wbn?' (draft 'shine (?)'; Budge's Seti 'I shall shine up… | Note at 3:5: minimal rendering kept. |
| Q3.9 | BHC-WOH-3:6 | Low-confidence unit (S-10–S-11). Where Seti 59 has ḥkꜣ 'magic/words of power', the shrine … | Glossary `heka-magic-heavenly-cow` + note 3:6: ḥkꜣ/ḥqꜣ left untranslated (…). |
| Q3.10 | BHC-WOH-3:7 | Low-confidence unit (S-12–S-13). The shrine has no sign identifiable as Wsꞽr 'Osiris' (Set… | Note at 3:7: as drafted, Osiris only in the Seti comparison. |
| Q3.11 | BHC-WOH-3:8 | Shrine vs Seti 62: Ḏḥwtꞽ has a seated-god determinative (Seti none); 'ḥr ꜥ?' with an extra… | Note at 3:8: as drafted. |
| Q3.12 | BHC-WOH-3:9 | Shrine omits 'ḥm n' before 'nṯr pn' (W-20 top preserved, so not a loss): 'this god', not '… | Note at 3:9: 'house (?)'. |
| Q3.13 | BHC-WOH-3:10 | Thoth aetiology column (W-19). (1) ꞽr.t: draft 'making' (Budge for Seti: 'I would make lig… | Commentary 3:10: as drafted. |
| Q3.14 | BHC-WOH-3:10 | Thoth as Ra's deputy (ꞽsṯ / ꞽsṯn, Budge 'Thou shalt be in my place (asti) … the Asti of Ra… | Glossary `thoth-deputy-not-on-shrine-heavenly-cow` + commentary 3:10: no rendering; chapter 3 retitled 'Thoth summoned'. |
| Q3.15 | BHC-WOH-3:11 | King's prenomen inside the Cow text (S-25): 'ḥm? nswt nb tꜣ.wy <Nb-ḫprw-Rꜥ>' within a spee… | Glossary `nebkheperura-royal-framing-heavenly-cow` + commentary 3:11: 'Nebkheperura', identified as Tutankhamun's throne name in the commentary. |
| Q3.16 | BHC-WOH-3:11 | Low-confidence, positional unit (S-25–S-27 ~ Seti 67(rest)–72 by position only; no run of … | Note at 3:11: as drafted. |
| Q3.17 | BHC-WOH-3:12 | Low-confidence, positional unit (S-28–S-32 ~ Seti 73–83 by proportion, unverified). (1) 'ẖ… | Note at 3:12: as drafted. |
| Q3.18 | BHC-WOH-3:13 | Caption of the male figure, given twice (S-scene-1, -4). The bird is read 'gb?/sꜣ?' (Geb o… | Note at 3:13: 'Geb (?) or son (?)'. |
| Q3.19 | BHC-WOH-3:14 | ḏt (caption of the female figure, twice). Budge renders the pair nḥḥ/ḏt as 'Eternity' and … | Glossary `djet-neheh-everlastingness-heavenly-cow`: 'Everlastingness'. |
| Q3.20 | BHC-WOH-3:15 | Low-confidence, positional unit (S-scene-3, the line under the two figures). Only 'ḥr?' ('… | Note at 3:15: as drafted. |
| Q4.0 | BHC-WOH-4:2 | Royal framing column (this chapter's `framing` array): foot of S-37, 'nswt? <Nb-ḫprw-Rꜥ>' … | Glossary `nebkheperura-royal-framing-heavenly-cow` + note 4:2: shown as a note, not as a unit. |
| Q4.1 | BHC-WOH-4:1 | Bracket and gap convention for this draft (no Egyptian entry exists in central glossary 6.… | Glossary `bracket-convention-heavenly-cow`. |
| Q4.2 | BHC-WOH-4:1 | bꜣ 'ba' (the ba litany, Seti 85–87: 'bꜣ pw n Šw … bꜣ pw n Nw Rꜥ …'; Budge 'It is the Soul … | Glossary `ba-and-baw-heavenly-cow` + commentary 4:1: 'ba' untranslated, in comparison notes only (not read on the shrine); chapter 4 retitled. |
| Q4.3 | BHC-WOH-4:2 | ḥkꜣ / ḥkꜣ.w 'Heka / magic'. Not read in the shrine's egy of 4:1–4:2 (positional block). In… | Glossary `heka-magic-heavenly-cow` + commentary 4:2: 'Heka' personified, 'magic' otherwise; notes only. |
| Q4.4 | BHC-WOH-4:1 | Low-confidence, positional unit (S-33–S-34 ~ Seti 84–87 by position; anchor = S-34 jars + … | Note at 4:1: as drafted. |
| Q4.5 | BHC-WOH-4:2 | Low-confidence, positional unit (S-35–S-37 ~ Seti 88–90). (1) 'nb ꞽr n=f tp' drafted 'lord… | Note at 4:2: as drafted. |
| Q4.6 | BHC-WOH-4:3 | Shrine vs Seti 91: dd.w written with one tall cone (X8?/M44?) + bird (Seti D37 D37 G43); Ḏ… | Note at 4:3: as drafted. |
| Q4.7 | BHC-WOH-4:4 | (1) 'nṯr nṯr?' written twice, twice: drafted as a dual writing 'the two gods (?)' (Seti 91… | Note at 4:4: 'the two gods (?)'. |
| Q4.8 | BHC-WOH-4:5 | Low-confidence unit (S-23–S-24 ~ Seti 92). 'ḏd ⸢Rꜥ?⸣' drafted 'Ra (?) says'; N5 may be rꜥ … | Note at 4:5: 'Ra (?) says'; numeral reading noted. |
| Q4.9 | BHC-WOH-4:6 | Seti-only, low-confidence units 4:6–4:8 (Seti 93–95, closing rubric, entrance wall). Wheth… | Note at 4:6: as drafted; Budge's sense described in the note, not the English. |
| Q4.10 | BHC-WOH-4:3 | Divine names as in chapter 3: Ra, Thoth, Shu (from _meta.json), Nu (Budge) where needed.… | Divine-name entries: Ra/Thoth/Shu. |

## Post-review changes (2026-12-05)

The Reviewer (`chapters-1-4-reviewer-report.md`, claude-opus-5-5) approved all four chapters with changes. The Editor applied every required change and most of the recommended ones. All chapters are now `translation.status` "awaiting-human", version "1.0.0", `verificationTier` "provisional"; reviewer, reviewedAt and reviewerReport are filled in. Overlay glossary 1.0.0 → 1.0.1.

**Source corrections (authorized; logged):**
- 2:24: T28 ḫr → ẖr.
- 2:10: fill head [rmṯ]‹w› → ‹w› (the visible plural strokes complete rmṯ in col. 34).
- 3:3: ḥn[ꜥ] → ḥn[...] (the ꜥ was a restoration from Seti).
- 1:20: ꞽb? → ḥr? (the copy text, Lefébure).

**validate.py:** now applies the `corrections` arrays as a correction map; 0 errors.

**English revised in 15 units:**
- 1:1 'when he was in the kingship'.
- 1:6 'Great House (?)'.
- 1:7 the fill without speech marks.
- 1:10 'sit (?)'.
- 1:16 'shadow (?) of a body'.
- 1:17 'the sktt (?)'.
- 1:20 'face (?) (ḥr)'; 'are slain'.
- 2:13 the fill without speech marks.
- 2:16 'stars (?)'.
- 2:20 '(a woman sign) his …', and 'carried'.
- 2:23 'Nine (?) stars', with 'or six' in the note.
- 2:25 '(an oar sign), (a shrine-shaped sign)'; the Budge-derived ḥmw/kꜣr are not used.
- 2:34 'lord | star (?)', so no words are joined across columns W-09/W-10.
- 3:3 '[…] moreover'.
- 3:10 'house (?) … life (?)'.

**Notes and glossary:**
- Notes revised at:
  - 1:1, 1:4, 1:6, 1:7, 1:10, 1:16, 1:17, 1:20, 1:22;
  - 2:10, 2:12, 2:13, 2:16, 2:20, 2:23, 2:25, 2:34, V9;
  - 3:3, 3:10, 3:11 (hedged as a positional alignment), 3:13 (Hornung cited);
  - 4:1.
- `hehu-heh-gods-heavenly-cow` no longer governs 1:9 (ḥḥꞽ 'seek').
- The bracket-convention entry has its count fixed and is extended with: the | column mark, no speech marks without a verb of speaking, and signs read only from Budge are described rather than read.
- The nebkheperura rationale is hedged.

**Chapter 4 title.** Now 'Closing columns: the shrine's last columns, a Thoth passage, and Seti I's last columns' (short: 'Closing columns').

**Speculative notes (1:23, 2:7).** Both stay speculative and notes-only, and both now cite *The Book Which Tells the Truth* ch. 2 (TBWTT-2:58, 2:66; 2:78).
- 1:23 adds the Atrahasis difference: there one god decrees the flood and another saves Atrahasis, and the cause is humankind's noise; here the same god decrees and halts the destruction, and the cause is a plot against the king. It also aligns 'flooded with the poured beer (*mw*)' with 1:22.
- 2:7 now rests on the book as a whole, and adds the contrast between a single weary king-god and the collective decision of the creators.

**Still open for the human:**
1. Founder sign-off by name on `comparative-destruction-and-withdrawal-heavenly-cow`.
2. Plate checks:
   - 1:20: D2 vs F34, Lefébure pl. XV vs Naville pl. A;
   - 1:7: the word division of col. 6 on Naville pl. A;
   - 2:23: the stroke count (nine or six);
   - 2:10: the Z2 at the head of col. 35.
3. 3:1 *Ḏḥwtj* → *Ḏḥwtꞽ*: a notation fix outside the authorization.
4. Style choice for rmṯ ('men and women' vs 'humankind').
5. The reader should show one chapter-title form only (`_meta.json` long titles vs the short titles in the chapter files).
