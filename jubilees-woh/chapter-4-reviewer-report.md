# Jubilees, chapter 4: reviewer report

Reviewer: claude-opus-5-6 acting as woh-reviewer, 2026-12-24.
Checked: all 33 verses of `drafts/chapter-4.json` (2.0.0-rc1, `editor-review`) against `source-gez-4.json`. 409 = EAP286/1/1/409; 414 = EAP286/1/1/414.

**Counts: approve 26, revise 7 (4:1, 4:4, 4:17, 4:24, 4:25, 4:31, 4:33), flag 0.**
Two revisions touch the text (4:17; and the transcription in 4:33). The others are notes. Nothing is left out or misread in the English. No lens leakage.

Order of work: I read the Ge'ez of every verse first, then the English. I opened the editor's report after that, but before I had written the verdicts down. It did not change any of them.

## Corrections, most important first

### 1. 4:33, the two number signs can be read: they are 30 and 50

The editor asked for other numbers by the same hand. I compared these on the images:

| Sign in 4:33 | Same sign elsewhere in 409 | Value there |
|---|---|---|
| 97a.15, a ሀ joined to an arch | 109a.2 (line begins ነገርዎ፡ለኖሕ), "thirty-three", next to a ፫ of quite another shape; 115a.5 | 30 (፴) |
| 97a.16, like the letter ሃ | 114a.26, "nine hundred and fifty years", Noah's age; 115a.4 | 50 (፶) |

The ፫ of this manuscript looks like ር (103b.3, 109a.2–3, 115a.1), and its ፭ like ረ (97a.11, 114a.28). Neither is what stands in 4:33. So the scribe wrote 30 and 50 for 3 and 5. The readers' notes show the same slip at 105b.11 (7:17, 30 for 3). A week has seven years, so the numbers give no sense, and "[third]" and "[fifth]" from 414 stay as they are.

- English text: no change.
- Transcription, in `source-gez-4.json` and in `text` of the chapter: `ወበ፫፡ዓመት` -> `ወበ፴፡ዓመት`; `ወበ፭፡ዓመቱ` -> `ወበ፶፡ዓመቱ`. The `translit`, the two `manuscriptNotes`, `uncertainWords` and the comparison fields must follow. `ወ፭` in the jubilee number (97a.11) stays.
- Note, current: "The signs for the two numbers in brackets cannot be read with certainty in this manuscript; “third” and “fifth” are taken from the manuscript of 1505–1506, which writes them as words, and Charles’s edition agrees."
- Note, proposed: "This manuscript appears to have the number signs for 30 and 50, a slip for 3 and 5, since a week has only seven years. “Third” and “fifth” are taken from the manuscript of 1505–1506, which writes them as words, and Charles’s edition agrees." (The rest of the note stays.)
- `translation.sourceText`, current: "are missing in that manuscript, replace a slip that gives no sense, or (4:33) stand for number signs that cannot be read with certainty." -> proposed: "are missing in that manuscript or replace a slip that gives no sense."

### 2. 4:24, note

"The Lord must be meant" is too firm, and "it was given to him" is left unexplained although Charles's text differs.

- Current: "“He brought” names no one; the Lord must be meant. The manuscript of 1505–1506 says the opposite: none of the water of the flood came upon the land of Eden, because of Enoch. “Tell” is supplied from that manuscript, and Charles’s edition has it too; this manuscript has “do”, probably a slip caused by the next words, “every deed”, which come from the same verb."
- Proposed: "“He brought” names no one; probably the Lord is meant. The manuscript of 1505–1506 says the opposite: none of the water of the flood came upon the land of Eden, because of Enoch. What was “given to him as a sign” is not said; in Charles’s edition Enoch himself “was given as a sign”. “Tell” is supplied from the manuscript of 1505–1506, and Charles’s edition has it too; this manuscript has “do”, probably a slip caused by the next words, “every deed”, which come from the same verb."

The supplied word was checked on the image of 414: **ይንግር is certain.** It is divided, ይ at the end of 14Lb.7 and ንግር at the start of 14Lb.8, before ኵሎ፡ግብረ. The same word stands complete in 14Lb.6. The first letter of ንግር is clearly ን, and no ብ stands between ግ and ር. In 409, ይግበር (95b.25) is equally clear. The bracket is needed.

### 3. 4:17, text

- Current: "so that humankind might know the time of the year and their orders, month by month."
- Proposed: "so that humankind might know the time of the year and the orders of each of their months."
- Reason: "their orders" seems to refer to humankind. ሥርዓታቲሆሙ፡ለለ፡ወርኆሙ is "their orders, for each of their months", and the proposed words match "the order of their months" earlier in the verse.

### 4. 4:31, note

The Ge'ez is only እምድኅሬሁ፡በአሐዱ፡ዓም, "after him in one year". The reader should know that "one year after him" is a choice.

- Current: "“After him” means after Adam. If Adam died in the year 930, the next year, 931, is exactly the last year of the nineteenth jubilee."
- Proposed: "“After him” means after Adam. The words could also mean “in the same year”, but if Adam died in the year 930, the next year, 931, is exactly the last year of the nineteenth jubilee."

