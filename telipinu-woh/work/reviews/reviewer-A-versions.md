# Reviewer A: telipinu-woh, chapters 3 and 5

Reviewer: claude-opus-5-5 acting as woh-reviewer. Date: 2026-12-21. Status reviewed: editor-review, 1.0.0-rc1.

This review has its own file name because `reviewer-A.json` and `reviewer-A.md` hold the review of chapters 1–2.

**Method.** Each line was parsed from the transliteration with TLHdig's word aid and then compared with the English, the notes, the copies and the published wording. The editor reports were opened after the verdicts and changed none of them. No dictionary was at hand; points from memory are marked so.

## Result

| Chapter | Lines | approve | revise | flag-for-human |
|---|---|---|---|---|
| 3 | 79 | 73 | 6 | 0 |
| 5 | 47 | 45 | 2 | 0 |

17 proposals: 0 must, 13 should, 4 could. Only two lines change in English (3.2D.II:8p–9p).

New glossary entries: 10 of the 16 are cited in these chapters. 6 approve, 4 revise (copies, bee, evil, fourth version). The other 6 are left to reviewer B. No `claim_type` needs to change, and none is speculative.

**General judgement.** Both chapters are sound and cautious. All losses are shown, and the brackets follow one rule. No word came in from another version: every added word stands on a copy of the same version that is named in the note. The published formulas are kept where the Hittite agrees.

**Lens leakage.** Checked line by line: no flag.

## Main points

1. **3.2D.II:8p–9p, 'to my side'.** *Ammel* is a genitive and needs *katta* to govern it. The present English counts *katta* twice ('to me' and 'down(?)'). Proposed: 'and to my / [side] bring him!' This matches 'beside you' for *katti=tti*. 4.3A.II:6p has the same phrase and must follow.
2. **3.2B.IV:1, 'evil'.** The textual note calls it a noun 'as in iv 8', but the form in -*uš* is the common-gender adjective. The English stays; the notes and the glossary change.
3. **3.2A:1p.** Copy A is the text for six lines, not three.
4. **Glossary, copies.** The rule should also cover copies of the same age, the exception 3.2A:6p, and a copy's words that stand before a loss.
5. **5.4A.II:13p.** The first version still has 'back' after 'stifled(?)', so the rest is not wholly lost there.

## Defended against other readings

- **3.2D.II:6p, 'sting(?)'**: the verb is 'press'; the mark and the note are enough.
- **3.2D.II:6p–7p, 'them'**: B and D agree against CHD's correction, which the edition reports.
- **3.2D.II:12p, question mark**: fits the doubt and the answer 'Leave (it)!', and the note says that it is ours.
- **3.2D.III:12p, 'make drink (his) fill'**: 'make drunk' may be right (from memory), but the edition's gloss is safer.
- **5.4A.II:16p, 'may call(?)'**: *kalliš*- 'call, attract' is a known verb (from memory).

## Founder items

- **F1** ('your bed'): accept.
- **F2**: accept. No. 2 should say 'probably as a question', because the question mark is ours.
- **F3** ('evil fetter(?)'): accept as marked; it does not occur in chapters 3 and 5.

## Check

The proposals were applied to a scratch copy: `check.py` found 0 problems in both chapters.
