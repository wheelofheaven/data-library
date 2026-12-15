# Chapter 4 Editor Report

**Scope:** Berossus F 3b: Polyhistor's ten kings before the flood, from the Armenian Eusebius (*Chronicle* I) in the Latin of Mai & Zohrab (1818), as printed by Müller, FHG II p. 499, fr. 5. BER-ARM-1.1 to 5.4, 28 line objects. This is a translation-only chapter (ruling D3).
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-15.
**Chapter state after this pass:** `translation.status` = `editor-review`, `translation.version` = `1.0.0-rc1`. `editorial_questions[]` is cleared (19 → 0). There are `notes.official` on 24 lines, `notes.source` on 4 lines (copied from the source units) and `glossaryRefs` on 24 lines. `commentary` is empty everywhere, as in the model.
**Overlay:** the 9 chapter-4 entries are in `berossus-woh/work/overlay-ch4.json`, for the orchestrator to merge into `berossus-woh/_translation-glossary.json` v1.0.0. That file was not written. The book-wide conventions (R1–R11) belong to the chapter-1 Editor. This chapter relies on R3 (names), R4 (units, numerals), R5 (Erythraean Sea), R6 (flood), R9 (speaker) and R10 (notes), but cites them only in the notes, because `glossaryRefs` carry chapter-4 ids only.
**Not modified:** the central glossary (6.5.0), `source-lat-4.json`, `_meta.json`, chapters 1–3, and every other book.

**Evidence checked for this pass:**
- The page image of Müller p. 499 (leaf n550): the 1.2 bracket, the type of the parentheses at 4.2 and 4.4, the list at 5.1, and Mai's notes (1)–(3).
- The OCR of p. 500: Mai's notes (4)–(8). No image of p. 500 was seen.
- Karst's German (GCS 20, 1911), pp. 4–6, with his textual notes on p. 240 f. This was consulted for what the Armenian manuscripts read, and nothing from it was reproduced.
- Cory 1832, for the Greek parallels.
- Schoene's volume: its OCR cannot be used (Latin OCR'd as Greek), so Petermann was **not** consulted.

**Surface (`i18n.en`) changes, nine lines, each governed by an entry or a house rule:**