### 5. 4:25, note

- Current: "it is not known which mountain is meant."
- Proposed: "the text does not say which mountain is meant."
- Reason: the current words are a claim about all research, which was not checked.

### 6. 4:4, note

- Current: "Charles took it for a misunderstood Hebrew word, the “fugitive” of Genesis 4:14."
- Proposed: "Charles took it for a garbled copy of the Hebrew word for “fugitive” in Genesis 4:14."
- Reason: Charles writes "corrupt transliteration". That is a word copied by sound and then spoiled, not one misunderstood.

### 7. 4:1, note

- Current: "A week of years is seven years, and a jubilee is 49 years."
- Proposed: "“The fourth” and “the fifth” are the next weeks of the same jubilee. A week of years is seven years, and a jubilee is 49 years."
- Reason: "In the fourth" can be taken as a year.

## Verdict on every verse

| Verse | Verdict | Reason |
|---|---|---|
| 4:1 | revise (note) | Text complete; see 7. |
| 4:2 | approve | ተወከፍነ and ኢተወከፍነ are both "we". The note is true (Charles's B and D). |
| 4:3 | approve | Imperfect ይጸርኅ, ይበኪ and passive ዘተቀትለ follow 409. |
| 4:4 | revise (note) | See 6. Dillmann marks the sense on page 15 of his edition as doubtful; confirmed. |
| 4:5 | approve | ይብሉ is indicative: "will say". "And heard" rightly not added. |
| 4:6 | approve | Complete. |
| 4:7 | approve | No number for the week, no "he said": follows 409. The sum of 130 in the note is right. |
| 4:8 | approve | "He begot" fits the visible letters; the uncertain last letter does not change it. |
| 4:9 | approve | "[a city]" needed: ስማ "its name" has nothing to refer to. |
| 4:10 | approve | "Nine more" is right. |
| 4:11 | approve | "Year" is not written, but the ordinal after a named week implies it; no bracket needed. |
| 4:12 | approve | Without ጸውዖ the verb has no sensible object. Bracket right. |
| 4:13 | approve | "Third jubilee of the fifth week" is impossible. Bracket right. |
| 4:14 | approve | Complete. |
| 4:15 | approve | The angels are the natural subject of ወይግበሩ; the note leaves the other possibility open. |
| 4:16 | approve | Loose date and እንከ "then" kept. |
| 4:17 | revise (text) | See 3. The rest follows 409, and the note states the difference fairly. |
| 4:18 | approve | Complete. |
| 4:19 | approve | "As a testimony" for ስምዐ without ለስምዕ is right. |
| 4:20 | approve | Complete. |
| 4:21 | approve | "Angels of God" (አምላክ). 294 years is right. |
| 4:22 | approve | አበሱ is missing in 409, but "those who were with" makes sense. |
| 4:23 | approve | Dillmann confirms both points: the manuscripts often confuse ተንሥአ and ተነሥአ, and for page 18 of his edition ተንሥአ means "be taken away". The brackets are needed and complete, and the note shows what 409 has. |
| 4:24 | revise (note) | See 2. |
| 4:25 | revise (note) | See 5. ምሴተ and ወይቤ are clear on the image. |
| 4:26 | approve | Dillmann gives ደብረ፡ጽባሕ in Jubilees 4 under "east"; the editor had not found that entry. |
| 4:27 | approve | Follows the manuscripts, not the emendation. |
| 4:28 | approve | Lamech's unfinished sentence rightly left unfinished. |
| 4:29 | approve | "Third" is what 409 has. The sums 930 and 927 are right. |
| 4:30 | approve | "Are one day", without "as", follows 409. |
| 4:31 | revise (note) | See 4. |
| 4:32 | approve | Complete. |
| 4:33 | revise (transcription and note) | See 1. |

## Lens check

No verse reads like a Wheel of Heaven or Raëlian interpretation. 4:15, 4:21–23 and 4:26 are plain. No Hebrew form has been put in place of the Ge'ez. I noticed no wording taken over from a published translation; I did not open one for comparison.

## The editor's points for the founder

1. **4:24, flood and Eden:** agree, keep 409 with the note.
2. **4:29, "third":** agree, keep, no bracket. The verse can be read, and the note gives the sum.
3. **4:27, "that is the year":** agree, keep the manuscripts.

My review adds no point that needs the founder. 4:33 is a correction of the transcription.

## What was checked, and what was not

- Images opened: 409, crops 95b3, 96a1, 97a2, and for the number signs 99b1, 103b1, 109a1, 114a3, 115a1; 414, crop 14Lb1. The 7:17 sign (105b.11) is taken from the readers' notes, not from the image.
- Dillmann's Lexicon opened: ተነሥአ, ተንሥአ, ጽባሕ, ኑኅ, ቀትር. All searches worked. That the pages he cites from his edition are 4:4 and 4:23 is inferred from the context.
- Not looked up again: ምሴት, ተሰጥወ, ትዝምድ, ሐጸጸ. For these I relied on the editor.
- `text` is identical to the source in all verses, and the word counts of `translit` match.
