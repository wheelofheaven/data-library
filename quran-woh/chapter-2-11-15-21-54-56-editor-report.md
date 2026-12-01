# Chapters 2 / 11 / 15 / 21 / 54 / 56 Editor Report

**Book:** Qur'an, WoH Translation (QUR-WOH): six passages from the oldest reachable witness
**Chapters:** 2 (2:30–39), 11 (11:25–49), 15 (15:26–44), 21 (21:1–5), 54 (54:1), 56 (56:15–24); 70 ayahs
**Editor pass:** 2026-12-01 (claude-opus-5-5, acting as woh-editor)
**Status at end of pass:** `editor-review`, version `2.0.0-rc1`, on all six chapters
**Glossaries:** overlay 1.1.0 → **2.0.0** (major: three entries retired); central 6.0.0 → **6.1.0** (minor: appliesTo extensions only)

## Summary

- 47 editorial questions resolved: 46 folded into glossary entries or notes, 1 escalated (the 2:30 fill presentation, a confirm-only item). `editorial_questions[]` is empty in all six files.
- Notes (`notes.official`) were written on 38 of 70 paragraphs. Every paragraph keeps the `notes.official` key; it is empty where the English does not diverge from the reference reading and there is nothing to say about the witness.
- English changed on 9 paragraphs, each backed by a glossary entry. Three of these changes, plus 56:19 (changed by the Translator and ratified here), alter the signed-off 1.0.0 English and need founder re-sign-off (see below).
- Every qirāʾāt attribution the Translator marked "from memory" or "to be verified" was checked against the Corpus Coranicum variant-readings database (BBAW, consulted 2026-12-01). Two attributions could not be verified and are marked unverified in the notes. The exegetical claims cited in the notes (al-Ṭabarī on 2:30, 11:40, 11:46, 15:26, 15:27, 21:1, 54:1, 56:15, 56:17, 56:19) were checked against the Arabic text of *Jāmiʿ al-bayān*.
- No `rasm`, `text`, witness, fill or basmala field was changed. `translation.revisions[0]` (the signed-off 1.0.0) of 21, 54 and 56 is untouched.
- No Raëlian or Elohim vocabulary appears in any English line. Comparative material appears only in 21/54/56, only on paragraphs that already had it in the signed-off 1.0.0, and always under a **Comparative note.** label. Chapters 2, 11 and 15 have no comparative notes.

---

## Speculative entries requiring sign-off

**None.** This pass created no `claim_type=speculative` entry. Of the 26 new overlay entries, 25 are `direct` and 1 is `inferred` (`khalifa-successor-quran-woh`).

---

## Items for the human reviewer

### 1. Changes to signed-off 1.0.0 English (21, 56): re-sign-off needed

| refId | 1.0.0 (signed off 2026-06-03) | 2.0.0-rc1 | Basis |
|---|---|---|---|
| 21:1 | The reckoning has drawn near … | **Their** reckoning has drawn near … | *ḥisābuhum* has the suffix *-hum*; Pickthall, Arberry render it. Entry `hisab-reckoning-quran-woh` |
| 21:4 | … in the **heavens** and the earth … | … in the **heaven** and the earth … | *samāʾ* is singular (rasm السما); plural *samāwāt* at 2:33 is kept distinct. Entry `sama-samawat-heaven-sky-quran-woh` |
| 56:19 | … nor brought to depletion | … nor do they lose their senses | 1.0.0 rendered the non-Kufan passive *yunzafūna*; the reading layer is Ḥafṣ *yunzifūna* (verified). Entry `yunzifun-lose-their-senses-56-19-hafs-quran-woh` |

The 1.0.0 notes of 21, 54 and 56 are carried forward, but corrected where they conflicted with the new source or with checkable facts:
- 56:15: 1.0.0 cited Pickthall as 'inwrought with gold and precious stones'; Pickthall 1930 has 'lined couches'.
- 56:17: 1.0.0 cited Pickthall as 'youths never altering in age'; Pickthall 1930 has 'immortal youths'.
- 54:1: 1.0.0 named the Manār school, Sayyid Quṭb and al-Ṭabāṭabāʾī as holders of the future-sign reading. I could not verify that attribution, so the note no longer names them; the reading is kept as "a minority view", pointing to the central entry. I added the past-tense reading's verified base in al-Ṭabarī and a non-canonical reading attributed to Ḥudhayfa, *wa-qadi nšaqqa* (Ibn Khālawayh, Ibn Jinnī). **Recommendation:** the Reviewer or founder checks the attribution that is still in the central `inshiqaq-al-qamar-…` rationale.
- 21:2: the Miḥna is dated from 833 CE. 1.0.0 gave 827–848; 827 is al-Maʾmūn's first proclamation, not the Miḥna.
- 21:1: 1.0.0 credited the 21:1/54:1 parallel to al-Ṭabarī, al-Zamakhsharī and al-Rāzī. Al-Ṭabarī's commentary on 21:1 does not discuss it, so the credit was removed.

