# Chapter 1 revision report — 1928 print (2026-11)

**Book:** Thánh Ngôn Hiệp Tuyển, Quyển Nhứt (TNHT-WOH), chapter 1, TNHT-1:1–111
**Pass:** Editor revision, 2026-11-29 (claude-opus-5-5 acting as woh-editor)
**Trigger:** founder-approved change of copy text (2026-11-29). The source is now the 1928 Tây Ninh print (Imprimerie Tam-Thanh, Saigon; BnF 8-INDOCH-808, Gallica ark:/12148/bpt6k4229235h). The former copy text, the daotam.info e-text, follows a later edition. `source-vi-1.json` carries `printCollation`: 102 verses changed, 35 marked `reviewTranslation: true`.
**Version:** `1.0.0-rc1` (`reviewer-approved`, human-ratified 2026-07-03) → **`1.1.0-rc1`**, status **`editor-review`**
**Overlay glossary:** `1.0.0` → **`2.0.0`** (two existing entries modified, so a major bump; no entries added; no speculative entries)

---

## Summary

- **Original-script field (`text`)**: all 102 verses that differ now carry the print text from `source-vi-1.json`. The other 9 already matched. All 111 are identical to the source file (NFC checked). Field shape is unchanged.
- **English changed in 26 verses.** 23 are sense changes on substantive verses. 3 are punctuation or orthography only: v5 (name spelled *HUỜN*), v9 (closing colon becomes a full stop, because v10 now opens with *Thì*), v57 (opening ellipsis, as printed).
- **Commentary written or revised in 28 verses** (vv. 1, 2, 5, 10, 14, 16, 23, 24, 25, 26, 29, 32, 34, 40, 43, 44, 55, 58, 60, 69, 71, 75, 79, 85, 92, 94, 98, 111). Each change names the print reading and the later-edition reading.
- **Cruxes from the 2026-07 single-witness pass:** (b) v32, (c) v40, (e) v71 and (h) v111 are resolved by the print. (a) v26 and (g) v98 are reinterpreted, because the print confirms the reading once taken for a slip. (d) v40 *mỗi gặt* and (f) v92 *Xữ* remain open.
- **History:** the earlier reviewer, sign-off and source fields are kept in `translation.revisions[0].previous`. The top-level fields no longer apply. `translation.revisions[]` follows the isaiah-woh precedent (`version`, `date`, `by`, `change`).
- `editorial_questions[]` stays empty. I did not touch `source-vi-1.json`, `_meta.json`, the 2026-07 editor report or the sign-off package. (`_meta.json` already showed a local modification before this pass, and it is not mine.)

---

## Substantive verses: what changed in the English

All 35 `reviewTranslation` verses were checked. Old → new:

