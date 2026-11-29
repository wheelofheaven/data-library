# Genesis 11 lens: editor report

Lens file: `genesis-woh/lenses/chapter-11.json`, 0.1.0 (draft) → 0.2.0 (editor-review), schema 2.
Editor: claude-opus-5-5 (lens editor), 2026-11-29.
Layer 2 (`genesis-woh/chapter-11.json`), `canon-map.json`, `_lenses.json` and both glossaries are untouched. `decoded` stays `[]` on every passage; the coordinator builds it.
Validator: `python3 scripts/validate_genesis_lenses.py --core-catalog …/core-origin/model/catalog.json --glossary genesis-woh/lenses/decoding-glossary.json` → 2 errors, both from the `_lenses.json` row for chapter 11 (still `draft` / `0.1.0`; the coordinator updates the row). No other chapter-11 error or warning. The three pin warnings belong to chapters 1, 4 and 5.
The writer's generator (`scratchpad/gen11-writer/build_ch11.py`) is no longer authoritative: the JSON was edited with `scratchpad/ed11/edit.py`. The writer's draft is kept at `scratchpad/gen11-writer/chapter-11.draft-0.1.0.json`.

## Method

- Every assertion attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json`, in the French original (`text`) and the project's English (`i18n.en`): 2:49, 2:53, 2:57, 2:66, 2:72, 2:73, 2:74, 2:75, 2:76, 2:78. All ten paragraphs are spoken by Yahweh (dictated, `canon` standing). A script then matched every curly-quoted and guillemet-quoted string in the lens file against the canon (EN and FR) and the layer-2 English of Genesis 1–50; every non-match was checked by hand (layer-2 case differences, scholarly quotations, KJV wording). Two misquotations were found and fixed (see below).
- The KJV wording of Genesis 11:6–8 was checked against the eBible KJV 2006 text; the Brenton Septuagint of Genesis 11 against eBible; Deuteronomy 1:28, Joshua 24:2, Acts 7:4 and Luke 3:36 against the library ASV files; Isaiah 19:18 against `isaiah-woh`.
- Scholarship was checked online where possible (see the verification table): ETCSL 1.8.2.3 (fetched from etcsl.orinst.ox.ac.uk), Kramer 1968 (Crossref), Sefaria API v3 (Megillah 14a, Sanhedrin 69b, Rashi on 11:29), Wikipedia/Wikisource for Enuma Elish VI, Etemenanki, Esagila, Harran, Chaldea and the Samaritan figures. Wikipedia rate-limited the last few look-ups; two items are marked accordingly.
- Core record woh-claim-0017@0.1.0 was read from the origin/main export (`core-origin/model/claims/woh-claim-0017.json`); the catalog version matches the pin.
- Labels follow `.claude/rules/content.md` and the stable chapters 6–9: a plain retelling is `direct`; a retelling that names the actors with the canon's decoding and carries no canon content is `inferred`; a sentence asserting canon content is `framework`; a description of what a text says or omits is `direct`; a pairing the canon does not make is `inferred`.
- Consistency with chapters 6–10: the destruction is decided by the distant planet and the exiles act against it (ch 6–9); at Babel the exiled creators help the builders and "the people of the planet" come and scatter them (2:74–76). Chapter 10 (editor-review) already says "the people of the distant planet scattered the builders"; chapter 11 now uses the same actors. Chapter 9's line that the Messages do not say which creators made the post-Flood promise is repeated, not extended.
- Prose was read back for the AI-idiom patterns (antithesis tic, reader directives, punchy one-liners). "made real" was cut; no other hits.

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`. `coreClaims` unchanged (0017 @ 0.1.0 = catalog).

### One Language and the Rocket (11:1–4)

