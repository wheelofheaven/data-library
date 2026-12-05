# Pickthall 1930 reference layer: collation log (quran-woh)

- Keying aid: Project Gutenberg #16955, `P:` lines (pg/pg16955.txt; extracted to pg-keyed.json).
- Copy text: Pickthall, *The Meaning of the Glorious Koran*, New York: Knopf, 1930 (printed in England by Richard Clay & Sons). Internet Archive `MN40248ucmf_9` (University of Chicago microfilm), PDF downloaded 2026-12-05; native 400 ppi page images extracted with pdfimages (scan/nat/).
- Leaves read (PDF/viewer page = 1-based page of the IA PDF; leafNum from scandata.xml):
  - Sura 2: PDF/viewer pages 40–41 (IA leafNum 53–54), printed pp. 27–28
  - Sura 11: PDF/viewer pages 238–240 (IA leafNum 251–253), printed pp. 225–227
  - Sura 15: PDF/viewer pages 276–277 (IA leafNum 289–290), printed pp. 263–264
  - Sura 21: PDF/viewer page 341 (IA leafNum 354), printed p. 328
  - Sura 54: PDF/viewer page 565 (IA leafNum 578), printed p. 552
  - Sura 56: PDF/viewer pages 574–575 (IA leafNum 587–588), printed pp. 561–562

All 70 ayahs read word by word on the images. The scan wins every disagreement. Final text: final.json (mirrored into quran-woh/reference-en-*.json and chapter paragraphs).

## Differences (PG #16955 → 1930 scan)

| # | Ayah | PG #16955 | 1930 scan | Kind |
|---|---|---|---|---|
| 1 | 2:30 | Wilt thou | Wilt Thou | capitalisation |
| 2 | 2:31 | Inform Me | Inform me | capitalisation |
| 3 | 2:34 | save Iblis. | save Iblîs. | diacritic |
| 4 | 2:35 | wrong-doers | wrongdoers | spelling (hyphen) |
| 5 | 2:37 | the relenting | the Relenting | capitalisation |
| 6 | 2:39 | rightful Peoples of the Fire | rightful owners of the Fire | wording |
| 7 | 11:27 | us - nay | us—nay | typographic (dash) |
| 8 | 11:29 | believe - Lo! they have to meet their Lord! - but | believe—Lo! they have to meet their Lord—but | punctuation (PG adds '!' after Lord) + dashes |
| 9 | 11:31 | "I have the treasures of Allah" nor "I have knowledge of the Unseen," nor say I: "Lo! I am an angel!" | “I have the treasures of Allah” nor “I have knowledge of the Unseen,” nor say I: “Lo! I am an angel!” | typographic (quotes) |
| 10 | 11:31 | good - Allah knoweth best what is in their hearts - Lo! | good—Allah knoweth best what is in their hearts—Lo! | typographic (dash) |
| 11 | 11:34 | Allah's | Allah’s | typographic (apostrophe) |
| 12 | 11:36 | No-one | No one | spelling (hyphen) |
| 13 | 11:38 | mock of Us, yet We mock | mock of us, yet we mock | capitalisation (2 pronouns) |
| 14 | 11:42 | son - and he was standing aloof - O | son—and he was standing aloof—O | typographic (dash) |
| 15 | 11:44 | Al-Judi | Al-Jûdî | diacritic |
| 16 | 11:45 | the truth and Thou are | the Truth and Thou art | capitalisation + wording (are/art) |
| 17 | 11:49 | ward off (evil). | ward off (evil) | punctuation (no full stop visible in the scan; probably a dropped sort, reproduced as printed) |
| 18 | 15:26 | potter's | potter’s | typographic (apostrophe) |
| 19 | 15:27 | the jinn | the Jinn | capitalisation |
| 20 | 15:28 | potter's | potter’s | typographic (apostrophe) |
| 21 | 15:29 | My Spirit | My spirit | capitalisation |
| 22 | 15:31 | Save Iblis. | Save Iblîs. | diacritic |
| 23 | 15:32 | O Iblis! | O Iblîs! | diacritic |
| 24 | 15:33 | I am not one to prostrate myself unto a mortal whom Thou hast created out of potter's clay of black mud altered! | Why should I prostrate myself unto a mortal whom Thou hast created out of potter’s clay of black mud altered? | wording + punctuation |
| 25 | 15:34 | for lo! thou art outcast | for verily thou art outcast | wording |
| 26 | 15:35 | Judgment | Judgement | spelling |
| 27 | 15:38 | Till the Day of appointed time. | Till an appointed time. | wording |
| 28 | 21:5 | Allah's messengers | God’s messengers | wording (1930 prints 'God') |

Total: 28 logged differences, of which 21 substantive (wording, capitals, spelling, diacritics, punctuation) and 7 purely typographic (straight quotes / spaced hyphen in PG vs curly quotes / em dash in print). Typographic conversion was applied to every ayah; the table lists the ayahs where it occurs.

## Other observations (no change to PG wording needed)

- Small capitals: the 1930 print sets 'HE said' in small capitals at 11:46, 15:32, 15:34, 15:37, 15:41 (marking the divine speaker); rendered as 'He said', as in PG.
- 11:35: a tiny raised mark after 'invented it?' is a speck, not a footnote marker (the page's only footnote, at 11:40, is numbered 1).
- 11:49: no full stop after '(evil)' at full resolution; probably a dropped sort. Reproduced as printed (no stop).
- 15:30 ends without punctuation in both PG and the 1930 print ('all of them together').
- Footnotes dropped by PG and kept here as referenceNote: 2:31 (Sûfîs/names), 2:35 (dual), 2:36 (plural), 11:40 (oven/deluge). Lines from Pickthall's sûrah introductions kept as referenceNote at 21:4 and 54:1.
- PG's text agrees with the 1930 wording everywhere except 2:39, 11:45 (are/art), 15:33, 15:34, 15:38 and 21:5, where PG differs in wording (probably from a later revised printing; not checked). The 1930 readings were taken.