- **TNHT-1:5** — old: “HƯỜN MINH MÂN — arriving to take up the tower of renown.” → new: “HUỜN MINH MÂN — arriving to take up the tower of renown.”
- **TNHT-1:9** — old: “For wielding the planchette or the pen, one must let the spirit and the heart-mind grow still, so that the True Spirit (Chơn-Thần) may go forth out of the vital-body (phách) and come to attend the Master and hear his teaching:” → new: “For wielding the planchette or the pen, one must let the spirit and the heart-mind grow still, so that the True Spirit (Chơn-Thần) may go forth out of the vital-body (phách) and come to attend the Master and hear his teaching.”
- **TNHT-1:10** — old: “When one holds the pen, the hand obeys the True Spirit's dictation and writes it out — much as you, my child, set it down;” → new: “Then the one who holds [the pen] obeys the True Spirit's dictation and writes it out — much as you, my child, set it down;”
- **TNHT-1:14** — old: “if the character is named wrong, it hears and will not accept it:” → new: “if someone outside names the character wrongly, it hears and will not accept it;”
- **TNHT-1:16** — old: “only then may you come before the Precious Sanctuary (Bửu-Điện) to perform the office, letting nothing be lacking that would breach propriety.” → new: “only then may you come before the Precious Sanctuary (Bửu-Điện) to perform the office; do not let anything be lacking and so breach propriety.”
- **TNHT-1:16** — old: “then the spirit must be set to advance and go forth out of the body to attend and receive instruction.” → new: “then the spirit must be made refined and advanced (tinh tấn) to go forth out of the body to attend and receive instruction.”
- **TNHT-1:16** — old: “one must train one's nature toward the utmost of the Saints, Immortals, and Buddhas in order to support the planchette (phò cơ) and teach the Way to all living beings.” → new: “one must train toward the utmost of the Saints, Immortals, and Buddhas in order to support the planchette (phò cơ) and teach the Way to all living beings.”
- **TNHT-1:23** — old: “Keep to your duty according to what the Master wishes, and in days to come you will fully grasp the Master's will.” → new: “Keep to your duty according to what the Master wishes, and one day you will fully grasp the Master's will.”
- **TNHT-1:24** — old: “Set your will on Heaven (Thiên-Đường) and step swiftly toward it;” → new: “Set your will on Heaven (Thiên-Đường) and make your way toward it step by step;”
- **TNHT-1:25** — old: “Even were the Master an ordinary mortal, it would have to be so; if you teach lofty, strange things to a dull one, how could he understand?” → new: “Even a worldly teacher must do the same; if any one of them is dull and is taught lofty, strange things, how could he understand?”
- **TNHT-1:25** — old: “In righteousness one may entrust a body of a hundred years,” → new: “In righteousness one resolves to entrust a body of a hundred years,”
- **TNHT-1:29** — siglum line: “TR...........” → “TR......” (dots as printed)
- **TNHT-1:29** — old: “The words of Virtue that come from your mouth are the Master's words, infused into your mind so that you may go and transmit the Way;” → new: “The words of Virtue that come from your mouth are the Master's words, imparted to train your mind so that you may go and transmit the Way;”
- **TNHT-1:32** — old: “you must know fear and know how to guard yourselves, and understand clearly that 'Heaven and Earth are impartial' — do not presume upon the 'Great Merciful Father' (Đại-Từ-Phụ) and grow insolent toward his majesty, hear, my children.” → new: “knowing fear, you must know how to guard yourselves, and understand clearly that 'Heaven and Earth are impartial' — do not presume upon the 'Great Merciful Father' (Đại-Từ-Phụ) and grow insolent toward his majesty, hear, my children.”
- **TNHT-1:34** — old: “— Poem granted to Giáo-Tập [the Instructor]” → new: “— Poem granted to Giáo-Thập [the teacher Thập]”
- **TNHT-1:43** — old: “When you perform the rite, join your two hands together, but the left hand must form the 'Tý' seal, the right hand turned palm-up beneath, and the left hand laid on top.” → new: “When you perform the rite, join your two hands together, but the left hand must form the 'Tý' seal, the right hand turned palm-up beneath, and the left hand cupped over it on top.”
- **TNHT-1:44** — old: “From now on (25-2-26), the 13th of the first lunar month of the year Bính-Dần, you must have made for yourself a special ceremonial robe — wide-sleeved, low-collared, like the robe of the Way, but fastened with nine loops and sky-blue in color.” → new: “From now on (25-2-26), the 13th of the first lunar month of the year Bính-Dần, you must have made for yourself a special ceremonial robe — wide-sleeved, low-collared, like the robe of the Way, but with its ties fastened at nine points, and sky-blue in color.”
- **TNHT-1:55** — old: “In establishing this 'Third Universal Amnesty' (Tam-Kỳ Phổ-Độ), the Master alone grants that Spirit be joined with Essence and Breath (Tinh-khí) so as to complete the 'Three Treasures' (Tam Bửu) — the mysterious means to transcend the mortal and enter the holy.” → new: “In establishing this 'Third Universal Amnesty' (Tam-Kỳ Phổ-Độ), the Master alone grants that Spirit be joined with Essence and Breath (Tinh-Khí) so that together they complete the 'Three Treasures' (Tam-Bửu) — the mysterious means to transcend the mortal and enter the holy.”
- **TNHT-1:57** — opening ellipsis added (“... As for the ranks”), as printed
- **TNHT-1:58** — old: “Understand that 'the Spirit dwells in the Eye' (Thần cư tại Nhãn).” → new: “Understand, my child: 'the Spirit dwells in the Eye' (Thần cư tại Nhãn).”
- **TNHT-1:60** — header line “the Immortal Elder, Great Bodhisattva Mahāsattva,” removed (not in the 1928 print)
- **TNHT-1:69** — old: “Taishang, the Primordial Beginning (Thái-Thượng Ngươn-Thỉ), is I;” → new: “Taishang, the Primordial Beginning (Thái-Thượng Nguơn-Thỉ), is I;”
- **TNHT-1:69** — old: “Now am I called Cao Đài.” → new: “And I am also called Cao Đài.”
- **TNHT-1:75** — old: “Why is it called Phổ-độ? What does Phổ-độ mean?” → new: “Why is it called Phổ-Độ? What does Phổ-Độ mean?”
- **TNHT-1:75** — old: “To fulfill the two words Phổ-độ, what must be done?” → new: “To fulfill the two words Phổ-Độ, what must be done?”
- **TNHT-1:75** — old: “Living beings are the whole of humankind, not a chosen portion of people as you wrongly reckon.” → new: “Living beings are the whole of humankind, not a chosen portion of people, as your worldly minds have reckoned.”
- **TNHT-1:75** — old: “To fulfill the two words Phổ-độ, what must be done?” → new: “To fulfill the two words Phổ-Độ, what must be done?”
- **TNHT-1:75** — old: “You must refine yourselves to completion, and within this fifth month return with Trung to go and transmit the Way.” → new: “You, my child, must refine yourself again to completion, and within this fifth month return with Trung to go and transmit the Way.”
- **TNHT-1:76** — old: “Hear, and you must obey.” → new: “Hear and obey.”
- **TNHT-1:79** — header line “the Immortal Elder, Great Bodhisattva Mahāsattva,” removed (not in the 1928 print)
- **TNHT-1:85** — old: “"CỬU THIÊN CẢM ỨNG LÔI THINH PHỔ HOÁ THIÊN TÔN" [the Heavenly Venerable of the Nine Heavens, who Answers Prayer and Transforms All Through the Voice of Thunder]; then draw in addition a talisman, the "KIM QUANG TIÊN" [the Golden-Light Whip], set straight through the middle, so that whoever looks in can all see it.” → new: “"CỬU THIÊN CẢM ỨNG LÔI THINH PHỔ HÓA THIÊN TÔN" [the Heavenly Venerable of the Nine Heavens, who Answers Prayer and Transforms All Through the Voice of Thunder]; then draw in addition a talisman, the "KIM QUANG TIÊN" [the Golden-Light Whip], to hang down right in the middle, so that whoever looks in can all see it.”
- **TNHT-1:91** — old: “Have him stand up above, facing straight toward the throne of the Giáo-Tông, and take nine tấc of red cloth to cover his face.” → new: “Have him climb up and stand on top, facing in straight toward the throne of the Giáo-Tông, and take nine tấc of red cloth to cover his face.”
- **TNHT-1:94** — old: “Cư, when you bring the three sets of Heavenly Vestments and set them up on the three thrones, you must hold the pen with a stick of incense, as every time, so that the Master may seal his power within the three sets of Vestments and the three thrones;” → new: “Cư, when you bring the three sets of Heavenly Vestments and set them up on the three thrones, you must hold the pen with a stick of incense, as every time, so that the Master may seal the spirit (trấn thần) within the three sets of Vestments and the three thrones;”
- **TNHT-1:94** — old: “then have Giảng call out, "Resume your seats" (Phục vị), and the two men climb up and sit.” → new: “then have Giảng call out, "Resume your seats" (Phục-vị), and the two men climb up and sit.”
- **TNHT-1:98** — old: “Coming to the table of the Hộ-Pháp [the Defender of the Dharma], likewise kneel down and make the same vow, with the closing clause as follows:” → new: “Coming to the table of Vi-Hộ-Pháp [the Dharma-Protector], likewise kneel down and make the same vow, with the closing clause as follows:”
- **TNHT-1:111** — old: “Therefore the Master has established one rank of Giáo-Tông, meaning the eldest brother, and three ranks of Đầu-Sư, meaning religious brethren (Giáo-Hữu).” → new: “Therefore the Master has established one rank of Giáo-Tông, meaning the eldest brother of the three ranks of Đầu-Sư — that is, religious brethren (Giáo-Hữu).”
- **TNHT-1:111** — old: “whoever commits an offense the Master expels, that there be no disorder.” → new: “if anyone commits an offense, the Master expels him, that there be no disorder.”

