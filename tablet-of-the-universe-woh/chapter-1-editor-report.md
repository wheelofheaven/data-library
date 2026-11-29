# Chapter 1 Editor Report

**Book:** Lawḥ-i-Aflákiyyih (Tablet of the Universe), 'Abdu'l-Bahá, WoH Translation (LAWH-WOH)
**Chapter:** 1, the cosmology section, LAWH-1:1–49 (Cairo 1910 print, *Makátíb-i 'Abdu'l-Bahá* vol. 1, pp. 23–31; collated with the Tehran 1908 Mílání lithograph)
**Editor pass:** 2026-11-29 (claude-opus-5-5)
**Status at end of pass:** `editor-review`, version `0.1.0` → `1.0.0-rc1`
**Glossaries:** central 6.0.0 (queried, not edited); overlay `_translation-glossary.json` 0.1.0 → **1.0.0**

---

## Summary

- **46 of 46 editorial questions resolved**; `editorial_questions[]` cleared. None is escalated as unresolved; four items need human confirmation (see "Items for human confirmation").
- **English changes: 2**, each backed by a new overlay entry:
  - LAWH-1:15 'this encompassing circle whose directions are defined' → 'this encompassing circle **that determines the directions**' (`muhaddid-al-jihat-determiner-of-directions-lawh-woh`, inferred).
  - LAWH-1:16 'all the brilliant luminaries' → 'all the **blazing** luminaries' (`darahraha-blazing-lawh-woh`, inferred; *Lisān al-ʿArab*).
  All other verses keep the Translator's English.
