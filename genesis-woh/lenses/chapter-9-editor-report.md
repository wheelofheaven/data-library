# Genesis 9 lens: editor report

Lens file: `genesis-woh/lenses/chapter-9.json`, 0.1.0 (draft) → 0.2.0 (editor-review), schema 2.
Editor: claude-opus-5-5 (lens editor), 2026-11-28.
Layer 2 (`genesis-woh/chapter-9.json`), `canon-map.json` and both glossaries are untouched. `decoded` stays `[]` on every passage; the coordinator builds it.
Validator: `python3 scripts/validate_genesis_lenses.py --core-catalog …/core-origin/model/catalog.json --glossary genesis-woh/lenses/decoding-glossary.json` → 0 errors. No chapter-9 warnings (the three remaining pin warnings belong to chapters 1, 4 and 5). Unit tests pass (57).
The writer's generator (`g9build/build.py`) is no longer authoritative: the JSON was edited directly. The writer's draft is kept at `scratchpad/g9ed/chapter-9.draft-0.1.0.json`.

## Method

- Every assertion attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json`, in the French original and the project's English text: 2:25, 2:27, 2:49, 2:53, 2:57, 2:58, 2:62, 2:64, 2:65, 2:66, 2:67, 2:68. Every quotation in curly quotes matches the project's English text word for word; every French quotation matches the French.
- LWTE 1:69 was checked in `lets-welcome-the-extraterrestrials/chapter-1.json` (English and French).
- Every layer-2 quotation was matched against `genesis-woh/chapter-9.json` and the cross-referenced verses (1:20, 1:28–30, 4:2, 4:9–11, 5:32, 6:10, 6:18, 8:17, 8:21, 10:6, 10:15–19, 11:10–13, 17:11, 24:27, 25:7, 27:3, 48:22). Hebrew claims were checked against the pointed text.
- Rabbinic, targumic and medieval sources were checked on Sefaria: Genesis Rabbah 36:3, 36:7, 36:8; Sanhedrin 56a, 56b, 57a, 57b, 59a, 70a; Ramban on 9:12; Onkelos on 9:27; Rashi on 9:24; Leviticus 17:11–14, 18:6–19; Deuteronomy 12:23; Exodus 31:13. Acts 15:20 and 15:29 were checked in `acts/chapter-15.json`. Goldenberg and Haynes were checked bibliographically (Open Library, Crossref).
- Core records were read from the origin/main export (`core-origin/model`). The pins were moved after reading what changed (see "Core pins").
- Labels follow `.claude/rules/content.md` and the stable chapters 4–5. A plain retelling of the verse is `direct`. A retelling that names the actors with the canon's decoding ("the Sky People", "the creators") is `inferred`, as in chapter 4. A sentence that asserts canon content is `framework`. A pairing of verse and canon paragraph that the canon does not make is `inferred`.
- Lessons from the chapter 4–5 reviewers were applied: verbatim quotations in English and French; "the project's English text"; the Meaning keeps the verse's own point; silence markers where the Messages do not comment; exact scholarship.
- Naming: "those who came from the sky" at the first mention (9:1), then "the Sky People"; YHWH → "the creators" (9:26, "the creators, the Sky People of Shem"). There is no "Elohim" in the Meaning. The Messages' own word "the creators" appears in reported canon content (9:1, 9:7, 9:11).

## Core pins

| Record | Was | Now | What changed | Bound segments re-checked |
|---|---|---|---|---|
| woh-claim-0001 | 0.2.0 | 0.2.2 | A new exclusion and source reference: Raël's LWTE 1:14–15 remark about an earlier creation is his opinion, not canon. Statement and includes unchanged. | 9:1–7 note p3s3 (the image of Genesis 1, TBWTT 2:25, 2:27) and Meaning 9:6 (new binding, see below). Both concern the design of humanity, which is in scope. Neither touches the LWTE exclusion. |
| woh-claim-0010 | 0.1.0 | 0.2.0 | Retitled "The Flood as a contested decision". The canonical layer is now the home-world decision to destroy (TBWTT 2:55–58), the exiles' circumvention (2:58, 2:62) and the post-event reversal and re-implantation (2:66–68). New exclusions: the reset is not the content of the decision; the post-flood promise (Gen 8:21–22, 9:8–17; TBWTT 2:66) is not to be read "as an oath that bound the original decision". The textual layer now says that Genesis 6–9 puts destruction and rescue under one authority. | Meaning 9:11 (the promise, 2:66): in scope. Covenant note p1s2 (2:65–66): in scope. Covenant note p2s1 (2:58, decision against rescue): the core of the record. 9:1–7 note p1s2 (2:64, post-landing monitoring and release): 2:64 is in the record's source locator, as re-implantation aftermath. Covenant note p2s2 now states the new exclusion in the record's own terms ("they do not present it as an oath that bound the earlier decision to destroy"). The binding was **dropped** from Meaning 9:1, whose content (the request to work, multiply and show gratitude) is not the 0010 proposition; it keeps canon ref 2:64. |
| woh-claim-0009 | 0.1.1 | 0.1.1 | Unchanged | 9:1–7 note p3s2 (*asah* singular in form): in scope (philological layer). |

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`.
- `lens.coreClaims`: 0001 → 0.2.2, 0010 → 0.2.0 (0009 unchanged).
- `_lenses.json`: only row 9 was changed (editor-review / 0.2.0). The file was re-read immediately before writing; rows 6–8 were left as found (all three read editor-review / 0.2.0 at that moment).