### Substantive verses with no change to the English (print does not change the sense)

- **v4**: *mà đặng thấy* ("to get to see"); *Ta* capitalised; the English already says "I am very glad to see".
- **v17**: *thì phải đợi*, an added particle.
- **v20**: *trổ thêm hoa*, where later editions have *nở*. Both mean "bloom". "puts forth more flowers" already fits *trổ*.
- **v26**: *Phận sự và trách-nhậm*; the English already reads "The duties and charges". Only the commentary changed (crux a).
- **v49**: *Vong phàm, lạy bốn lạy* and *hai lạy của phần người*, which are wording only.
- **v53**: *biết đặng* ("be able to know").
- **v63**: *thì là Bạch-Ngọc-Kinh*, a copula.
- **v65**: *Ấy vậy rán*, which is the same as "So strive".
- **v81**: *Các con vui không?*, which is the same as "Are you glad, my children?"
- **v83**: *để lên trên một cái ghế lớn*; the English already says "then above it place one large chair".
- **v86**: *trước bàn vọng Ngũ-Lôi* and *nhị Đầu-Sư*; "before the altar of the Ngũ-Lôi" and "the two Đầu-Sư" already cover both.
- **v5** (sense): *trước hết của*, which drops a copula, so "the twelve foremost disciples" stands. Only the name spelling HUỜN changed in the English.