- **Commentary on 43 of 49 verses.** Verses 2, 4, 8, 35, 38 and 43 have none; they contain no divergence and no variant that affects the sense. Most notes are one or two sentences (Qur'anic echoes, minor variants). The long notes are on the cosmological core (LAWH-1:14–18, 24) and on the historical cruxes (LAWH-1:33, 40, 42, 44, 48).
- **Overlay 1.0.0:** 24 entries (19 direct, 5 inferred, **0 speculative**). All 19 Translator proposals are ratified. Two claim types were changed from direct to inferred (semver-major). Five entries were added. Each entry now has a `lexicalIndex` field (root and form) for auditability, in place of Strong's numbers.
- **`_meta.json`** updated for a translated pilot: chapterCount 1, paragraphCount 49, chapterFiles, honest-scope description, `"status": "planned"` removed (see confirmation item 4).
- **Lens:** the translated text contains no Wheel of Heaven vocabulary. The one comparative reading sits at the end of the LAWH-1:16 commentary under the label "Wheel of Heaven reading (comparative note; claim type: inferred)". It was checked against the canon text (below).

---

## Speculative entries requiring sign-off

**None committed.**

One reading was considered and not made: that the 'armies of your Lord' of Qur'an 74:31 (LAWH-1:11), applied by the tablet to the countless worlds, refer to the inhabitants of those worlds. No source supports this. The tablet does not say it, and in the Qur'an the verse concerns the angelic guardians of hell. The LAWH-1:11 commentary states the Qur'anic context and the tablet's use, and nothing more.

### Wheel of Heaven comparative note (LAWH-1:16), labelled inferred: for confirmation

**Canon check (done before citing).** All three citations are Yahweh's dictated speech in TBWTT (speaker field = Yahweh in `the-book-which-tells-the-truth/chapter-5.json` and `chapter-7.json`):
- TBWTT-5:59: "Other worlds exist, and humanity is certainly developing at other points of the universe."
- TBWTT-7:23: "There is an infinity of worlds inhabited by beings of humanoid type…"
- TBWTT-5:57: "…In both directions, it is infinite." (the infinitely large and small)

The better-known gloss "The Star of David represents infinity in space" (TBWTT-3:305) has speaker = Narrator: it is the editorial caption on the emblem, not dictated text. It is **not** cited.

**What the note claims.** The canon claims are labelled framework claims. The note says only that the tablet's limitless bodily worlds (LAWH-1:6, 10, 23) and its star-suns with worlds of their own (LAWH-1:16) **converge with the canon on the matter of scale**. That is the inferred claim. The note also says that the pilot section does not state that the worlds are inhabited; that point is made in other Bahá'í writings. **Recommendation: ship as inferred.** The alternative is to follow the thanh-ngon precedent and move the note to the wiki. If the founder prefers that, delete the last paragraph of the LAWH-1:16 commentary; nothing else depends on it.

---

## Unresolved editorial questions

None. Four items are resolved, but their resolution needs human confirmation:

### `LAWH-1:33`: Aristarchus date (208 vs 280)

**Issue:** K1910 *bi-miʾatayn wa-ṯamāniya* = 208 BCE; MIL *wa-ṯamānīn* = 280 BCE. History favours 280: Ptolemy, *Almagest* III.1, records Aristarchus' solstice observation of 280 BCE, and the anonymous provisional English also has 280.
**Resolution taken:** per the base-text rule, the English keeps "two hundred and eight". The commentary is a footnote-style textual note. It gives both readings, says the two words differ only in their final letters, gives the historical date and the *Almagest* source, calls 280 "the probable original reading", and notes that INBA 55 may settle it. A further paragraph notes that Aristarchus' heliocentrism is known from Archimedes' *Sand-Reckoner*, and that his surviving book does not state it.
**Why flagged:** emending to MIL would be a one-line change, but it would be the only departure from the base in the chapter. The founder should confirm that the base stays.

### `LAWH-1:16`: *darahraha*: lexicon check

**Resolution taken:** 'blazing', on the evidence of *Lisān al-ʿArab* s.v. *r-h-r-h* (Ibn al-Anbārī: a blazing star rising from the horizon and thrusting forth its light is called *darahraha*), read from the Arabic Wikisource text of the *Lisān*.
**Why flagged:** Lane's *Lexicon* and Dozy's *Supplément* were not reachable from this environment, so the brief's request to check Lane and Dozy is **not done**. The Reviewer should check Lane (Book I, s.v. *r-h-r-h* / *d-r-h*) and Dozy. If they disagree, the entry can be downgraded to "[?] luminaries".

### `LAWH-1:16`: Bahá'u'lláh reference

The commentary cites Bahá'u'lláh's statement that every fixed star has its planets and every planet its creatures. The citation is "in Shoghi Effendi's *Gleanings*", with no section number, because the editor could not verify the number. The Reviewer should add it (believed to be *Gleanings* LXXXII; unverified) or confirm the wording.

### `_meta.json`: removal of `"status": "planned"`

Translated books on the shelf (thanh-ngon-hiep-tuyen-woh, hidden-words-woh, etc.) carry no `status` key; only four planned books have `"planned"`. The key was removed because the book now has a translated chapter. If the coordinator wants the book hidden until sign-off, put the key back. Nothing else in `_meta.json` depends on it.

---

## Resolution of the 46 editorial questions

| # | refId(s) | Question | Resolution |
|---|---|---|---|
| 0 | 1:33 | 208 vs 280 | Base 208 kept; textual note in commentary with MIL, *Almagest* III.1, the provisional English and INBA 55 (see above). |
| 1 | 1:25 | MIL lacks لمعنى; هذه | Base followed; the لمعنى variant noted in commentary (the uncertain هذه is not noted). |
| 2 | 1:45 | axis/centre order | Base order in each verse; MIL order noted in commentary. |
| 3 | 1:46 | MIL lacks ومؤسسة | Base followed (clearer construction); noted in commentary. |
| 4 | 1:49 | MIL lacks والاختصار | Base; noted (synonym doublet). |
| 5 | 1:48 | من الميلاد; ورصده | Base; both noted in commentary. |
| 6 | 1:15 | المحددة / المحدودة; referent | **Changed:** active *muḥaddida*, 'that determines the directions'. New entry `muhaddid-al-jihat-…` (inferred). Grounds: the stock formula *al-falak al-muḥīṭ al-muḥaddid li-l-jihāt*; the footnote variant *maḥdūda* is the passive, a different word; the link to LAWH-1:3. 'Which lie within its circumference' is kept as referring to the heavens (plural sense). |
| 7 | 1:31 | مركز للعالم / مركز العالم | Base 'a centre for the world'; variant noted. |
| 8 | 1:34 | MIL lacks هي | Base; noted. |
| 9 | grouped minor | 2, 6, 12, 19, 23, 24, 26, 29, 35, 41, 47 | No English change. Commentary mentions v6, v23 (errata confirmed by MIL), v29, v41 and v47. v2, 12, 19, 24, 26 and 35 have no sense effect and get no note. |
| 10 | falak | 'sphere' everywhere | Ratified, direct. Kept inside the Qur'an quotation (tablet's own reading; Rodwell 'sphere'). |
| 11 | aqdār | 'magnitudes' | Ratified; **claim type → inferred** (technical vs general sense). Ptolemy's six magnitudes vs the tablet's seven noted at 1:17. |
| 12 | 1:16 الدرهرهة | sense | **Changed** to 'blazing'. New entry `darahraha-blazing-lawh-woh` (inferred; *Lisān*). No emendation needed. |
| 13 | tawābiʿ / darārī | | Ratified: 'attendants' / 'luminaries' / 'planets'. 'Satellites' rejected: the class includes the earth (1:29). |
| 14 | 1:17 mirrors | | Ratified 'magnifying mirrors'; **claim type → inferred** (editorial vocalisation). Telescope identification in commentary. |
| 15 | zīj | | Ratified: 'astronomical tables', then 'tables'. |
| 16 | ʿilm al-nujūm | | Ratified: 'science / art of the stars'; ʿilm al-hayʾa 'astronomy'. |
| 17 | ḫalāʾ / malāʾ | | Ratified. The 1:3 formula identified in commentary (Aristotle, *De caelo* I.9). |
| 18 | 1:19 ellipsis | | Bracketed supplement kept; bracket rule recorded in `rendering-conventions-lawh-woh`. |
| 19 | 1:18 *mawj makfūf* | | 'a wave held back' kept. Sources in commentary: *Nahj al-balāġa* sermon 1; al-Tirmiḏī, *Tafsīr* (sūrat al-Ḥadīd). riwāyāt/kalimāt go into the new `athar-riwayat-…` entry. |
| 20 | 1:24 Avicennan terms | | Kept: 'rending and mending', 'rarefaction and withering'. Commentary identifies *ḫarq wa-iltiyām* (Avicennan; *miʿrāj* debates) and the sublunary-change pair. The masculine *yaʿriḍuhu* is explained. |
| 21 | 1:28 lāzim/malzūm | | Kept: 'the entailing and the entailed'. Logic terms explained in commentary. |
| 22 | 1:30 زمار | | 'defender of its honour' (*ḏimār*) kept. Print reading and the provisional 'sanctuary' noted. |
| 23 | 1:12 āṯār, epithets | | Kept: 'writings'; literal lower-case epithets. New entry `athar-riwayat-writings-traditions-lawh-woh` (inferred). Qur'an 67:3 / 71:15 in commentary. |
| 24 | 1:13 kawr | | 'cycle'. New overlay entry `kawr-cycle-lawh-woh` (direct). **Central promotion proposed** (below). 13:8 adaptation in commentary. |
| 25 | 1:21 airships | | 'airships' kept. Commentary: balloons from 1783; Giffard's dirigible 1852. |
| 26 | 1:22 imponderable | | 'have no weight' kept. 'Imponderable fluids' noted in commentary. |
| 27 | taṭbīq | | Ratified 'match' throughout; the method thread is explained at 1:5 and 1:47. |
| 28 | qāʿida etc. | | Ratified 'principle' / 'root' / 'fundamentals' / 'law'. |
| 29 | ʿālam | | Ratified 'world' (incl. 'this solar world'); *niẓām* = 'system' distinguished at 1:14. |
| 30 | mīlād | | Ratified 'before / of the Christian era', numbers in words. |
| 31 | 1:48 final phrase | | Sense rendering 'put it forward for public consideration' kept. |
| 32 | ḥikamī / ḥakīm | | Ratified: 'philosophical fundamentals'; ḥukamāʾ = 'sages' throughout. |
| 33 | 74:31 | | 'armies' kept (Sale, literal). *wa-lā* for *wa-mā* and the Qur'anic context noted. |
| 34 | 36:40 'swims' | | 'swims' ratified (root sense; 1:26 argues from it). Extension of 'each' from sun and moon to all bodies noted. |
| 35 | 36:38 | | 'runs to a resting-place of its own' kept. This is the standard wording, on which all three readings in 1:44–45 operate. Commentary gives the three senses of *li-* and the tablet's in-place reading. Solar rotation: Galileo/Scheiner 1612–13. |
| 36 | 1:44 lā mustaqarra | | Both forms kept in transliteration in the English; the argument turns on one letter. Commentary: the reading attributed to Ibn Masʿūd and others (al-Ṭabarī, al-Zamaḫšarī), how *lā* without alif becomes *li-*, and the eschatological reading. |
| 37 | unmarked echoes | | Rendered as prose; identified in commentary (79:14, 29:41, 2:15/15:72, 13:8, 52:5, 50:22, 12:40/53:23, 3:13/24:44). |
| 38 | names | | English name + bracketed printed form at first use, ratified (house rule: first use gives the original form). |
| 39 | 1:36 al-Rūmānī | | 'Ptolemy the Roman, of Alexandria' kept. Commentary: Roman citizen; 'teacher in the school' is the author's description. |
| 40 | 1:40 al-Fārābī | | Translated as written. Commentary: al-Ḥajjāj ibn Maṭar; Isḥāq ibn Ḥunayn revised by Ṯābit ibn Qurra; al-Fārābī's commentary. |
| 41 | register | | **Modern 'you', capitalised divine pronouns.** Reasons are in `rendering-conventions-lawh-woh`: the house rule; quran-woh uses 'you'; the tablet is expository prose to a correspondent. The Hidden Words' 'thou' follows from their genre (aphorisms of divine address, liturgical register) and does not transfer. |
| 42 | section labels | | Bare '§ n' headingBefore + `section` field ratified; no descriptive headings (the print has none). Recorded in the conventions entry and in each headingBefore note. |
| 43 | translit / rasm fields | | **None added.** The print is unvocalised, and per-verse transliteration would present editorial vowels as data. Key forms are transliterated in commentary. The `commentary` field (role schema) is kept; no `notes` object. |
| 44 | printed parentheses | | Not reproduced; explained at 1:44 and 1:48 and in the conventions entry. |
| 45 | inherited entries | | Kept as inheritance (not copied into the overlay). appliesTo extensions **proposed** below; other books' files and the central glossary are not edited. |