### The blessing and the new rules (9:1–7)

- **Meaning 9:1.** The paraphrase of TBWTT 2:64 ("to show their gratitude to the benefactors…") is now the verbatim quotation: “to work and to multiply, showing their gratitude to their benefactors, who had created them and saved them from destruction”. `coreClaim` 0010 dropped (see Core pins); framework kept on canon ref 2:64.
- **Meaning 9:2–3, 9:4.** inferred → direct (plain retellings; see Label changes).
- **Meaning 9:6.** inferred → framework, bound to 0001, basis synthesis, canon refs 2:25 and 2:27 kept. See escalation 3.
- **Meaning 9:7. Factual fix.** The draft read "teem on the earth and fill it". Verse 7 has no "fill": *peru u-revu shirtsu va-arets u-revu vah*, "be fruitful and multiply, teem upon the land, and multiply in it". Now "be fruitful and multiply, teem on the earth and multiply in it". "Repeated and made stronger" → "given again, with a new word". "In the Messages this is the creators' request" identified the verse with the paragraph inside the Meaning; it now reads "In the Messages the creators' charge to the survivors is likewise “to work and to multiply”", and note p1s4 keeps the pairing labelled inferred.
- **Note p1s1.** "Verse 7 closes the section with the same charge" was inexact (no "fill"). It now says verse 7 gives the charge again without "fill" and adds *shirtsu*. Added 8:17 (*ve-shartsu ba-arets*, the animals leaving the ark) beside 1:20; verified in layer 2.
- **Note p2s2.** "Verse 3 reverses the food grant of 1:29–30" → "widens". The verse adds meat to the plants; it does not withdraw the plants ("as the green plants, I have given you everything").
- **Note p2s4 (Noahide laws).** Verified unchanged. Sanhedrin 56a: the baraita of seven. Sanhedrin 56b–57a: the school of Menashe's list, with 9:6 the source for bloodshed and 9:4 for the limb from a living animal (57a).
- **Note p2s5 (LWTE 1:69).** Kept as author opinion (see escalation 4). Trimmed: "This is the author's opinion, cited as such, not canon" → "It is cited here as the author's opinion". The French of the quoted sentence was added. The ref carries `"standing": "author-opinion"` and the segment is `direct` (a statement about what the book says). Nothing framework rests on it.

### The covenant and the bow (9:8–17)