**Signature lines:** the brief listed vv. 10, 20, 24 and 34 for the *Giáo-Thập* signature. Only **v34** has an attribution line, in the file and in the print. Verses 10, 20 and 24 have none. They were revised for other print readings (v10 *Thì chấp thủ*), or checked and left unchanged (v20), or revised (v24 *men bước tới*).

---

## Non-substantive verses (task 3)

I compared the 67 changed verses without `reviewTranslation` word by word. After removing hyphenation, capitalisation and punctuation, the remaining differences are spelling or tone-mark variants of the same word: *Noël*, *périsprit*, *có thế* (period spelling for *có thể*), *hằng ngày*, *đều* (= *điều*), *Février*, *ĐẠI* (v40), *chấp* (= *chắp*), *tản* (= *tảng*, "scatter") in v57, *quỉ*, *rán*, *Mâu* (vv. 71–72), *nầy*, *quì*, *dìu-dắc*, *qui*, *hóa*. **None changes the sense, and no English change follows from them**, apart from the two punctuation-driven edits to v9 and v57 noted above.

One point is worth recording without a change: **v95** prints *đặng thầy trục xuất chơn-thần nó ra* in lower case, while the same sentence has *THẦY triệu nó đến*. The agent is plainly the Master: he summons the medium's spirit, then expels it. Unlike v25, there is no human teacher in view. I read this as a compositor's inconsistency and kept "so the Master may expel his True Spirit". This is listed below for the founder.

The bracketed source forms in untouched verses (e.g. v30 *Tà-thần Tinh-quái*, where the print has *Tà-Thần-Tinh-Quái*) keep their earlier hyphenation and case. I updated them only in verses I was already revising (vv. 55, 69, 75, 85, 94). A later pass can harmonise the rest if wanted; the sense is unaffected.

---

## The v69 decision: *Kiêm viết* vs *Kim viết*

- **Print (copy text):** *Kiêm viết Cao-Đài* (兼曰), "also / at the same time called Cao Đài".
- **Later Hội Thánh editions, daotam e-text and CDEB retyping:** *Kim viết Cao-Đài* (今曰), "now called Cao Đài". This is the form usually quoted.
- **Decision:** translate the print: **"And I am also called Cao Đài."** (formerly "Now am I called Cao Đài.")
- **Why:** the 1928 print is the copy text, and the source file adopts *Kiêm* rather than listing it among the print errors it does not adopt. *Kiêm* is a real Hán-Việt word and reads well: the three identities are held together with the name Cao Đài. *Kim* gives a sequence instead: earlier manifestations, then this one. A one-vowel compositor's slip is possible in either direction, so the print cannot be called an error on internal grounds. The commentary gives both readings and their senses. The `vi` field and the English agree, and the received reading is named, so the decision can be audited.
- **If the founder prefers *Kim*:** two changes are needed. In the English, v69 line 4 becomes "Now am I called Cao Đài." In `source-vi-1.json`, *Kiêm* would move to the print-errors-not-adopted list, which needs a source-file edit outside this pass. The commentary already covers both readings.

---

## Commentary changes (beyond those quoted above)