| Line | Draft | Now | Entry |
|---|---|---|---|
| 1.1 | …Berosus narrated… | …Berossus narrated… | `latin-witness-name-forms-ch4-ber` (authors keep the usual English form, R3) |
| 2.3 | He also adds some neros and sossos, I know not what: | He also adds a neros and a sossos of some sort: | `nescio-quem-nerum-et-sossum-ber` |
| 4.2 | Almelon (in Greek, Amelon), a Chaldaean… | Almelon, a Chaldaean… | `latin-version-translation-only-convention-ber` (Müller's upright-type gloss, not the version) |
| 4.4, 4.7, 4.9 | …from the Red Sea… | …from the Erythraean Sea… | book convention R5 (entry by the chapter-1 Editor) |
| 4.11, 4.12 | …from Lancharis… | …from Lanchara… | `pantibiblon-lanchara-city-names-ber` |
| 5.1 | I. Alorus, X sars. … X. Xisuthrus, XVIII sars. | 1. Alorus, 10 sars. … 10. Xisuthrus, 18 sars. | `latin-version-translation-only-convention-ber` (Roman numerals → figures, by analogy with R4) |

All other English is the Translator's draft, unchanged.

---

## Speculative entries requiring sign-off

**None.** No `claim_type=speculative` entry was created. Of the 9 entries, 8 are `direct` and 1 is `inferred` (`quotation-extent-and-apollodorus-attribution-ber`, see below), so no speculative gate applies to the status. No Wheel of Heaven reading appears in any note. Any reading of the beings from the sea belongs to the Oannes material in chapter 1 (R7).

---

## Items needing a founder decision

### 1. `BER-ARM-1.2`: the Nabonassarus sentence (entry `nabonassarus-sentence-bracketed-ber`, `direct`)

**Issue:** the Translator's question assumed that Müller marks missing words here. The page image shows otherwise. Müller puts the whole of Mai's italic sentence *Ut ipse ait, Nabonassarus erat eo tempore rex.* in square brackets and adds his own comment inside them, in upright type: **"Hæc sensu h. l. carent."** ("these words have no sense in this place"). He makes no lacuna sign and does not attribute the comment to Mai. Karst's German, made from the Armenian, attaches the sentence to the one before as an example of the list's formula ("wie er (z. B.) sagt: Nabonassaros war zu jener Zeit König"). That gives the sentence a sense.
**Options considered:** (A) translate as printed, unmarked, with the bracket and comment in the note (done); (B) put the English in square brackets as Müller does; (C) re-punctuate with Karst.
**Why escalating:** (B) would print a modern editor's judgement in the reading surface, and (C) adopts a reading of the Armenian that has not been collated. **Recommendation:** ship (A), and decide again once Aucher and Petermann are collated.

### 2. `BER-ARM-2.1` / `4.1`–`4.14`: quotation extent and "as Apollodorus says" (entry `quotation-extent-and-apollodorus-attribution-ber`, `inferred`)

**Decision:** the whole chapter is Eusebius' report of Polyhistor's excerpt (5.4). Eusebius quotes Polyhistor's wording in 4.1–4.13: in direct form in 4.1–4.9, and in reported speech (accusative and infinitive with *inquit*) in 4.10–4.13. 4.14 onward is Eusebius' own reckoning. There are no quotation marks, which matches the book's Greek chapters (the Works and Days model is verse and has no parallel). The English keeps "as Apollodorus says". The note quotes Mai's note (1), checked on the page image, which says the Armenian is ambiguous on whether Apollodorus or Polyhistor is speaking. The note also says that the list agrees with Syncellus' Apollodorus excerpt, including the name Otiartes, where Syncellus' Polyhistor has Ardates (BER-POL-8.1).
**Why escalating:** this is the only `inferred` entry. It says which part is quoted and from whom, and no edition settles that. **Recommendation:** ship.

### 3. `BER-ARM-4.11`, `4.12`: Lanchara (entry `pantibiblon-lanchara-city-names-ber`, `direct`)

**Issue:** R3 sets Pantibiblon but says nothing on the second city. The draft printed the Latin ablative "Lancharis" as if it were a name. The English now has the nominative **Lanchara**, which is also the form Karst prints from the Armenian. The Greek Λαράγχων (Larancha) is not substituted.
**Recommendation:** ship. The orchestrator should add Lanchara to the book name concordance.

### 4. `BER-ARM-2.3`: *nescio quem nerum et sossum* (entry `nescio-quem-nerum-et-sossum-ber`, `direct`)

**Issue:** *nescio quis* is the Latin indefinite "some … or other" (L&S s.v. nescio). The draft's "I know not what" made it a first-person statement by Eusebius. The new English, "a neros and a sossos of some sort", keeps the dismissive tone. Karst's German has no such tone, so it may come from the 1818 Latin.
**Recommendation:** ship. Look at the point again when Aucher and Petermann are collated.

### 5. `BER-ARM-4.2`: Müller's "(græce Amelon)" removed from the English (entry `latin-version-translation-only-convention-ber`)

**Issue:** on the page, "(græce" is set in upright type, like Müller's "(Anidosto, Abyd. fr. 2; Annedoto, Sync.)" at 4.4 and his comment at 1.2. It is Müller's comparison with the Greek, not the version's own gloss, and Karst's Armenian has nothing like it. The English now omits it, and the note reports it.
**Follow-up for the source stage (not done here):** `source-lat-4.json` is inconsistent at three points. It keeps Müller's "(graece Amelon)" in the `lat` text of 4.2. It moves his 4.4 parenthesis into a unit note. It drops his 1.2 brackets and comment without any mention. The chapter's `text` field mirrors the source, so 4.2 still shows the parenthesis in the Latin. **Recommendation:** in the source file, either remove Müller's insertions from `lat` and record each of them (with 1.2) in a unit note, or mark them as editorial. Then re-sync `text`.

### 6. `BER-ARM-5.1`: figures as transmitted (entry `reign-figures-as-transmitted-ber`, `direct`)

**Issue:** Karst reports that the Armenian manuscripts have Mai's figures. At Amegalaros he notes that Aucher, Zohrab and Petermann have them too (n. 10). In his German, though, he emends four figures (Amegalaros 18→10, Amenpsinos 10→18, Otiartes 8→18, Xisuthros 18→8; the total stays 120) on the strength of the "he too" formulas. The transmitted figures agree with the Greek wherever the Greek has a figure, so the emendations are not adopted. The note at 5.1 gives the comparison table.
**Recommendation:** ship. If the Petermann collation shows a different figure anywhere, reopen this.

---

## Unresolved editorial questions

**None remain in the chapter file.** All 19 are resolved; the founder items above are the ones with a recommendation that needs confirmation.

| # | refId | Resolution | Entry |
|---|---|---|---|
| 1 | 3.1 | "the kings of the Assyrians" kept. The note gives the Chaldaean wording of BER-SYN-1.1, BER-POL-7.1 and BER-SYN-2.1, and Karst's "Assyrer" | `assyriorum-kings-of-the-assyrians-ber` |
| 2 | 2.1 | sar / sars, neros, sossos (R4); not converted to years | book R4; note at 2.2, 2.3 |
| 3 | 1.2 | literal, unmarked; the note states exactly what the page shows; founder item 1 | `nabonassarus-sentence-bracketed-ber` |
| 4 | 2.1 | "as Apollodorus says"; extent 4.1–4.13; no quotation marks; founder item 2 | `quotation-extent-and-apollodorus-attribution-ber` |
| 5 | 4.2 | Almelon kept; Müller's "(græce Amelon)" removed; founder item 5 | `latin-witness-name-forms-ch4-ber`, `latin-version-translation-only-convention-ber` |
| 6 | 4.2 | Pantibiblon (R3); *Pantibiblicus* → "of Pantibiblon" | `pantibiblon-lanchara-city-names-ber` |
| 7 | 4.4 | Idotion kept; Müller's parenthesis and Karst's an- explanation in the note | `latin-witness-name-forms-ch4-ber` |
| 8 | 4.4 | "Erythraean Sea" at 4.4, 4.7, 4.9 (R5); note at first occurrence | book R5 |
| 9 | 4.4 | beast / monsters / another thing kept; Armenian *yuškaparik* in the note at 4.7 | `bellua-monstra-aliud-quiddam-ber` |
| 10 | 4.5 | Amegalarus kept; Mai's note (4) (OCR) | `latin-witness-name-forms-ch4-ber` |
| 11 | 4.6 | Davonus kept | `latin-witness-name-forms-ch4-ber` |
| 12 | 4.8 | Edoranchus kept; Karst's *ev* misdivision in the note | `latin-witness-name-forms-ch4-ber` |
| 13 | 4.11 | Amemphsinus kept; Mai's note (6) (OCR); "eighth" only in the Greek | `latin-witness-name-forms-ch4-ber` |
| 14 | 4.11 | Lanchara (surface change); founder item 3 | `pantibiblon-lanchara-city-names-ber` |
| 15 | 4.12 | Otiartes kept; the note sets it against Polyhistor's Ardates (BER-POL-8.1) | `latin-witness-name-forms-ch4-ber` |
| 16 | 4.13 | Xisuthrus kept | `latin-witness-name-forms-ch4-ber` |
| 17 | 4.1 | "his son Alaparus" kept; the note says the Greek lacks it and Karst has it | `quotation-extent-and-apollodorus-attribution-ber` (line) |
| 18 | 3.1 | "flood" (R6) | book R6 |
| 19 | 5.1 | Roman numerals → figures; table note; founder item 6 | `reign-figures-as-transmitted-ber`, `latin-version-translation-only-convention-ber` |

---

## Name concordance rows (for the chapter-1 Editor's convention entry)

Column 2 is the form the English uses. Greek forms are as written in A (Paris gr. 1711) in chapters 1–3. Armenian forms are from Karst 1911, cited second-hand.

| Latin (Müller p. 499) | English (ch. 4) | Polyhistor, ch. 1 (A) | Abydenus, ch. 2 (A) | Apollodorus, ch. 3 (A) | Armenian per Karst / Mai's codex |
|---|---|---|---|---|---|
| Berosus | Berossus | βηρωσσός | — | βηρωσσός | Berosos |
| Nabonassarus | Nabonassarus | — | — | — | Nabonassaros |
| Alorus (acc. Alorum, abl. Aloro) | Alorus | — | ἄλωρον | ἄλωρον | Aloros |
| Alaparus | Alaparus | — | ἀλάπαρον | ἀλάπαρον | Alaparos (Alaporus G, Alapros N) |
| Almelon (Müller: "græce Amelon") | Almelon | — | ἀμήλλαρος | ἀμήλωνα | Almelon |
| Ammenon | Ammenon | — | ἀ[.]μένων | ἀμμένωνα | Ammenon |
| Idotion (dat. Idotioni; Müller: Anidostus Abyd., Annedotus Sync.) | Idotion | ὠάννης (first appearance) | ἀννήδωτον (second) | ὠάννην τὸν ἀννήδωτον | Idotion (Karst: Anidotos with an- lost) |
| Amegalarus | Amegalarus | — | μεγάλαρος | μεγάλαρον | Amegalaros; Mai (4): codex Amelagarus here |
| Davonus | Davonus | — | δάως | δάωνον | Daonos (Davanos N) |
| Edoranchus | Edoranchus | — | εὐεδωρέχου; ἀεδώρεσχον | εὐεδώραχον | *ev Edorankʻa* (Karst emends Evedoranchos) |
| Odacon (dat. Odaconi) | Odacon | — | (ἀνωδάφος, the being of this reign) | ὠδάκων | Odakon |
| Oannes (abl. Oanne) | Oannes | ὠάννης | ὠάννην | ὠάννου | Oan |
| Amemphsinus | Amemphsinus | — | text lost | ἀμέμψινον | Amenpsinos (Amempsinos G); Mai (6): text Menphsinus, margin Amemphsinus |
| Otiartes (abl. Otiarte) | Otiartes | ἀρδάτου (9th king Ardates) | text lost | ὠτιάρτην | Otiartes |
| Xisuthrus | Xisuthrus | ξίσουθρος | σίσουθρος; σίσιθρος | ξίσουθρον | Xisuthros |
| Pantibiblis (abl. pl.), Pantibiblicus | Pantibiblon | — | παντιβίβλων | παντιβίβλων | Pautibiblon (var. Pantibiblon); Mai (3): Pautibiblis / Pantibiblis |
| Lancharis (abl. pl.) | Lanchara | — | — | λαράγχων | Lanchara (Chanchara N, Uanchara E) |
| Babylon (abl. Babylone) | Babylon | βαβυλών | — | βαβυλῶνος | Babelon |
| Rubrum mare | Erythraean Sea | ἐρυθρὰ θάλασσα | — | ἐρυθρά (θάλασσα) | Red Sea (Karst "Rotes Meer") |
| Chaldaeus | Chaldaean | χαλδαῖοι | χαλδαῖοι | χαλδαῖος | Chaldäer |
| Assyrii | Assyrians | (χαλδαῖοι) | (χαλδαῖοι) | — | Assyrer |
| Apollodorus; Alexander Polyhistor; Moses | Apollodorus; Alexander Polyhistor; Moses | — | — | — | — |

---

## Open checks (no decision needed; do before sign-off where marked)

- **Collation with Aucher (1818) and Petermann (Schoene 1875):** still open, for every name and figure, and **before sign-off** for 1.2 (punctuation/sense), 2.3 (*nescio quem*) and the figures at 5.1. The archive.org OCR of Schoene's volume cannot be used; read Petermann from the page images.
- **Müller p. 500 image:** Mai's notes (4)–(8) are cited from the OCR only. Check the Amelagarus form at (4), the Armenian word at (5), and (6) Menphsinus.
- **Matenadaran 2679** (open check O4): not edited.
- **Source file markup** of Müller's insertions (founder item 5).

---

## Glossary changes for review

### Central glossary

- No changes made. The central entries the Translator considered (five antediluvian cities / Bad-tibira and Larak, Ziusudra, *mabbul*, *yam suf*) are scoped to other corpora and are not applied, as the draft proposed.

### Per-translation overlay (`berossus-woh/_translation-glossary.json` v1.0.0; chapter-4 entries supplied in `work/overlay-ch4.json` for the merge)

- Added: `latin-version-translation-only-convention-ber` (claim_type: `direct`)
- Added: `quotation-extent-and-apollodorus-attribution-ber` (claim_type: `inferred`)
- Added: `latin-witness-name-forms-ch4-ber` (claim_type: `direct`)
- Added: `pantibiblon-lanchara-city-names-ber` (claim_type: `direct`)
- Added: `assyriorum-kings-of-the-assyrians-ber` (claim_type: `direct`)
- Added: `bellua-monstra-aliud-quiddam-ber` (claim_type: `direct`)
- Added: `nescio-quem-nerum-et-sossum-ber` (claim_type: `direct`)
- Added: `nabonassarus-sentence-bracketed-ber` (claim_type: `direct`)
- Added: `reign-figures-as-transmitted-ber` (claim_type: `direct`)

The surface changes at 4.4/4.7/4.9 (Erythraean Sea) depend on the book-wide R5 entry. Its id is assigned by the chapter-1 Editor, and the orchestrator may add it to those lines' `glossaryRefs` at the merge. The same applies to R4 at 2.2/2.3/3.2 and R6 at 3.1/4.13.