- **Note p1s1.** The draft said the covenant "is set up here with the verb *heqim*" as though the verb were new. 6:18 already has *va-haqimoti et-beriti*. It now says the covenant was announced in 6:18 with *heqim* and is set up here with the same verb (9:9, 9:11, 9:17). "Genesis gives the promise that the waters will not return twice" (misplaced "twice") → "Genesis states the promise twice: first … then …".
- **Note p1s4.** "the 'evil' of the authorities" → "what the authorities of the distant planet called evil". The French of the 2:57 sentence was added.
- **Note p2s2.** Rewritten in the terms of 0010@0.2.0: "Genesis gives the destruction, the rescue and the covenant to one and the same deity. The Messages do not say which of the creators made the promise, and they do not present it as an oath that bound the earlier decision to destroy." The draft's "binding the earlier decision" was unclear about what was bound.
- **Note p2s3–p2s4 (ETTMTTP 2:23 and its pairing note). Cut** (coordinator ruling; the canon map places 2:23 at 8:15–19 only). Founder item 2.
- Ramban segment verified against Chavel's translation: the inverted bow is reported from "commentators" (Chavel's note identifies Chizkuni), and Ramban's own view is the natural rainbow made a sign. Unchanged.

### Noah's sons, the vineyard and the curse of Canaan (9:18–27)

- **Note p2 (TBWTT 2:62 "a couple of each human race"; 2:68 "each human race was placed back"), both segments. Cut** (coordinator ruling: the race wording must not stand beside the curse passage). The 9:18–19 Meaning and note p1s2 stay with the verse's own point. Founder item 1.
- **Meaning 9:18–19.** inferred → direct.
- **Meaning 9:24–25.** "the Sky People say nothing in this scene" → "the Sky People do not speak in this scene" (accurate: no *elohim* or YHWH in 9:20–25).
- **Note (vineyard) s1.** "The rabbis heard … (Genesis Rabbah 36:3)" → "Genesis Rabbah (36:3) hears…". The verified reading is *nitchallel ve-na'asah chullin*. The Talmud sentence is now exact: in Sanhedrin 70a (Rabbi Zakkai, via Rav Chisda and Rav Ukva) the Holy One asks Noah why he did not learn from Adam, whose banishment was caused by wine; the Gemara ties this to the view that the tree was a vine.
- **Note (curse) s1.** Rabbi Nehemiah's answer made exact: "Canaan saw it and told Ham" (GR 36:7 « כנען ראה והגיד לחם »). The draft's "Many commentators read the verses as giving a family origin to Israel's later rule over the Canaanites" was **cut**. It is unattributed, and I did not verify a named commentator's wording.
- **Note (curse) s2 (reception).** The measured treatment was kept: Noah speaks the curse, it names Canaan, and the racial reading is a later misuse. The one-line summaries of Goldenberg's and Haynes's arguments were replaced by a neutral pointer ("The history of that reading is studied by … and, for the United States, by …"). Haynes's full title was added: *Noah's Curse: The Biblical Justification of American Slavery*. Both titles were verified bibliographically.
- **Note (Shem) s1.** "The first time Genesis names the deity by a human ancestor" was verified mechanically and reworded to what was checked. No construct *elohei* + a person's name occurs in Genesis 1:1–9:25; the next instances are 24:12, 24:27, 24:42, 24:48 and 26:24. It now reads "the first verse of Genesis to name the deity as the Elohim of a particular person", with 24:27 as the parallel, since it repeats the blessing formula *baruch YHWH elohei …*. The draft's 26:24 is the first "Elohim of Avraham" without "my master".
- **Note (Japheth) s2.** The quotation is now verbatim layer 2: “May the Elohim enlarge Yapheth”. The Genesis Rabbah 36:8 attribution is made exact: Reish Lakish refers the clause to descendants of Japheth, and Bar Kappara to the Torah spoken in Greek in the tents of Shem. The draft said only "refers it to descendants of Japheth". Onkelos verified: *ve-yashrei shekhinteih be-mashkenei de-Shem*.

### The death of Noah (9:28–29)

No change. Figures verified: 600 + 350 = 950; Shem 100 + 500 = 600 (11:10–11); Arpachshad 35 + 403 = 438 (11:12–13); Abraham 175 (25:7). The tree-of-life segment (inferred, 2:49, 2:53) matches the stable 5:25–32 note p1s2.

## Label changes