---

## Glossary changes for review

### Central glossary: proposals only (not edited)

- **Extend appliesTo:** `allah-arabic-divine-name-quranic-cross-corpus-hebrew-elohim-aramaic-elah` += `LAWH-1:3`, `LAWH-1:7`, `LAWH-1:9`.
- **Extend appliesTo:** `asma-al-husna-divine-names-quranic-theological-framework` += `LAWH-1:4`, `LAWH-1:11`, `LAWH-1:13`, `LAWH-1:23`, `LAWH-1:28`.
- **Add (promotion):** `kawr-cycle-bahai-cross-corpus` (claim_type `direct`), from overlay `kawr-cycle-lawh-woh`; wohChoice 'cycle'. The term recurs across the Bábí and Bahá'í writings; appliesTo initially `LAWH-1:13`.
- **Candidate for later promotion (not now):** `falak-aflak-sphere-lawh-woh`. If quran-woh translates 21:33 / 36:40, a central *falak* entry should govern both books. The tablet's 'sphere' and the Qur'an's own context may then need context-split appliesTo.
- Semver: two appliesTo extensions + one addition → minor (6.1.0) if applied together.

### Other book's overlay: proposal only

- `hidden-words-woh/_translation-glossary.json`: `cosmological-realm-hierarchy-mulk-malakut-jabarut-amaa-hidden-words-woh` appliesTo += `LAWH-1:9` (malakūt = 'the kingdom'). Better: promote this entry to central when a third Bahá'í book uses it.