- **v1**: "in the witness (*NOEL 1925*" becomes "in the 1928 print (*NOËL 1925*".
- **v2**: the header note now says the print gives vv. 60 and 79 only two lines, and that the English follows the print.
- **v26**: crux (a) withdrawn. *tứ* is 思 "thought" (Đào Duy Anh, s.v.), and the print agrees with the later editions.
- **v32, v40, v71**: cruxes (b), (c) and (e) marked resolved by the print. (d) *mỗi gặt* is kept as open.
- **v92**: crux (f) restated. The print also has *Xữ*, read as *Xử* under the printer's hook/tilde interchange.
- **v98**: the print hyphenates *Vi-Hộ-Pháp* as one name, so the old reading "slip for *vị Hộ-Pháp*" is withdrawn. The commentary offers Weituo (韋陀, *Vi-Đà*, "Vi Hộ Pháp") as the probable referent. The line itself keeps only the printed name plus "[the Dharma-Protector]".
- **v111**: crux (h) resolved. Without the comma, the Giáo-Tông is "the eldest brother of the three ranks of Đầu-Sư", and *Giáo-Hữu* glosses the relation as "religious brethren". This confirms the literal reading the 2026-07 pass had flagged.
- **v34**: *Giáo-Thập* is read as "the teacher Thập" (title *giáo* + personal name), since v35 addresses someone who teaches children. The earlier "[the Instructor]" rank-gloss is withdrawn.
- **v60, v79**: short notes on the two-line header.
- New notes on **vv. 10, 14, 94**, which were empty before. Rewritten or extended notes on **vv. 5, 16, 23, 24, 25, 29, 43, 44, 55, 58, 69, 75, 85**.

## Glossary changes for review

### Per-translation overlay (`_translation-glossary.json`, 1.0.0 → 2.0.0)

- **Modified:** `divine-signature-header-tnht-woh` (`direct`). The entry used to say "fixed three-line header … rendered identically at eight". It now says three lines at six occurrences and two lines at vv. 60 and 79 as printed, with the missing line not restored. Reason: copy-text change.
- **Modified:** `tnht-collation-witnesses-and-cruxes-tnht-woh` (`direct`). The entry used to describe a single daotam witness with 8 cruxes pending a printed witness. It now names the 1928 print as copy text and gives the status of each crux (b, c, e, h resolved; a, g reinterpreted; d, f open), plus the v69 variant. `appliesTo` gains TNHT-1:25 and TNHT-1:34, and those verses gain the glossaryRef. Reason: copy-text change.
- The overlay `description` sentence on the single-witness framework is updated.
- **Added:** none. **Speculative:** none.

### Central glossary

- No change. None proposed.

---

## Speculative entries requiring sign-off

None.

## Founder items

1. **v69 *Kiêm viết* (print) vs *Kim viết* (received).** The translation follows the print: "And I am also called Cao Đài." Confirm, or rule for *Kim*. The second option also needs a source-file note.
2. **v25 lower-case *thầy phàm tục* = "a worldly teacher".** This reverses the earlier reading "Even were the Master an ordinary mortal". It rests on the print's consistent capitalisation of *THẦY* for God. Confirm.
3. **v95 lower-case *thầy*, kept as "the Master".** Context makes the Master the agent, so this is treated as a compositor's inconsistency. Confirm that it should not be read like v25.
4. **v34 *Giáo-Thập* = "the teacher Thập".** The reading is inferred from v35 and from colonial usage of *giáo* as a schoolteacher's title. Confirm, or give the person if known.
5. **v98 *Vi-Hộ-Pháp*.** The line keeps the printed name. The commentary offers the Weituo identification as probable. Confirm that the identification may stand in commentary.
6. **v60 and v79 two-line headers.** Confirm that the English should follow the print and not restore the Tiên-Ông line from later editions.
7. **Standing item:** the source file's `verificationStatus` notes that the print was read by one reader and that a direct second read on Gallica is pending. Every reading above depends on that reading of the print. vv. 14, 25, 69, 85 and 111 deserve a second look at the page images.
8. Earlier rulings (Third Universal Amnesty; third-person "the Master"; lens routing) are unchanged and remain in force. The 2026-07 flag on v111 *Giáo-Hữu* is now resolved by the print.

## Next step

Reviewer pass on the 26 verses with changed English and the 28 with changed commentary. Then the coordinator writes a new sign-off package, because the existing `chapter-1-signoff-package.md` describes 1.0.0-rc1.