| Unit | Old | New | Reason |
|---|---|---|---|
| Meaning 9:2–3 | inferred | direct | Plain retelling; no decoded actor; no reading beyond the verse ("widened to meat" is what 9:3 says against 1:29–30) |
| Meaning 9:4 | inferred | direct | Plain retelling |
| Meaning 9:6 | inferred (synthesis, canon refs) | framework (synthesis, canon 2:25, 2:27, 0001) | "As people like themselves" asserts the canon premise (TBWTT 2:25 « un homme comme nous »). The founder ruled the same wording framework at 5:1 (form 4, 2026-11-28), consistent with 1:26–27 |
| Meaning 9:18–19 | inferred | direct | Plain retelling; "rocket" is the glossary swap in force for 6:14–9:18 |
| Meaning 9:1 | framework + 0010 | framework (canon 2:64 only) | 0010@0.2.0 does not cover the request to work and multiply |
| Covenant note p2s3 | framework (ETTMTTP 2:23) | removed | Coordinator ruling |
| Covenant note p2s4 | inferred | removed | Pairing note for the cut segment |
| Vineyard note p2s1 | framework (2:62, 2:68, 0010) | removed | Coordinator ruling |
| Vineyard note p2s2 | inferred | removed | Pairing note for the cut segment |

**The ten inferred Meaning units of the draft, one by one:**

| Unit | Verdict |
|---|---|
| 9:2–3 | Over-labelled; now direct |
| 9:4 | Over-labelled; now direct |
| 9:5 | Inferred kept: "the Sky People would demand a reckoning" decodes the speaker |
| 9:6 | Under-labelled; now framework (above) |
| 9:8–10 | Inferred kept: the Sky People as speakers, and the rocket (canon refs 2:58, 2:66 as context) |
| 9:12–13 | Inferred kept: the Sky People set the bow. A reasonable reading under the glossary's naming. The bow itself is not decoded |
| 9:14–15 | Inferred kept (same reason) |
| 9:16–17 | Inferred kept (same reason) |
| 9:18–19 | Over-labelled; now direct |
| 9:26–27 | Inferred kept: "the creators, the Sky People of Shem". It takes "he" in "may he dwell" as Japheth, which is the plain reading; note s2 gives Onkelos's alternative |

After the edit, the chapter has 17 Meaning units (4 framework, 7 direct, 6 inferred) and 37 note segments (29 direct, 5 framework, 3 inferred). There are no speculative segments. Density sits between chapter 5 (13 units, 35 segments, about 1,835 words of notes) and chapter 4 (17 units, 45 segments, about 2,480 words); chapter 9 has about 1,980 words.

## Writer's items and coordinator rulings resolved

1. **TBWTT 2:62 / 2:68 race wording at 9:18–19:** cut (ruling). 0010 stays bound elsewhere in the chapter.
2. **ETTMTTP 2:23 beside the covenant:** cut (ruling).
3. **Chapter 1's 1:27 race clause:** not an inconsistency (founder ruling to keep it at 1:27 with a context segment). Ignored, as instructed.
4. **Curse of Ham:** measured treatment kept; bibliographic lines kept; argument summaries reduced to a neutral pointer; no sermon added.
5. **2:68 quoted mid-sentence in lower case:** moot after the cut. The remaining mid-sentence quotations ("to work and to multiply…", "promised never to try…", "had understood that it was normal", "there is no ethereal soul…") follow the chapter 4–5 convention: lower case inside the sentence, and the closing stop outside the quotation mark unless the quoted sentence is complete.
6. **Unverified items:**
   - Leviticus 17:11–14, Deuteronomy 12:23, Leviticus 18:6–19 and Exodus 31:13 are verified (Sefaria); Acts 15:20, 29 is verified (data-library).
   - "First time Genesis names the deity by a human ancestor" is verified and reworded.
   - "Many commentators" is cut.
7. **LWTE 1:69:** kept, labelled author opinion (escalation 4).

## Verification table