### 2. English changes in the new chapters that depart from Pickthall (the reference translation)

| refId | Draft / Pickthall | 2.0.0-rc1 | Entry (claim_type) |
|---|---|---|---|
| 2:30 | a viceroy | a successor | `khalifa-successor-quran-woh` (**inferred**) |
| 15:26 | man | the human being | `al-insan-human-being-quran-woh` (direct) |
| 15:26, 28, 33 | potter's clay | ringing clay | `salsal-hama-masnun-ringing-clay-quran-woh` (direct) |
| 15:27 | the scorching fire (Pickthall: essential fire) | the fire of the scorching wind | `al-jann-nar-al-samum-quran-woh` (direct) |
| 15:40 | Your slaves … the wholly devoted | Your servants … who have been made pure | `ibad-servants-quran-woh`, `mukhlasin-made-pure-hafs-quran-woh` (direct) |
| 15:42 | My slaves | My servants | `ibad-servants-quran-woh` (direct) |

**Recommendation:** ship. *Khalīfa* is the only change marked `inferred`: 'successor' follows the root and the two lines of early exegesis that al-Ṭabarī records, and the 'deputy of God' reading stays in the note.

### 3. Unverified attributions (marked as unverified in the notes)

- **11:46.** The Translator attributed *ʿamila ghayra ṣāliḥin* to "al-Kisāʾī and Yaʿqūb". The al-Kisāʾī attribution is verified (al-Dānī). The Yaʿqūb attribution is not in the database for this verse.
- **15:41.** The Translator attributed *ṣirāṭun ʿaliyyun* to Yaʿqūb. The database has this reading only from Ibn Jinnī's *al-Muḥtasab* (a collection of non-canonical readings), with Yaʿqūb listed among Qatāda, Ibn Sīrīn and others, and from al-Ṭabarī (Ibn Sīrīn, Qatāda, Qays b. ʿUbāda). Its status as a canonical reading of Yaʿqūb (al-Nashr) is unverified.

**Recommendation:** leave both as marked. If someone has Ibn al-Jazarī's *al-Nashr* at hand, these two can be closed.

### 4. Open source checks (for the transcription, not the translation)

- **11:48** ⟦ڡٮل⟧: if the tooth is absent, the witness reads ڡل (*qāla*), a difference of skeleton. No such reading is recorded. The English follows the received *qīla*; the note says the leaf should be re-examined.
- **15:44** ⟦حرو⟧: the possible *wāw* seat (spelling only). The note links it to Shuʿba's *juzuʾun* only conditionally.
- **2:31** ⟦ٮ⟧ and **11:31** حر⟦ٮ⟧ں: tooth uncertainties, spelling only. Notes say so.
- **BnF 328(c) date:** the identification with Mingana 1572a (radiocarbon 568–645) is quoted with the source's own caveat in the convention entry and in the 11:25 note. Confirm it before the date is used anywhere without the caveat.

### 5. Out of scope for the Editor but stale: `_meta.json`

`descriptions.verificationNote` and `descriptions.scriptNote` still describe the 1.0.0 state: a "best-effort reconstruction" from Tübingen Ma VI 165 and the Parisino-petropolitanus, with three layers per ayah including a DMG transliteration. Both conflict with the 2.0.0 copy text and with the retirement of the three overlay entries. `versionSource`, `history` and `verificationStatus` are already correct. **Recommendation:** the orchestrator rewrites the two description fields from `oldest-witness-diplomatic-transcription-convention-quran-woh`.

Also for alignment: the central `asma-al-husna-…` entry's `partOfSpeech` mentions "al-Raḥmān al-Raḥīm 'the Merciful, the Compassionate'" (Arberry's order) as a description. The book follows Pickthall ('the Beneficent, the Merciful'; *al-raḥīm* = 'the Merciful' throughout), as recorded in `divine-epithets-supplement-quran-woh`. The central text is descriptive, not a wohChoice, so it was not modified.

---

## Unresolved editorial questions

### `QUR-WOH-2:30` (fill presentation): escalated as confirm-only