### Per-translation overlay (`tablet-of-the-universe-woh/_translation-glossary.json`, 0.1.0 → 1.0.0)

- **Ratified (19):** all Translator proposals, appliesTo re-derived from the chapter's glossaryRefs. The "pending Editor ruling" sentence was removed from the rationales; each entry has `status: editor-ratified-2026-11-29` and a `lexicalIndex`.
- **Modified (2, semver-major):** `qadr-aqdar-magnitude-lawh-woh` claim_type direct → **inferred**; `maraya-mujassima-magnifying-mirrors-lawh-woh` claim_type direct → **inferred** (reasons appended to the rationales).
- **Added (5):**
  - `muhaddid-al-jihat-determiner-of-directions-lawh-woh` (inferred): LAWH-1:15
  - `darahraha-blazing-lawh-woh` (inferred): LAWH-1:16
  - `kawr-cycle-lawh-woh` (direct): LAWH-1:13
  - `athar-riwayat-writings-traditions-lawh-woh` (inferred): LAWH-1:12, 18
  - `rendering-conventions-lawh-woh` (direct): all 49 verses
- Final count: 24 entries: 19 direct, 5 inferred, 0 speculative.

---

## Notes for the Reviewer

- Historical facts asserted in commentary that a reviewer may want to spot-check: *Almagest* III.1 (Aristarchus, 280 BCE); Plutarch, *Numa* 11 / *Platonic Questions* 8 (Plato's late regret); Aristotle, *De caelo* II.13 (Pythagorean central fire); *De revolutionibus* IV.14 (lunar eclipse at Rome, 6 Nov 1500) and its preface ('fourth period of nine years'); Cassan et al. 2012 (*Nature* 481); *Nahj al-balāġa* sermon 1 and al-Tirmiḏī on *mawj makfūf*; the attribution of *lā mustaqarra lahā* to Ibn Masʿūd.
- The anonymous provisional English (bahai-library.com/874) was consulted for readings at v15, v30 and v33 only, and is cited by name for those three variants. No wording was taken from it. Liedtke 2023 was not used.
- MIL uncertain readings (v15 article, v25 هذه, v31, v35, v41) were not settled; they affect no English. INBA 55 remains the third-witness follow-up.