| Item | Status | Basis |
|---|---|---|
| TBWTT 2:25, 2:27, 2:57, 2:58, 2:64, 2:65, 2:66 quotations, English and French | verified | `the-book-which-tells-the-truth/chapter-2.json`, word for word |
| TBWTT 2:49, 2:53 fragments (death of Noah note) | verified | Same |
| LWTE 1:69 quotation and French; quotes Gen 9:4–5 and Lev 17:11 | verified | `lets-welcome-the-extraterrestrials/chapter-1.json` |
| 9:1 = first four words of 1:28's blessing; *kivshuha*, *redu* absent | verified | Layer-2 Hebrew |
| 9:7 *shirtsu*; no "fill"; *shrts* in 1:20 and 8:17 | verified | Layer-2 Hebrew |
| *mora'akhem ve-chittekhem* (9:2); *ke-yereq esev* (9:3); *be-nafsho damo* (9:4) | verified | Layer-2 Hebrew |
| *darash* ×3 in 9:5; *mi-yad ish achiv* | verified | Layer-2 Hebrew |
| 9:6 chiasm; *asah* singular in form | verified | Layer-2 Hebrew |
| *heqim* in 6:18, 9:9, 9:11, 9:17 | verified | Layer-2 Hebrew |
| *ot* in 9:12, 17:11, Exod 31:13; *qeshet* in 27:3, 48:22; *qashti* 9:13; "I will see it — to remember" 9:16 | verified | Layer 2; Sefaria (Exodus) |
| Lev 17:11, 14; Deut 12:23; Lev 18:6–19 | verified | Sefaria (JPS; MAM Hebrew) |
| Acts 15:20, 29 "from blood" | verified | `acts/chapter-15.json` (KJV) |
| Sanhedrin 56a baraita of seven | verified | Sefaria (William Davidson) |
| School of Menashe: 9:6 bloodshed, 9:4 limb from the living (56b–57a) | verified | Sefaria, Sanhedrin 56b, 57a |
| Ramban on 9:12: inverted bow reported from commentators; natural rainbow; *kashti* already existed | verified | Sefaria (Chavel translation) |
| Genesis Rabbah 36:3 *nitchallel ve-na'asah chullin* | verified | Sefaria |
| Sanhedrin 70a: Rav and Shmuel (castrated / sodomized); Noah should have learned from Adam; the vine view | verified | Sefaria |
| Genesis Rabbah 36:7: *beno ha-pasul*; R. Yehuda (no curse where blessing), R. Nehemiah (Canaan saw and told Ham) | verified | Sefaria |
| Genesis Rabbah 36:8: Reish Lakish (Japheth's descendants), Bar Kappara (Greek) | verified | Sefaria |
| Onkelos 9:27 *ve-yashrei shekhinteih be-mashkenei de-Shem* | verified | Sefaria |
| *eved avadim* as a superlative | editor's knowledge | Standard grammar (GKC §133i) |
| Ham second in 5:32, 6:10, 9:18 | verified | Layer 2 |
| Canaan fourth son (10:6); Sidon to Gaza (10:15–19) | verified | Layer 2 |
| First construct *elohei* + person at 9:26; next 24:12, 24:27, 24:42, 24:48, 26:24 | verified | Script over layer-2 Hebrew, Gen 1–26 |
| 24:27 "Blessed be YHWH, the Elohim of my master Avraham" | verified | Layer 2 |
| Goldenberg, *The Curse of Ham: Race and Slavery in Early Judaism, Christianity, and Islam*, Princeton UP 2003 | verified | Open Library |
| Haynes, *Noah's Curse: The Biblical Justification of American Slavery*, Oxford UP 2002 | verified | Crossref, Open Library |
| Noah 600/350/950; Shem 600; Arpachshad 438; Abraham 175 | verified | Layer 2 (7:6, 9:28–29, 11:10–13, 25:7) |

## Founder escalations

### 1. TBWTT 2:62 / 2:68 cut from chapter 9 (coordinator ruling)

**Effect:** The Meaning at 9:19 now says, with the verse, that the whole earth was peopled from Noah's three sons. Nothing in chapter 9 says that the Messages put "a couple of each human race" in the rocket.

**Options:**

- **A.** Keep the cut, as ruled. The canon map attaches 2:68 to 10:1–31 (alludes), so the founder can decide at the chapter 10 lens whether the point appears there.
- **B.** Add a race-free sentence to the 9:18–27 note, such as "In the Messages Noah's family was not alone in the rocket (2:62)". This paraphrases a paragraph whose own words are the race wording.

**Recommendation:** A.

### 2. ETTMTTP 2:23 cut from chapter 9 (coordinator ruling)

**Recommendation:** Confirm. The covenant note keeps the canon promise (2:66) and the two-hands account (2:58).

### 3. Meaning 9:6 relabelled framework, bound to 0001

**Issue:** "because the Sky People made humans in their own image, as people like themselves" asserts the canon premise. It is the same wording that the founder ruled framework at 5:1.

**Recommendation:** Confirm framework (basis synthesis, canon 2:25, 2:27, 0001). The alternative is to drop "as people like themselves" and keep the unit inferred.

### 4. LWTE 1:69 kept as author opinion (9:1–7 note p2s5)

**Issue:** Raël reads *nefesh* in 9:4–5 as the genetic code. It is the only place in the corpus that speaks to these verses. It is labelled author opinion, the segment is `direct`, and it grounds nothing.

**Options:**

- **A.** Keep.
- **B.** Cut, if the founder prefers the lens to carry no LWTE at all.

**Recommendation:** A.

### 5. Curse of Ham reception paragraph

The final text is given in full for confirmation (9:18–27 note, curse s2). One optional addition was considered and not made: Genesis Rabbah 36:7 itself already contains a darkening motif ("Ham emerged darkened", R. Hiyya bar Abba; R. Huna on Canaan "ugly and darkened"). Adding it would make "later readers" more exact. It would also lengthen a paragraph that the ruling asked to keep measured.

**Recommendation:** Leave as is.

No speculative entries. Nothing requires speculative sign-off.

## Layer-2 errata (for the translation track; not fixed here)

All in `genesis-woh/chapter-9.json` `notes.official` unless stated.

1. **9:13 note:** "(cf. 5:5's *darosh-edrosh* logic)" should read **9:5**. Genesis 5:5 is Adam's death notice.
2. **9:6, he/they:** the note glosses the grounding clause as "for in the image of the Elohim, *he* made the human", while the translation reads "*they* made the human". One of the two should change. The project convention (plural Elohim, as in the translation) suggests the note.
3. **9:19 note, root:** it derives *naftsah* from פוץ *puts* and calls it "the same root" as the Babel dispersal (11:8–9). The form נָפְצָה is a Qal of נפץ *nafats* ("be scattered"); 11:8–9 has *vayyafets*, a form of פוץ. The lexicons treat נפץ here either as a separate root or as a by-form of פוץ (editor's knowledge; not checked against BDB or HALOT). The note should say "related to" or "a by-form of", not "from פוץ".
4. **9:29 note:** "19 years longer than Adam (930)": 950 − 930 = **20**.
5. **9:22 note:** it calls castration "a minority reading (also in Sanhedrin 70a)". In Sanhedrin 70a Rav and Shmuel disagree, and the Gemara then concludes that all agree Ham castrated Noah and some add the other act. "Minority" misstates the passage.
6. **9:24 note:** "listing Noah's sons as Shem, Ham, Yapheth (vv. 18, 19, 23)". Verse 19 names no one, and verse 23 names only Shem and Yapheth. The full list is in 5:32, 6:10, 9:18 (and 7:13, 10:1).
7. **Spelling:** chapter 9 has "Yapheth" (9:18, 9:23, 9:27); 5:32 and 6:10 have "Yafet". One spelling should be chosen.
8. **9:25 note, register:** its closing sentences ("the Torah's first attempt to give a divinely-sanctioned origin story to its conflicts with neighbors"; "WoH commentary will not minimize …") editorialise more than the apparatus rule allows. This is offered as a register note, not a factual erratum.

## Notes for the reviewer

- The covenant note (p1s2, p2s1) and the 9:1–7 note (p1s2) quote TBWTT 2:58, 2:64 and 2:66. Their wording should be checked against the chapter 8 lens (8:15–22), which uses the same paragraphs and is being edited in parallel.
- The `basedOn.layer2Digest` was not changed; the validator reports no digest mismatch.