**Issue:** Wetzstein II 1913 preserves only the last clause of 2:30, and the rest is filled from Topkapı Emanet 13. How should the fill be shown to the reader?
**Options considered:** (A) English unmarked, fill labelled in the data only; (B) a typographic marker in the English; (C) translate only the Wetzstein clause and put the rest in a note.
**Decision taken:** A, plus a reader-facing **Witness.** paragraph in `notes.official` that names exactly which words come from Emanet 13. This meets the library-sources rule ("label every filled passage with its witness, and keep that label in the data") without markup in the English line. C would leave the verse gutted, and the rule allows a fill where one is needed.
**Why escalating:** whether the reader UI should also render `fill` / `witness_secondary` visibly is a presentation decision outside the Editor's remit.

---

## Resolution of the 47 editorial questions

| # | refId | Question | Resolution |
|---|---|---|---|
| 1–3 | 21:1, 54:1, 56:15 | Copy-text change; the three overlay entries describe the old witnesses and layers | **Retired** all three: moved to `retired[]` in the overlay with `status`, `supersededBy` and `retiredReason`, kept for the audit trail because 1.0.0 still cites them. Replaced by one new entry, `oldest-witness-diplomatic-transcription-convention-quran-woh` (direct; appliesTo all 70). Overlay major bump to 2.0.0. |
| 4–5 | 21:1, 54:1 | Basmala rendering | Translator's default kept: "In the name of God, the Beneficent, the Merciful". This keeps *al-raḥīm* = 'the Merciful' as at 2:37 and 11:41. Entry `divine-epithets-supplement-quran-woh`; the 21:1 note says the two epithets share *r-ḥ-m*. |
| 6 | 21:1 | *ḥisābuhum* possessive | Restored: "Their reckoning". Entry `hisab-reckoning-quran-woh`; note. Re-sign-off item. |
| 7 | 21:4 | *qāla* / *qul* | "He said" kept (Ḥafṣ). Note records all readers and sources (Ibn Mujāhid, al-Dānī, Ibn al-Jazarī, Abū ʿUbayd's Kufa/Basra codex report, all verified), and that the Cairo 1924 print also writes قَـٰلَ without a full alif. The reading-layer fix was already applied upstream. Folded into the qirāʾāt entry. |
| 8 | 21:4 | singular *samāʾ* | Corrected to "the heaven". Entry `sama-samawat-heaven-sky-quran-woh`; note. Re-sign-off item. |
| 9 | 56:19 | *yunzifūn* (Ḥafṣ) vs 1.0.0's *yunzafūn* | Translator's revision ratified: "nor do they lose their senses". The note records al-Ṭabarī's Kufan sense "their drink does not run out" and the 37:47 contrast (Ḥafṣ passive there). Entry `yunzifun-…`. Re-sign-off item. |
| 10 | 56:22 | Ḥamza/al-Kisāʾī genitive | English kept (fits both); variant noted (verified). Qirāʾāt entry. |
| 11 | 2:30 | Fill marking | Escalated as confirm-only (above); note written. |
| 12–14 | 2:30, 15:28, 11:31 | *malāʾika* / *malak* | 'angels' / 'an angel'. Entry `malak-malaika-angel-quran-woh` (direct). 11:31 shows that 'messenger' cannot be right in Qur'anic Arabic. |
| 15 | 2:30 | *khalīfa* | 'a successor'. Entry `khalifa-successor-quran-woh` (**inferred**); note. |
| 16 | 2:32 | Epithets not in the asmāʾ entry | Pickthall renderings kept and fixed in `divine-epithets-supplement-quran-woh`. |
| 17–18 | 2:34, 11:27 | *kafara* / *kāfir* | 'disbelieve' / 'the disbelievers'. Entry `kafara-kafir-disbelieve-quran-woh`. |
| 19 | 2:35 | *zawj* | 'your wife' kept; 11:40 *zawjayn* 'a pair' in the same entry, `zawj-spouse-pair-quran-woh`. |
| 20 | 2:36 | *al-shayṭān* | 'Satan'. Entry `al-shaytan-satan-quran-woh` records why the central 'the adversary' (Job) does not transfer. |
| 21 | 2:36 | Ḥamza *azālahumā* | Ḥafṣ translated, Ḥamza noted (verified). Qirāʾāt entry. |
| 22 | 2:36 | *ihbiṭū* | 'Go down' at 2:36, 2:38 and 11:48. Entry `habata-ihbitu-go-down-quran-woh`. Neutral on where the Garden is. |
| 23 | 2:37 | Ibn Kathīr *Ādama … kalimātun* | Ḥafṣ translated, Ibn Kathīr noted (verified). Qirāʾāt entry. |
| 24 | 2:39 | Scope of `aya` / `asma-al-husna` | Central appliesTo extended (6.1.0). 'signs' kept at 2:39; note. |
| 25 | 15:26 | *al-insān* | 'the human being'. Entry `al-insan-human-being-quran-woh`. |
| 26 | 15:26 | *ṣalṣāl … ḥamaʾ masnūn* | 'ringing clay, black mud altered' (al-Ṭabarī's preferred senses). Entry `salsal-hama-masnun-ringing-clay-quran-woh`. |
| 27 | 15:27 | *al-jānn*, *nār al-samūm* | 'the jinn … the fire of the scorching wind'. Entry `al-jann-nar-al-samum-quran-woh`. The note records that the witness's الحں can also be read *al-jinn*. |
| 28 | 15:29 | *min rūḥī* | 'of My spirit'. Entry `ruh-spirit-quran-woh`. The Genesis *rûaḥ* entries are deliberately not extended. |
| 29 | 15:34 | *rajīm* | 'outcast'. Entry `rajim-outcast-quran-woh` records the literal 'stoned'. |
| 30 | 15:40 | *mukhlaṣīn* / *ʿibād* | 'Your servants … who have been made pure' (Ḥafṣ passive). Entries `ibad-servants-quran-woh`, `mukhlasin-made-pure-hafs-quran-woh`; active reading noted (verified). |
| 31 | 15:41 | Yaʿqūb *ʿaliyyun* | Ḥafṣ kept. The reading is noted with its real sources; the canonical Yaʿqūb attribution is **unverified**. |
| 32 | 15:43 | *jahannam* | 'Hell'. Entry `jahannam-hell-quran-woh` records the *gê hinnōm* loan. |
| 33 | 15:44 | ⟦حرو⟧ | English kept; note on the possible *wāw* seat and Shuʿba *juzuʾun* (verified). |
| 34 | 15:28 | Scope of `bashar` / `asma` | Central appliesTo extended (6.1.0). |
| 35 | 11:25 | *innī* / *annī* | Ḥafṣ kept; Ibn Kathīr, Abū ʿAmr, al-Kisāʾī *annī* **verified** (al-Dānī). |
| 36 | 11:27 | *bādiya l-raʾy* | 'without reflection' kept. Entry `badiya-l-ray-without-reflection-quran-woh`; Abū ʿAmr *bādiʾa* verified. |
| 37 | 11:28 | *ʿummiyat* / *ʿamiyat*; واٮٮى | Ḥafṣ kept; variant verified; tooth uncertainty noted as spelling. |
| 38 | 11:36 | *waḥy* | 'inspire / inspiration'. Entry `wahy-awha-inspire-quran-woh`. |
| 39 | 11:37 | *al-fulk* | 'the ship'. Entry `fulk-ship-quran-woh` ('ark' reserved for Hebrew *tēḇâ*). |
| 40 | 11:40 | *fāra l-tannūr* | 'the oven gushed forth'. Entry `tannur-oven-quran-woh`; al-Ṭabarī's four readings and his preference noted (verified in the text). |
| 41 | 11:40 | *kullin* / *kulli* | Ḥafṣ kept; "Ḥafṣ alone" verified. |
| 42 | 11:41 | وڡل; *majrāhā* | 'And he said' kept. The bare-rasm *wa-qul* is recorded in the note as not a transmitted reading (none in the database); *mujrāhā* verified. |
| 43 | 11:44 | *aqliʿī*; al-Jūdī; [ى] | 'hold back!'. Entry `aqlii-hold-back-quran-woh`; central `mt-nimush-…` += 11:44; restoration noted. |
| 44 | 11:46 | *ʿamalun* / *ʿamila* | Ḥafṣ kept with the son as referent (Pickthall). The note records al-Ṭabarī's preferred referent (Noah's request). Al-Kisāʾī verified; Yaʿqūb **unverified**. |
| 45 | 11:48 | ⟦ڡٮل⟧ | 'It was said' kept; note; listed as an open source check. |
| 46 | 11:49 | *al-muttaqīn* | 'those who ward off evil' kept. Entry `muttaqin-those-who-ward-off-evil-quran-woh`. |
| 47 | 11:27 | Scope of `allah` / `bashar` / `asma` / `mt-nimush` | Central appliesTo extended (6.1.0). The Pickthall epithets 'Forgiving, Merciful' (11:41) and 'the most just of judges' (11:45) are fixed in the overlay epithet entry. |

---

## Glossary changes for review

### Central glossary (`content-pub/i18n/translation-glossary.json`) 6.0.0 → 6.1.0

These are scope extensions only: no new entry, and no change to any `wohChoice` or `rationale`. The minor bump follows the central file's own precedent for appliesTo extensions. A `scopeNote` paragraph for v6.1.0 was prepended.

- Modified (appliesTo): `allah-arabic-divine-name-quranic-cross-corpus-hebrew-elohim-aramaic-elah` += QUR-WOH-11:26, 29, 30, 31, 33, 34, 41, 43
- Modified (appliesTo): `asma-al-husna-divine-names-quranic-theological-framework` += QUR-WOH-2:30, 2:32, 2:37, 11:28, 11:29, 11:34, 11:41, 11:45, 11:47, 15:28, 15:36, 15:39, 21:2
- Modified (appliesTo): `bashar-mortal-quranic-anthropology-cross-corpus-flesh-and-blood-vs-angelic-messenger-expectation` += QUR-WOH-11:27, 15:28, 15:33
- Modified (appliesTo): `aya-quranic-sign-cross-corpus-hebrew-ot-nt-semeion` += QUR-WOH-2:39
- Modified (appliesTo): `mt-nimush-nisir-ararat-judi-flood-mountain-landing-cross-corpus` += QUR-WOH-11:44

### Per-translation overlay (`quran-woh/_translation-glossary.json`) 1.1.0 → 2.0.0

The bump is major because three existing entries were retired. A `changelog[]` was added, and each new entry carries `status: "added (Editor pass 2026-12-01)"`.

Retired (moved to `retired[]`, superseded by `oldest-witness-diplomatic-transcription-convention-quran-woh`):
- `rasm-paleographic-convention-quran-woh-tashkil-strip-hamza-collapse-ta-marbutah-as-hah` (was direct)
- `dmg-ala-lc-transliteration-convention-quran-woh-arabic` (was direct)
- `early-hijazi-manuscript-witnesses-tübingen-ma-vi-165-codex-parisino-petropolitanus-paleographic-attestation` (was direct)

Kept unchanged: `muhdath-newly-given-quran-21-2-mihna-controversy-theological-neutrality-convention` (direct).

Added (26):
- `oldest-witness-diplomatic-transcription-convention-quran-woh` (direct)
- `qiraat-canonical-reading-variants-recorded-in-notes-quran-woh` (direct)
- `divine-epithets-supplement-quran-woh` (direct)
- `hisab-reckoning-quran-woh` (direct)
- `sama-samawat-heaven-sky-quran-woh` (direct)
- `yunzifun-lose-their-senses-56-19-hafs-quran-woh` (direct)
- `malak-malaika-angel-quran-woh` (direct)
- `khalifa-successor-quran-woh` (**inferred**)
- `kafara-kafir-disbelieve-quran-woh` (direct)
- `zawj-spouse-pair-quran-woh` (direct)
- `al-shaytan-satan-quran-woh` (direct)
- `habata-ihbitu-go-down-quran-woh` (direct)
- `al-insan-human-being-quran-woh` (direct)
- `salsal-hama-masnun-ringing-clay-quran-woh` (direct)
- `al-jann-nar-al-samum-quran-woh` (direct)
- `ruh-spirit-quran-woh` (direct)
- `rajim-outcast-quran-woh` (direct)
- `ibad-servants-quran-woh` (direct)
- `mukhlasin-made-pure-hafs-quran-woh` (direct)
- `jahannam-hell-quran-woh` (direct)
- `wahy-awha-inspire-quran-woh` (direct)
- `fulk-ship-quran-woh` (direct)
- `tannur-oven-quran-woh` (direct)
- `aqlii-hold-back-quran-woh` (direct)
- `muttaqin-those-who-ward-off-evil-quran-woh` (direct)
- `badiya-l-ray-without-reflection-quran-woh` (direct)

Promotion candidates for later: `malak-malaika-angel-quran-woh`, `kafara-kafir-disbelieve-quran-woh`, `al-shaytan-satan-quran-woh`, `wahy-awha-inspire-quran-woh` and `jahannam-hell-quran-woh`, if another Arabic text enters the library.

## Sources consulted in this pass

- Corpus Coranicum variant-readings database, `api.corpuscoranicum.de/api/data/variants/sura/{s}/verse/{v}` for all 70 ayahs and 37:47 (BBAW; consulted 2026-12-01). The underlying works are cited in the notes.
- al-Ṭabarī, *Jāmiʿ al-bayān*, Arabic text, for 2:30, 11:40, 11:46, 15:26, 15:27, 21:1, 54:1, 56:15, 56:17, 56:19 (via the quran.com tafsir API, resource 15).
- Pickthall 1930, OCR at `scratchpad/quran/ref/pickthall-1930-ocr.txt`, for every Pickthall rendering quoted.
- Source files `source-ar-{2,11,15,21,54,56}.json`: witnesses, folios and uncertainty notes.
