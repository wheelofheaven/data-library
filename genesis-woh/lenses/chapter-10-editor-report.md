# Genesis 10 lens: editor report

Lens file: `genesis-woh/lenses/chapter-10.json`, 0.1.0 (draft) → 0.2.0 (editor-review), schema 2.
Editor: claude-opus-5-5 (lens editor), 2026-11-29.
Layer 2 (`genesis-woh/chapter-10.json`), `canon-map.json` and both glossaries are untouched. `decoded` stays `[]` on every passage; the coordinator builds it.
Validator: `python3 scripts/validate_genesis_lenses.py --core-catalog …/core-origin/model/catalog.json --glossary genesis-woh/lenses/decoding-glossary.json` → 0 errors. No chapter-10 warnings (the three remaining pin warnings belong to chapters 1, 4 and 5).
The writer's generator (`g10w/build.py`) is not authoritative: the JSON was edited directly by a checked script (`scratchpad/g10e/edit.py`, every change asserts the old text). The writer's draft is kept at `scratchpad/g10e/chapter-10.draft-0.1.0.json`.

## Method

- Every assertion attributed to *The Book Which Tells the Truth* (TBWTT) was re-derived from `the-book-which-tells-the-truth/chapter-2.json` and `chapter-3.json`, in the French original and the project's English text: 2:14, 2:55, 2:66, 2:67, 2:68, 2:69, 2:70, 2:72, 2:74, 2:76, 3:251. Every quotation in curly quotes matches the project's English text word for word; every French quotation matches the French.
- Every layer-2 quotation was matched against `genesis-woh/chapter-10.json` (and 6:4, 11:4, 11:8–9).
- Rabbinic sources were checked on Sefaria (the writer's fetches in `g10w/sef/`, re-read): Eruvin 53a, Rashi on 10:9, 10:21, 10:25, Seder Olam Rabbah 1, Genesis Rabbah 37:2, Onkelos 10:11, Micah 5:5, Psalm 55:10, Amos 9:7, 1 Chronicles 1:7. Josephus was checked in Whiston's translation on Perseus. English Bible readings of 10:10 were checked on Bible Gateway (RSV, NRSV, NRSVue). 1 Chronicles 1:6–7, Micah 5:5, Ezekiel 27:13, Jeremiah 47:4 and 51:27 were checked in the library's own files. The seventy sons of Athirat were checked in `baal-cycle-woh/chapter-2.json`.
- Core record 0010 was read from the origin/main export (`core-origin/model/claims/woh-claim-0010.json`, 0.2.0).
- Labels follow `.claude/rules/content.md` and the stable chapters 6–9: a plain retelling is `direct`; a retelling that names the actors with the canon's decoding ("the creators") is `inferred`; a sentence that asserts canon content is `framework`; a pairing the canon does not make is `inferred`.
- Naming: Genesis 10 has no *Elohim*. YHWH (10:9, twice) is "the creators" in the Meaning. No "Elohim", "YHWH" or "Yahweh" in any Meaning unit.
- Coordinator rulings applied: the TBWTT 2:68 race wording stays out of the Meaning and the notes; claim 0076 / TBWTT 2:43 does not appear; the Flood-dating of the breakup is not repeated.

## Consistency checks

- **Chapter 9 (stable).** Noah's sons are Shem, Ham and Japheth in both; the 9:18–19 Meaning ("From these three, the verse says, the whole earth was peopled") leads straight into 10:1. The chapter 9 note's pointer "Canaan is Ham's fourth son (10:6) … from Sidon to Gaza (10:15–19)" matches the chapter 10 Meaning. The chapter 9 Meaning uses English name forms (Japheth); chapter 10 does the same.
- **Chapter 11 (draft, read only).**
  - The chapter 11 note on 11:10 says the Wheel of Heaven translation has Shem as "the elder brother of Japheth". The writer's Meaning 10:21 said "the Hebrew leaves open which of the two was the elder", against layer 2. M 10:21 now follows layer 2; the ambiguity stays in the note, where both chapters agree.
  - Chapter 11 spells the Septuagint generation "Kainan"; chapter 10 now does the same (was "Cainan").
  - Chapter 11 assigns the Babel story to the non-Priestly material; the chapter 10 source note now says so in the same terms.
  - Chapter 11 carries the Messages' "over the whole continent" (2:76) as a direct segment with the pointer to the Genesis 1 dating. Chapter 10 no longer repeats it at Peleg.
  - Both chapters quote the builders as "the people of Israel" (2:72). The chapter 11 founder item on that wording applies to the Ham note here as well.

## Changes made

### Metadata

- `lens.version` 0.1.0 → 0.2.0; `lens.status` draft → editor-review; "claude-opus-5-5 (lens editor)" added to `modelDrafts`.
- `lens.coreClaims` unchanged: `woh-claim-0010` 0.2.0, which matches the catalog.
- `_lenses.json`: only row 10 was changed (editor-review / 0.2.0), by a text replacement inside that row. The file was re-read immediately before writing; row 11 read draft / 0.1.0 and was left as found.

### The Sons of Noah and the Line of Japheth (10:1–5)

- **N p1s2.** "so that Shem's line stands next to…" (a claim about the author's purpose) → "which places Shem's line next to…".
- **N p1s3.** "Cainan" → "Kainan" (chapter 11 consistency).
- **N p3s2.** "an older, non-Priestly strand": the relative age of the non-Priestly material is disputed, so "older" is dropped. "with the Babel story following" → "to which the Babel story is also assigned". "its tongue" is now layer 2's "each by his tongue".
- **N p3s3 (inferred, kept).** "When the creators scattered the scientists" was imprecise: in 2:74–76 "they came" are the people of the distant planet, and 2:76 speaks of those "who had the most scientific knowledge". Now "When the people of the distant planet scattered the builders who had the most scientific knowledge…". "does not need one original language either" → "does not assume one original language". The inference (different languages were already spoken when the builders were scattered) is what 2:76 says of the countries they were sent to, so a careful reader grants it.

### The Line of Ham and Nimrod (10:6–20)

- **M 10:11–12.** The sentence "The Hebrew can also be read with Nimrod as the one who went out" was apparatus; it is in the note. The Meaning now follows layer 2 ("Asshur went out").
- **N p2s3.** "some translations repoint" now names them: the RSV and the NRSV read *kullanah*, "all of them"; the NRSV Updated Edition returns to Calneh (all three checked).
- **N p2s4.** "Micah 5:5 supports the second reading" was an assessment presented as fact. Now "The literal translation follows the first reading; Micah 5:5, which sets 'the land of Nimrod' beside Assyria, is often cited for the second."
- **N p3s2 (framework) and p3s3 (speculative) cut.** See "The writer's beyond-canon items". The direct p3s1 (the Messages do not name Nimrod; the tower builders of 2:72; no decoding of Nimrod) stays.
- **N p4s2.** "The verb 'spread out' (*nafotsu*)" → "The verb 'were scattered'", the layer-2 wording, which also shows the link to 11:4, 11:8–9 that the segment draws.

### The Line of Shem (10:21–31)

- **M 10:21.** Now follows layer 2: "the elder brother of Japheth". The ambiguity was apparatus in the Meaning and contradicted the literal translation.
- **M 10:25.** "the earth was divided" → "the land was divided" (layer 2, and the neutral sense the note discusses).
- **M 10:26–29.** "names that belong to southern Arabia" → "many of them names of southern Arabia". Ophir, Havilah and several others are not securely located.
- **N p1s3.** Added "the literal translation has 'the elder brother of Yapheth'".
- **N p3s2.** "The oldest reading is the dispersion of Babel" (unverifiable priority claim) → "The rabbinic reading is…". The prophecy saying is attributed as Seder Olam has it: "Rabbi Yosei says there that Eber named his son by prophecy".
- **N p3s3 (direct).** "Some modern readers, among them young-earth creationists and ancient-astronaut writers" → "among them some young-earth creationists". Not all young-earth creationists hold the continental reading, and I could not verify the ancient-astronaut attribution. "Neither the Hebrew usage nor the chapter supports this" now gives the reason: "elsewhere *p-l-g* divides water into channels or divides speech".
- **N p3s4 (speculative) cut.** See below.

### The Nations After the Flood (10:32)

- **M 10:32 (framework, 0010).** "from them, the verse says, the nations spread out over the earth" → "from them the nations separated and spread over the earth" (layer 2 "were separated", French « ont essaimé »). The rest is unchanged.
- **N p1s1.** "chapter 11 tells how the separation came about at Babel" read the two chapters as cause and effect, which the source note on 10:5 contradicts. Now "chapter 11 then tells the scattering at Babel".
- **N p1s3 (framework, 0010).** "the Messages draw the lesson of the Flood, 'Man's goal is scientific progress'" was inexact: in TBWTT that sentence answers the quotation of Genesis 8:21 (2:67). Now "Just before the quotation the Messages comment on Genesis 8:21 ('the imagination of man's heart is evil'): 'Man's goal is scientific progress'". The animal clause follows as "The same paragraph tells that…".
- **N p1s4.** "none of the seventy names appears in them" is false: TBWTT names Egypt (3:12, 3:59, 4:14, 4:16) and the Philistines (3:96), both in the table. Now "They do not take up the genealogy, and they name neither Noah's sons nor Nimrod" (checked by search over all seven TBWTT chapter files).
- **N p2s1 (direct, kept).** The Athirat sentence is now its own sentence with the tablet reference (KTU 1.4 vi 46), and the paragraph closes with "The Messages do not comment on Deuteronomy 32:8" (TBWTT quotes Deuteronomy only once, 4:37, at 3:56).
- **N p2s2 (speculative) cut.** See below.

## The writer's beyond-canon items

| Item | Label | Decision | Reason |
|---|---|---|---|
| Ham N p3s2: the Messages read the *gibborim* of 6:4 as "exceptional children" and keep the exiles on Earth after the Flood (2:55, 2:72) | framework | **Cut** | Both facts are canon, but in this note the segment only sets up the speculation that follows. Without it, it adds nothing the chapter 6 and 11 lenses do not already carry. Also, 2:55 says "the creators", not "the exiled creators". |
| Ham N p3s3: a post-Flood *gibbor* "would have a possible source" in the surviving exiles | speculative | **Cut** | The segment itself states that the Messages say neither that the exiles fathered children after the Flood nor anything of Nimrod. It invites a genealogy of Nimrod that no source gives. A careful reader would not grant it. |
| 10:32 N p2s2: Deuteronomy 32:8 "would set the bounds of the nations by the number of the creators who watch over humanity" (3:251) | speculative | **Cut** | TBWTT 3:251 glosses the sons of Elohim in the Job prologue; it says nothing of nations, bounds or seventy. The segment itself says it is a conjecture. The direct scholarship on Deuteronomy 32:8 stays and now ends by saying the Messages do not comment on it. |
| Shem N p3s4: the Flood-dating of the breakup is itself speculative and puts the breakup at the Flood, not in Peleg's days (2:14, 2:76) | speculative | **Cut** | The direct segment refuting the continental reading of Peleg is enough. The breakup dating is already handled once in Genesis 1, and chapter 7's editor cut a repeat for the same reason. Chapter 11 carries the "whole continent" point. The segment also touches the territory of core claim 0071 (geology) without binding it. |

**No speculative segment survives in chapter 10.** Nothing needs speculative sign-off.

## Label changes

| Unit | Old | New | Reason |
|---|---|---|---|
| Ham N p3s2 | framework | removed | Set-up for the cut speculation |
| Ham N p3s3 | speculative | removed | Did not earn its place |
| Shem N p3s4 | speculative | removed | Repeat of the Genesis 1 dating; direct refutation suffices |
| 10:32 N p2s2 | speculative | removed | 3:251 does not speak to Deuteronomy 32:8 |

No other label changed. The writer's labels hold: the 19 direct Meaning units are plain retellings; M 10:9 is inferred (YHWH rendered "the creators", as in chapters 4 and 9); M 10:32 is framework (canon quotation of the verse plus the 2:68 animal clause, bound to 0010). The four "The Messages do not comment…" markers and the apparatus segments are direct.

After the edit: 21 Meaning units (19 direct, 1 inferred, 1 framework) and 32 note segments (30 direct, 1 inferred, 1 framework), about 2,000 words of notes. That sits with chapter 9 (about 1,980 words).

## Core binding

**woh-claim-0010 @ 0.2.0, "The Flood as a contested decision".** Its scope includes "the post-event reversal and re-implantation (TBWTT 2:66–68)". The two bound items are M 10:32 and N p1s3. Both carry the 2:68 animal clause ("each animal was recreated from the cell preserved in the ark"), which is the re-implantation, so the binding is in scope. The 2:68 sentence "Man's goal is scientific progress" is not 0010 content. It rides in the same segment as context, with its own canon ref. No exclusion of 0010 is touched (the post-Flood promise is not mentioned; the geology exclusion, 0071, is not touched after the Peleg cut). Confirmed.

## Verification table

| Item | Status | Basis |
|---|---|---|
| TBWTT 2:55 « des enfants exceptionnels » / "exceptional children" | verified (segment cut) | `the-book-which-tells-the-truth/chapter-2.json` |
| TBWTT 2:67 "the imagination of man's heart is evil" | verified | Same |
| TBWTT 2:68 "Man's goal is scientific progress" / « Le but de l'homme est le progrès scientifique »; "each animal was recreated from the cell preserved in the ark" | verified | Same |
| TBWTT 2:69–70 "By these were the nations divided in the earth after the Flood." / « D'elles ont essaimé les nations sur la terre après le Déluge » | verified | Same; matches KJV Gen 10:32 |
| TBWTT 2:72 "the people of Israel", "undertook to launch into the conquest of space, helped by the exiled creators" / « aidé par les créateurs exilés » | verified | Same |
| TBWTT 2:74–76: "they came" = the people of the planet; "the most scientific knowledge"; "among primitive tribes, in countries where none could make himself understood because the language was different" / French | verified | Same |
| TBWTT 2:14 "all the continents which drifted apart"; 2:76 « tout le continent » | verified (segment cut) | Same |
| TBWTT 3:251 "the creators who watch over men" / « les créateurs qui surveillent les hommes » | verified (segment cut) | `chapter-3.json` |
| TBWTT names Egypt and the Philistines; not Shem, Ham, Japheth, Nimrod; quotes Deuteronomy only once (4:37, at TBWTT 3:56) | verified | Search over all TBWTT chapter files |
| MT count 14 + 30 + 26 = 70 (Nimrod in, Philistines out) | verified | Counted from layer 2 |
| LXX Elisa (10:2) and Kainan (10:22, 10:24); 72 | editor's knowledge | Standard (Rahlfs; the 72 count in Hippolytus, Augustine); not re-fetched, the online LXX source did not load |
| 1 Chr 1:6 Diphath; 1 Chr 1:7 Rodanim | verified | Library `1-chronicles/chapter-1.json`; Sefaria (JPS) |
| LXX Ῥόδιοι for Dodanim | editor's knowledge | Standard |
| *Gimirrai*, Tabal/Mushki, *Ishkuza*, Tegarama, Alashiya, Kition, Tartessos | editor's knowledge | Standard identifications, phrased "generally", "usually", "commonly"; Magog and Tiras left open |
| Ezek 27:13 (Javan, Tubal, Meshech trade with Tyre); Jer 51:27 (Ararat, Minni, Ashkenaz); Jer 47:4, Amos 9:7 (Caphtor) | verified | Library files; Sefaria (Amos) |
| Medieval Hebrew Ashkenaz = Germany | editor's knowledge | Standard |
| P / non-P assignment (P 1a, 2–7, 20, 22–23, 31–32; non-P 8–19, 21, 24–30) | editor's knowledge | Standard division (Speiser, Westermann); "older" dropped as disputed |
| "Semitic" (18th c., Schlözer 1781), "Hamitic" (19th c.); Afroasiatic | editor's knowledge | Standard history of the terms |
| Micah 5:5 (Eng. 5:6) "the land of Nimrod" beside Assyria; 1 Chr 1:10 | verified | Library `micah-woh/chapter-5.json` (Hebrew 5:5); Sefaria |
| Ninurta; Tukulti-Ninurta I; "no identification is agreed" | editor's knowledge | Standard proposals (Speiser for Tukulti-Ninurta I) |
| Eruvin 53a: "because he caused the entire world to rebel [*himrid*] against God during his reign" | verified | Sefaria, William Davidson; it is one of two opinions (Rav/Shmuel) |
| Rashi on 10:9 "ensnared the minds of people by his words, misleading them to rebel against the Omnipresent" | verified | Sefaria, Rosenbaum–Silbermann |
| Josephus, *Ant.* 1.113–114: Nimrod incites the tower | verified | Perseus, Whiston 1.4.2 (§113: "he would build a tower too high for the waters to be able to reach") |
| RSV and NRSV "all of them in the land of Shinar"; NRSVue "Calneh" | verified | Bible Gateway |
| Akkade site unfound; Erech = Uruk; Calah = Kalhu = Nimrud | editor's knowledge | Standard |
| Jonah 1:2, 3:2 "the great city" | editor's knowledge | Hebrew *ha-ir ha-gedolah* |
| Philistine clause misplacement; Sea Peoples, 12th c. BCE | editor's knowledge | Standard (phrased "many scholars think") |
| *nafotsu* (10:18) / *pen-nafuts*, *vayyafets*, *hefitsam* (11:4, 11:8–9) | verified | Layer 2 Hebrew and English ("were scattered") |
| Sheba and Havilah under Joktan (10:28–29); Sheba and Dedan via Keturah (25:3) | verified | Layer 2 |
| Rashi on 10:21: *ever ha-nahar*; Japheth the elder from 5:32, 7:11, 11:10 | verified | Sefaria, Rosenbaum–Silbermann |
| Psalm 1:3 *palgei mayim*; Psalm 55:10 *palleg leshonam* | verified | Sefaria (55:10); Psalm 1:3 editor's knowledge |
| Seder Olam 1: 340 years Flood to division; Rabbi Yosei: Eber named Peleg by prophecy | verified | Sefaria |
| Rashi on 10:25: dispersion in the year of Peleg's death | verified | Sefaria |
| Akkadian *palgu* "canal" | editor's knowledge | CAD P s.v. *palgu* |
| Deut 32:8 *behafrido*; 4QDeutʲ *bny 'lwhym*; LXX majority ἀγγέλων θεοῦ | verified / editor's knowledge | Hebrew and Koren on Sefaria; the Qumran and LXX readings as in DJD XIV and the library's `deuteronomy-woh` apparatus (Skehan 1959, Tov) |
| Seventy sons of Athirat (KTU 1.4 vi 46) | verified | `baal-cycle-woh/chapter-2.json` has "[He summons the seventy sons of ʾAṯi]rat" (see errata on its line numbering) |

## Founder escalations

### 1. Race wording at 10:32 (TBWTT 2:68), optional context segment

The coordinator ruling holds: "Each human race was placed back in its place of creation" is out of the Meaning and the notes. M 10:32 and N p1s3 quote 2:68's other two sentences only.

The writer's optional A/B segment was not left in any file I could find (`g10w/build.py` has no race text), so the text below is the editor's draft. It follows the chapter 8 editor's draft and the founder-approved chapter 1 context sentence. **It is not inserted.** If the writer's own A/B wording is preferred, substitute it.

```json
[
  { "text": { "en": "In the same paragraph as the animal clause the Messages say: “Each human race was placed back in its place of creation” (« Chaque race humaine fut replacée en son lieu de création »)." },
    "claim": "framework", "canon": ["TBWTT-2:68"], "coreClaim": "woh-claim-0010" },
  { "text": { "en": "Genesis 10 sorts the descendants of Noah’s sons by clans, tongues, lands and nations, and names no races." },
    "claim": "direct" },
  { "text": { "en": "The Messages give this as an account of origins, and “race” is their 1970s wording, not a Wheel of Heaven category. Wheel of Heaven draws no ranking of human races from it and makes no claim of biological superiority or of individual worth." },
    "claim": "direct", "coreClaim": "woh-claim-0076" }
]
```

If it goes in, it becomes a third paragraph of the 10:32 note, and `woh-claim-0076` (0.1.2 in the catalog) must be added to `lens.coreClaims`. Recommendation: leave it out, consistent with chapters 6–9 (form 8: "stays OUT of Gen 6–9, no context paragraph").

### 2. Silence marker for 10:1–31 (map item; map not edited)

`canon-map.json` maps 10:1–31 as `alludes`, and its only ref is TBWTT 2:68 with the note "Each race returned to its place of creation." That is the sentence the race ruling excludes. As a result, the three passages of 10:1–31 have `canonCoverage: "alludes"`. The reader therefore prints no automatic silence marker, although the lens says nothing from the Messages about these verses. The writer put a manual first segment in each note ("The Messages do not comment on this list; what follows is a Wheel of Heaven reading.", direct). I kept it.

Options:
- **A (recommended):** re-map 10:1–31 to `silent` with the ADR 0019 map alignment, bump the map and `canonMapVersion`, set the three passages to `silent` and drop the three manual marker segments, so the marker is not printed twice.
- **B:** keep the map, and keep the manual markers as they are.

### 3. Speculative segments

None survive. The writer proposed three (gibbor/exiles, Deuteronomy 32:8 / 3:251, Peleg/breakup) and the editor found a fourth framework set-up segment. All four are cut, with reasons in the table above. If the founder wants any of them back, it needs explicit sign-off by name.

### 4. "The people of Israel" (TBWTT 2:72) in the Ham note

N p2 (Nimrod) quotes 2:72 verbatim: the builders are "the people of Israel". This is the same wording the chapter 11 founder item covers (2:72 "the people of Israel", 2:76 "the Jews"). Whatever is ruled there applies here. The quotation is verbatim and is labelled direct.

## Items for the coordinator

- Chapter 11 draft: its 11:10 note says the Wheel of Heaven translation reads "the elder brother of Japheth". This now agrees with M 10:21. "Kainan" is used in both chapters.
- Chapter 1 pointer: the stable Gen 1 day-3 note's "(see Genesis 7)" item, already open, is not affected by chapter 10. Chapter 10 no longer points to the breakup dating.

## Layer-2 and library errata (not edited)

- **Genesis 10 layer 2, sentence punctuation across verse breaks:** 10:13 ends "Naphtuhim." and 10:14 continues "and the Patrusim…"; 10:15 ends "Heth." and 10:16 continues "and the Jebusite…"; 10:26 ends "Yerach." and 10:27 continues "Hadoram, …". Each needs a comma or semicolon (10:16–17 already end in commas).
- **Genesis 10:9 layer 2** uses single quotation marks for the proverb ('Like Nimrod…'), where layer 2 elsewhere uses double. Check against house style.
- **`baal-cycle-woh/chapter-2.json`:** the seventy sons of Athirat stand at its line `BCY-WOH-1.4-vi:58`, in square brackets as a restoration. The standard citation of the phrase *šbʿm bn aṯrt* is KTU 1.4 vi 46. The library's line numbering, and whether the phrase is preserved or restored, should be checked against Smith & Pitard.
- **`canon-map.json`:** 10:1–31 note (founder item 2).