- **Note p2s1.** "the costliest of fired brick" (garbled) → "the most important buildings were faced with fired brick laid in bitumen". "explains the technique as foreign … as a reader used to building in stone would need it explained" → "explains the technique for readers used to building in stone".
- **Note p2s2.** Etemenanki's name: "House, foundation platform of heaven and earth" → "house of the foundation of heaven and earth" (the usual rendering). The long sentence was split. Enuma Elish VI, Herodotus 1.181, Deut 1:28 verified.
- **Note p3s1.** The full 2:72 quotation was printed twice (Meaning 11:4 and here). The note now points to the Meaning and keeps only "an immense rocket" / « une immense fusée ». Still framework + 0017.
- **Note p3s2.** "show what they had become" (a paraphrase not in the text) → the verbatim "intelligent and scientific but grateful and peaceful".
- **Note p3s3 ("their forgiveness").** Rewritten (writer's item 3). The draft said « leur pardon » "most naturally" refers to the exiles. The French possessive is open: forgiveness *for* the exiles, or forgiveness *granted by* the creators of the planet. The note now gives both and shows that they meet, with 2:78 ("The exiled creators were forgiven…") as the support. Stays `inferred`.
- **Note p3s4 (the builders' name).** Writer's item 4. Kept factual and neutral: the canon's two names with their French (« le peuple d'Israël », « les Juifs »), and Genesis's silence. Two fixes: Israel is first given to Jacob at **32:29** in this translation's (Hebrew) numbering, 32:28 in most English Bibles (the draft gave 32:28 only, which is Jacob's answer "Ya'aqov" in layer 2). "The Messages do not say where the rocket was built" overstated the silence, since they call it "the Tower of Babel"; now "The Messages give the rocket the name of the biblical tower but name no place".

### The Descent and the Scattering (11:5–9)

- **Meaning 11:5.** The second sentence repeated Meaning 11:4 ("the work of the people of Israel, helped by the exiled creators"). Cut. The card is now the plain decoded retelling, relabelled framework → `inferred`, basis canon → synthesis, canon ref and 0017 dropped (house rule: decoded actors, no canon content).
- **Meaning 11:6.** "The Messages quote the verse" → "quote the end of the verse" (2:73 starts at "And now"); "give the reason for alarm" → "add" (2:74 reports the fear and the observation; it does not call the second sentence the reason).
- **Meaning 11:7.** "those who came down were the people of the distant planet, alarmed by the rocket" → "it was the people of the planet, afraid of what they had learned, who came". 2:76 says "They came", not "came down", and 2:74 says "were afraid when they learned of this". Canon refs reordered 2:74, 2:75, 2:76.
- **Meaning 11:8.** The 2:76 quotation is now shortened with the canon's own "(…)" so that its language clause can carry Meaning 11:9 without printing the paragraph twice.
- **Meaning 11:9.** "The Messages explain the confused language by the scattering itself: each of the scientists ended up among people whose language he could not speak" (a paraphrase presented as the canon's explanation) → "The Messages comment on verses 7 and 8 with the scattering itself: the scientists were set down “in countries where none could make himself understood because the language was different”." Framework kept (the canon's comment placed after its quotation of 11:7–8); 0017 binding dropped, because 0017 maps the confusion to "transformed memory", which is not what 2:76 says (core follow-up c).
- **Note p1s1.** "*navlah* reverses the consonants of *nilbenah* (l-b-n, n-b-l)" → "the letters of *navlah* (n-b-l) reverse the root of *nilbenah* (l-b-n)": *nilbenah* itself is n-l-b-n-h.
- **Note p2 (verse 6).** The draft quoted 2:73 and 2:74 in full again (both in Meaning 11:6), as a framework segment. Merged with the following segment into one `direct` segment that points to the Meaning and keeps what the note adds: the KJV clause the English quotation omits, the French that keeps it, and the French of 2:74.
- **Note p2 (2:57 "evil").** "Their earlier definition fits it … that risk made real" → "Read with that sentence, a rocket built to reach the creators' planet was the risk it describes". French of the 2:57 sentence added. Stays `inferred`.
- **Note p2 (2:74 and 2:66).** "the people of the planet learn only now that life on Earth had not been destroyed" overreads the pluperfect ("had noticed", « s'étaient aperçus »). Now the verbatim 2:74 clause, then the two silences (no link to 2:66; no promiser named).
- **Note p3s1 (verses 7–8).** The draft re-quoted 2:75 with misplaced quotation marks, then re-quoted 2:76 in full (both in the Meaning). Replaced by a `direct` description verified against the KJV: the Messages quote 11:7–8 in the King James wording with "Yahweh" for "the LORD", without "Go to" and without "and they left off to build the city"; the comment (2:76) follows at once.
- **Note p3s2.** "The Messages say nothing of anyone's speech being changed" was too broad, since 2:75 quotes "confound their language". Now "The comment in the Messages tells of no change in anyone's speech".
- **Note p3s4 (the singular "continent" and the Flood dating of the breakup). Cut.** It repeated the stable Genesis 1 day-3 note, which already says the dictated Messages "still speak of “the whole continent” at Babel" and labels the Flood dating as the essay's, not the canon's. Chapter 10's editor also no longer carries it. The speculative 0071 dating therefore does not appear in chapter 11 at all.
- **Note p4s2 (Enmerkar).** Verified against ETCSL and tightened. The ETCSL wording is now quoted ("the many-tongued", "in a single language", "change the speech in their mouths", "and so the speech of mankind is truly one"), and Kramer's reading is given its source ("The ‘Babel of Tongues’: A Sumerian Version", JAOS 1968). "Other Sumerologists" was cut: no named source was verified in this pass; the ETCSL translation is the verified counter-reading. "spell" → "incantation" (ETCSL's word).
- **Note p5 (2:78, Sodom and Gomorrah).** Writer's item 6. The framework paragraph quoting 2:78 at length is cut to a one-sentence `direct` pointer: "The Messages take up the sequel, the expedition prepared in Sodom and Gomorrah, in their next paragraph (2:78), which belongs with Genesis 18–19." The forgiveness clause of 2:78 stays in the 11:1–4 note, where it supports the "their forgiveness" reading.

### From Shem to Terah (11:10–26)

- **Meaning 11:18–21. Factual fix.** "Their lives were about half as long as those of their fathers" was true of Peleg (239 against Eber's 464) but not of Reu (239, the same as Peleg). Now "Peleg lived about half as long as his father Eber".
- **Meaning 11:26.** "Abram, whose story begins in the next chapter" contradicted the note (the Terah heading at 11:27 opens the Abraham story). Now "who is called away from Haran in the next chapter".
- **Note p1s2.** "ten generations … ends with a man who has three sons" was loose (the tenth name is Abram; the father of three is the ninth). Now "runs through ten names, here from Shem to Abram, and it closes with a father of three sons, Terah, as chapter 5 closes with Noah".
- **Note p1s3.** The 10:21 discussion is shortened to the point that resolves the difficulty and pointed to Genesis 10, which treats *achi Yefet ha-gadol* in full.
- **Note p2s1.** Eber eponym shortened with a pointer to 10:21. **Misquotation fixed:** the draft's paraphrase of 10:25 in quotation marks ("in whose days…", introduced in an earlier pass of this edit) now quotes layer 2: “for in his days the land was divided”.
- **Note p2s3.** "by about a hundred years" → "by a hundred years" (exactly 100 for Arpachshad to Serug in both versions; Nahor differs and "most" covers it).
- **Note p3s1.** "the shrinking spans would be those of men who no longer received the grant" assumed they had once received it. Now "the shorter lives after the Flood would be those of men who did not receive that grant". Stays `inferred`.

### Terah's Household (11:27–32)

- **Note p2s1.** "The Chaldeans … appear in the records only in the first millennium BCE" → "are a people of the early first millennium BCE, named in Assyrian records from the ninth century". (One cited view, Zadok, finds them a little earlier, at the end of the second millennium; the revised wording does not exclude that.)
- **Note p2s2. Misquotation fixed.** “the city of Nahor” in quotation marks did not match layer 2 ("the city of Nachor"). Now unquoted, with "(Nachor in this translation)".
- **Note p3s1.** Talmud attribution made exact (Rabbi Yitzhak, both tractates). "sets the problem the Abraham story turns on: the promised line passes through a couple without a child" → "sets the problem of the Abraham story: the promise of descendants that follows in chapter 12 is made to a couple without a child".
- **Note p3s3 ("The Messages do not comment on Terah's household or on Abram in this chapter"). Cut.** It repeated the silence marker at the head of the note.

## Label changes

| Unit | Was | Now | Reason |
|---|---|---|---|
| Meaning 11:5 | framework, basis canon, 2:72, 0017 | inferred, basis synthesis, no refs | Canon content removed (duplicate of 11:4); a decoded retelling is inferred. |
| Meaning 11:9 | framework, 0017 | framework, no coreClaim | 0017's "transformed memory" mapping does not describe 2:76. |
| 11:5–9 note p2 (2:73–74 quote) | framework, 0017 | merged into one direct segment | Now describes what the text quotes and omits. |
| 11:5–9 note p3s1 (2:75–76 quote) | framework, 0017 | direct | Now describes the KJV quotation and its omissions. |
| 11:5–9 note p5 (2:78) | framework | direct (pointer) | One-sentence pointer. |
| 11:5–9 note (continent) | direct | cut | Repeat of stable Genesis 1. |
| 11:27–32 note p3s3 | direct | cut | Repeat of the silence marker. |

All other labels were checked and kept. The `inferred` segments are three: "their forgiveness" (2:72 + 2:78), the 2:57 "evil" link at verse 6, and the tree-of-life link for the post-Flood lifespans (2:49 + 2:53). Each is a pairing the canon does not make itself.

## Writer's items resolved

1. **Unverified scholarship.** Verified or cut; see the table.
2. **Claim 0017 against the dictated text.** Labels follow the text. Bindings kept where the segment states the event reading in the canon's terms (Meaning 11:4, 11:6, 11:7, 11:8; 11:1–4 note p3s1 and the Etemenanki exclusion p3s5; 11:5–9 note "two parties"). Bindings dropped at Meaning 11:5 and 11:9. Core follow-ups below.
3. **"Their forgiveness".** Both readings given; inferred; 2:78 support.
4. **"the people of Israel" / "the Jews".** Verbatim in the Meaning where the canon is quoted (11:4, 11:8); the note states the canon's two names with the French and Genesis's silence, with no comment on them.
5. **Repetition of 2:74 / 2:76.** Each canon paragraph is now quoted in full once (2:72 at Meaning 11:4; 2:73–74 at Meaning 11:6; 2:76 split between Meaning 11:8 and 11:9). The notes point to the Meaning.
6. **2:78 segment.** Reduced to a one-sentence pointer.

## Verification table

| Item | Result | Source |
|---|---|---|
| TBWTT 2:49, 2:53, 2:57, 2:66, 2:72–76, 2:78 quotations (EN + FR) | verified verbatim; all speaker Yahweh | `the-book-which-tells-the-truth/chapter-2.json` |
| KJV Gen 11:6–8 ("this they begin to do", "Go to", "and they left off to build the city", "the LORD") | verified | eBible KJV 2006, GEN 11 |
| ETCSL 1.8.2.3 lines 134–155 (opening line, "many-tongued", "single language", "change the speech in their mouths", "truly one") | verified | etcsl.orinst.ox.ac.uk/section1/tr1823.htm |
| Kramer, "The ‘Babel of Tongues’: A Sumerian Version", JAOS 88 (1968) | verified bibliographically | Crossref, DOI 10.2307/597903 |
| Kramer's confusion reading vs ETCSL's future-unity reading | ETCSL wording verified; Kramer's reading from the article title and standard accounts (article text not fetched) | as above |
| Enuma Elish VI: a year of brick-making, Esagila raised high | verified (summary; the library's King 1902 text of tablet VI is fragmentary and lacks the passage) | Wikipedia "Enuma Elish", Tablet 6 |
| Etemenanki beside Esagila; rebuilt under Nabopolassar and Nebuchadnezzar II; Herodotus | verified; Herodotus *Histories* 1.181 is the standard locator | Wikipedia "Etemenanki", "Esagila" |
| LXX Gen 11: Kainan (135 → Kainan 130 → Sala), +100 fathering ages, Nahor 179 (Alex. 79) | verified | Brenton LXX (eBible) |
| SP Gen 11: totals and "and he died"; Terah 145; Nahor 79 | Terah 145 and Nahor 79 verified; totals/"and he died" from the standard description of SP (not re-fetched) | Wikipedia "Genealogies of Genesis" table |
| MT sums: Abram AM 1948, 292 years after the Flood, Noah dies at Abram 58, Shem outlives Abraham, lifespans | recomputed from layer 2 | `genesis-woh/chapter-5,7,9,11,25.json` |
| Luke 3:36 Cainan; Acts 7:4; Joshua 24:2; Deut 1:28 | verified | library `luke`, `acts`, `joshua`, `deuteronomy` (ASV) |
| Israel first given at 32:29 (layer 2) / 32:28 (English) | verified | `genesis-woh/chapter-32.json` |
| Megillah 14a, Sanhedrin 69b (Rabbi Yitzhak: Iscah is Sarah); Rashi on 11:29 | verified | Sefaria API v3 |
| Woolley at Ur, 1922–1934 | 1922 start verified; the 1934 end is standard (twelve seasons) but not re-fetched | Wikipedia "Leonard Woolley" |
| Kaldu | revised; Assyrian attestation from the ninth century verified | Wikipedia "Chaldea" |
| Harran on the Balikh; Sin/Nanna at Harran and Ur | verified | Wikipedia "Harran" |
| Nahor, Serug, Terah compared with place names near Harran | **not verified online** (Wikipedia rate limit); standard in commentaries (e.g. Sarna, JPS Genesis). Sentence is hedged ("have been compared"). Reviewer to confirm or cut. | — |
| Isaiah 19:18 *sefat kena'an* | verified | `isaiah-woh/chapter-19.json` |
| Westermann as the standard treatment | kept (listed in 0017's source references) | core 0017 |

## Founder escalations

1. **The canon's names for the builders.** TBWTT 2:72 "the most intelligent people, the people of Israel" and 2:76 "the Jews" are quoted verbatim in Meaning 11:4 and 11:8. The note states both names with the French and adds only that Genesis names no people here. Confirm that the full 2:72 phrase stays in the Meaning (shortening it would change the canon's wording).
2. **2:78 reduced to a pointer.** The Sodom and Gomorrah sequel is left to the Genesis 18–19 lens. Confirm.
3. **"Their forgiveness" (inferred).** Both readings of « leur pardon » are given. Confirm the label and wording.
4. **No breakup/continent segment in chapter 11.** The point is already made in stable Genesis 1. The open question about the Genesis 1 pointer "(see Genesis 7)" is unchanged.

## Core follow-ups (woh-claim-0017@0.1.0 against the dictated text)

a. **"the Council's intervention" / "the Council's pardon".** TBWTT 2:72–76 name no Council. The actors are "the people of the planet" (2:74), who "came" (2:76). The pardon is « leur pardon », grammatically open; 2:78 reports that "The exiled creators were forgiven".
b. **Motive labelled inferred inside the record.** The dictated text states the motive (2:72: "in order to obtain their forgiveness by showing that men were intelligent and scientific but grateful and peaceful"). Only the contrast "rather than to defy it" and the identity of who forgives are reading.
c. **Memory mapping.** The record reads the confusion of tongues as "administrative dispersal" at the level of "transformed memory". The dictated comment (2:76) gives a concrete account: the scientists taken, scattered "among primitive tribes, in countries where none could make himself understood because the language was different", and the scientific equipment destroyed. The record should include 2:76 in its event reading.
d. **"Eden-lineage survivors".** The dictated text names the builders "the people of Israel" (2:72) and "the Jews" (2:76). The record should cite the wording or say why it paraphrases.
e. **Locator.** "Chapters 2-3" → TBWTT 2:71–2:76 (2:78 for the outcome, which the record places under 0008).
f. **2:74.** The planet's fear and its observation that "life had not been destroyed" are not in the record.

## Layer-2 errata (for the translation track; not fixed here)

- None found that affect this chapter's lens. Note for consistency only: layer 2 spells Shelach, Nachor, Milkah, Yiskah and Kasdim; the Meaning uses the conventional English forms (Shelah, Nahor, Milcah, Iscah, Chaldeans), as chapter 10 does.

## Notes for the reviewer

- The `_lenses.json` row for chapter 11 still reads draft / 0.1.0; the two validator errors disappear when the coordinator updates it.
- Canon-map 11:1–5 is `comments`, but the lens passages split at 11:4/11:5 (11:5 sits in the `quotes` passage). The validator accepts this; the coordinator may want the map range to match (11:1–4) at the next map revision.
- Stable chapter 8's reviewer note reads 2:74 as the planet "only then" noticing that life survived; the pluperfect (« s'étaient aperçus ») does not say when. Chapter 11 now quotes the clause and does not date the noticing. No change to chapter 8 is proposed, since its lens text does not carry the reading.
