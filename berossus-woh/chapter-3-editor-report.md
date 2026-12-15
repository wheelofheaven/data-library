# Chapter 3 Editor Report

**Scope:** Berossus via 'Apollodorus', quoted by George Syncellus: the ten kings before the flood and the appearances from the Erythraean Sea. 14 units (BER-APO-1.1 to 1.11, with Syncellus' asides BER-SYN-3.3 and 3.9 and his closing remark BER-SYN-3.14), A p. 25 l. 34 to p. 26 l. 8.
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-15.
**Chapter state after this pass:** `translation.status` = `editor-review`, `translation.version` = `1.0.0-rc1`. `editorial_questions[]` is cleared (17 to 0). `notes.official` is filled on 13 lines (all except BER-APO-1.3), and `commentary` is empty everywhere, following the Works and Days model and house ruling R10. `glossaryRefs` is set on all 14 lines, to chapter-3 overlay ids only. A `translit` field was added to every line, following the model's line fields.
**Overlay:** the chapter-3 lexical entries are in `berossus-woh/work/overlay-ch3.json`: 11 entries, ids ending `-ber`, ready to merge. Following the brief, I did not write `berossus-woh/_translation-glossary.json`. The block field `overlayGlossary` already points to it as `berossus-woh/_translation-glossary.json v1.0.0`.
**Not modified:** the central glossary (6.5.0), `source-grc-3.json`, `_meta.json`, and chapters 1, 2 and 4.

**Surface (`i18n.en`) changes. Each is governed by an entry or a house ruling:**

| Line | Draft | Now | Governing |
|---|---|---|---|
| APO-1.2 | …reigned ten sars; … the Musaros Oannes… | …reigned 10 sars; … the abominable Oannes… | R4; `mysaros-abominable-oannes-ber` |
| SYN-3.3 | …after forty sars; … after twenty-six sars. | …after 40 sars; … after 26 sars. | R4 |
| APO-1.3 | …eighteen sars; … ten sars. | …18 sars; … 10 sars. | R4 |
| APO-1.4 | …a fourth Annedotos… | …a 4th Annedotos… | R4; `annedoton-delta-fourth-ber` |
| APO-1.5 | …eighteen sars. | …18 sars. | R4 |
| APO-1.8 | …reigned ten sars. ('the eighth' kept: a number word in A) | …reigned 10 sars. | R4 |
| APO-1.9 | …eight sars. | …8 sars. | R4 |
| APO-1.10 | …eighteen sars; … the great deluge… | …18 sars; … the great flood… | R4; R6 |
| APO-1.11 | …ten in all, and the sars one hundred and twenty. | …10 in all, and the sars 120. | R4 |
| SYN-3.14 | These things, for my part, ⟨are⟩ from those who boast[…] of Chaldaean matters; | These things, by me, from those who make great boasts of Chaldaean matters … | `megalauchountes-chaldaika-boasters-ber`; R2 |

All other English is the Translator's draft, unchanged. No line contains Wheel of Heaven vocabulary.

---

## Speculative entries requiring sign-off

**None.** No `claim_type=speculative` entry was created. All 11 chapter-3 entries are `direct`. The insertion hypothesis for μυσαρόν appears only in the note, worded as a likelihood and tied to the editors who hold it. The Wheel of Heaven readings mentioned in three rationales (`annedotos-ber`, `phanenai-appeared-ber`, `ichthyos-pros-anthropon-mixis-ber`) are labelled as the project's reading, not as canon: the Messages do not name Oannes or the Annedotoi, per ADR 0018. None of them reaches the English or the notes.

---

## Items needing a founder decision

### 1. `BER-APO-1.2`: μυσαρόν as 'abominable' (entry `mysaros-abominable-oannes-ber`)

**Issue:** *τὸν μυσαρὸν ὠάννην*. The draft had Cory's 'the Musaros Oannes', treating the word as a name. I found no positive reason for a name. All editions print the adjective (Dindorf; Müller, who adds a parenthetic *δεύτερον*; Schoene, who brackets *τὸν μυσαρὸν Ὠάννην*). The Armenian Eusebius has no epithet (BER-ARM-4.4), and Oannes is unqualified at BER-APO-1.7. Syncellus uses the same register in BER-SYN-2.19.
**Options considered:** (A) 'the abominable Oannes', with the probable insertion by Syncellus explained in the note (done); (B) 'the loathsome Oannes'; (C) Cory's 'Musaros'; (D) the epithet in square brackets or moved to a Syncellus speaker tag.
**Why escalating:** the word sets the tone in which Oannes is first presented. **Recommendation:** ship (A). (D) would edit the copy text, which R1 forbids. 'Abominable' matches the Christian-polemical use of μυσαρός better than 'loathsome'.

### 2. `BER-APO-1.4`: 'a 4th Annedotos' (entry `annedoton-delta-fourth-ber`)

**Issue:** A writes the letter-numeral *δ´*. Under R4 it becomes a figure, which gives the slightly unusual ordinal '4th'. The parallels (Abydenus BER-ABY-1.8; Armenian BER-ARM-4.7: 'four monsters') suggest that a cardinal was misread as an ordinal somewhere in the transmission. Schoene emended accordingly. A's singular noun and participle allow only 'fourth'.
**Recommendation:** ship as is, with the emendation and the parallels in the note. If the founder prefers words for ordinals, use 'a fourth Annedotos'. That would be a refinement of R4 for the whole book.

### 3. Book-wide: ⟨ ⟩ for normal Greek ellipsis (`BER-APO-1.2`, `1.4`, `BER-SYN-3.3`)

**Issue:** the Translator marks English words that the Greek leaves to be understood with ⟨ ⟩: 'Erythraean ⟨Sea⟩' for *ἐκ τῆς ἐρυθρᾶς*, and ⟨says⟩ and ⟨appeared⟩ in Syncellus' clipped comparison. R2 reserves ⟨ ⟩ for 'words A omits that the sense requires'. These are not omissions by A, but idiomatic Greek ellipsis. I kept the Translator's marks (charter rule 8) because the convention belongs to the chapter-1 Editor.
**Recommendation:** the orchestrator should rule once for all chapters. My preference is to leave idiomatic ellipsis unmarked ('Erythraean Sea'), keep ⟨ ⟩ for real gaps in A, and explain the ellipsis in a note. If adopted, change BER-APO-1.2 and 1.4 to 'Erythraean Sea' unmarked. The ⟨ ⟩ in BER-SYN-3.3 can stay, or the line can be recast.

### 4. `BER-SYN-3.14`: the unit ends in mid-sentence (entry `megalauchountes-chaldaika-boasters-ber`)

**Issue:** the draft supplied '⟨are⟩' and took *μοι* as 'for my part'. In Dindorf's text, the sentence goes on (A p. 26 l. 9) with the perfect passive *προσενήνεκται*, so *μοι* is the agent, 'by me'. The English now keeps the fragment and ends on '…'. The note quotes the continuation.
**Options considered:** (A) fragment with '…' (done); (B) extend the unit through l. 9 so that the sentence is complete. That needs a source-file change and a new transcription of l. 9. (C) supply '⟨have been brought forward⟩' (rejected: the verb is not omitted by A).
**Recommendation:** (A) now. Consider (B) when the source is next rebuilt.

### 5. `BER-APO-1.1`: label and boundary (entry `apollodorus-excerpt-attribution-ber`)

**Issue:** the label follows A ('Apollodorus'), and the note states the dispute. Polyhistor cites Apollodorus (BER-POL-3.1), and the Armenian has the list 'as Apollodorus says' inside Polyhistor (BER-ARM-2.1). BER-APO-1.1 is kept as the first sentence of the quotation, as Dindorf, Müller and Cory print it.
**Recommendation:** ship. Revisit the numbering when O5 (Jacoby / BNJ) is checked.

---

## Unresolved editorial questions

**None remain in the chapter file.** All 17 questions were resolved:

| # | refId | Resolution | Entry / ruling |
|---|---|---|---|
| 0 | APO-1.1 | Label 'Apollodorus' after A; dispute in note; 1.1 opens the quotation; *χαλδαῖον* undecided, noted | `apollodorus-excerpt-attribution-ber` |
| 1 | APO-1.1 ff. | Greek -os name forms kept; A's spellings listed below for the concordance | R3 (chapter-1 Editor's concordance entry) |
| 2 | APO-1.2 ff. | 'Pantibiblon', 'Laranchai' kept; Dindorf's 'Πανταβ- A constanter' noted; ch. 2 mismatch flagged below | R3 |
| 3 | APO-1.2 | μυσαρόν → 'abominable'; founder item 1 | `mysaros-abominable-oannes-ber` |
| 4 | APO-1.2 | Transliterated 'Annedotos'; etymology and the apkallu comparison (Reiner 1961, Borger 1974) in the rationale only | `annedotos-ber` |
| 5 | APO-1.2 | 'Erythraean Sea' (R5); ⟨Sea⟩ kept pending founder item 3 | R5 |
| 6 | APO-1.2 | 'appeared', kept distinct from Abydenus' *ἀναδῦναι* 'came up' | `phanenai-appeared-ber` |
| 7 | APO-1.4 | Literal 'mixture of fish with men/man'; plural/singular kept; *τοῖς ἄνω* explained | `ichthyos-pros-anthropon-mixis-ber` |
| 8 | APO-1.4 | As transmitted, 'a 4th Annedotos'; parallels and Schoene's emendation noted; founder item 2 | `annedoton-delta-fourth-ber` |
| 9 | SYN-3.3 | A's *τὸ δεύτερον* translated; *τὸν* (Scaliger, Dindorf) in note; referents named in note only | `syncellus-asides-in-apollodorus-ber` |
| 10 | APO-1.2, 1.11 | As transmitted; 92 vs 120 and the 3 + 13 + 12 from Abydenus and the Armenian in notes | `apollodorus-king-list-as-transmitted-ber` |
| 11 | APO-1.7 | 'explained in detail … in summary' kept | `kephalaiodos-kata-meros-exegesasthai-ber` |
| 12 | SYN-3.9 | Singular 'this' kept; most likely refers to the exposition, since Abydenus names Anodaphos | `syncellus-asides-in-apollodorus-ber` |
| 13 | APO-1.9 | Settled by the source rebuild: *[ἄρ]ξαι*, certain word, translated unmarked | R2 |
| 14 | APO-1.10 | 'flood' | R6 |
| 15 | APO-1.2 ff. | 'sars'; letter-numerals as figures (surface change); 'ruled'/'reigned' kept distinct; indirect-speech frame set once | R4; `arxai-basileusai-ruled-reigned-ber`; `apollodorus-excerpt-attribution-ber` |
| 16 | SYN-3.14 | OPEN *τὰ* noted (R11); ending translated unmarked; *μοι* = 'by me'; '…' for the run-on | `megalauchountes-chaldaika-boasters-ber`; R2; R11 |

---

## Name concordance rows (chapter 3, for the chapter-1 Editor's convention entry)

| English (this chapter) | A's spelling (as printed in `grc`) | refId | Edition / other forms |
|---|---|---|---|
| Berossus | βηρωσσὸς | APO-1.1 | Dindorf Βήρωσσος; vulgo Βηρωσσός |
| Aloros | ἄλωρον (acc.) | APO-1.1 | Arm. Alorus |
| Babylon | βαβυλῶνος (gen.) | APO-1.1 | |
| Chaldaean | χαλδαῖον (APO-1.1, 1.2, 1.8, 1.9); χαλδαϊκὰ (SYN-3.14) | | Goar Χαλδαίων at 1.1; ending abbreviated in A |
| Alaparos | ἀλάπαρον (acc.) | APO-1.2 | Dindorf's app. 'Supra Ἀλασπ-'; Arm. Alaparus |
| Amelon | ἀμήλωνα (acc. of ἀμήλων) | APO-1.2 | Abydenus ἀμήλλαρ(ος) = Amillaros; Arm. Almelon |
| Pantibiblon | παντιβίβλ(ων) (APO-1.2, 1.5); παντιβίβλων (APO-1.3, twice, once with πόλεως) | | Dindorf: 'Πανταβ- A constanter' (to recheck on image); ch. 2 draft uses 'Pantibibla' |
| Ammenon | ἀμμένωνα (acc. of ἀμμένων) | APO-1.2 | Abydenus ἀ[.]μένων |
| Oannes | ὠάνν(ην) (APO-1.2); ὠάννου (APO-1.7) | | |
| Annedotos / Annedotoi | ἀννήδωτ(ον) (APO-1.2, SYN-3.3, APO-1.4) | | double -νν-; ending abbreviated; Arm. Anidotos / Idotion |
| Erythraean Sea | ἐρυθρᾶς (APO-1.2); ἐρυθρ(ᾶς) (APO-1.4); ἐρυθρᾶς θαλάσσης (APO-1.6) | | R5 |
| Alexander (Polyhistor) | ἀλέξανδρ(ος) | SYN-3.3 | |
| Abydenus | ἀβυδηνὸς | SYN-3.3, SYN-3.9 | vulgo Ἀβυδινός |
| Megalaros | μεγάλαρον (acc.) | APO-1.3 | Arm. Amegalarus |
| Daonos | δάωνον (acc.) | APO-1.3 | Abydenus δάως = Daos; Arm. Davonus |
| Euedorachos | εὐεδώραχον (acc.) | APO-1.5 | ligature ambiguous (first look ἀεδώραχον); Goar Εὐεδώρεσχον; Abydenus εὐεδωρέχου / ἀεδώρεσχον; Arm. Edoranchus |
| Odakon | ὠδάκων | APO-1.6 | Goar Ὀδάκων; Abydenus ἀνω·δάφος = Anodaphos; Arm. Odacon |
| Amempsinos | ἀμέμψινον (acc.) | APO-1.8 | Arm. Amemphsinus |
| Laranchai | λαράγχων (gen. pl.) | APO-1.8, 1.9 | Cory Laranchae; Arm. Lancharis |
| Otiartes | ὠτιάρτην (acc.); ὠτιάρτ(ου) (gen.) | APO-1.9, 1.10 | Polyhistor names the father Ardates (POL-8.2) |
| Xisouthros | ξίσουθρον (acc.) | APO-1.10 | Arm. Xisuthrus |

**For the orchestrator:** (a) Pantibiblon (ch. 3, ch. 4) against Pantibibla (ch. 2 draft) needs one form for the book. 'Laranchai' is a Greek-plural nominative, while 'Pantibiblon' is the fossilised genitive plural (Cory's convention). The pair is inconsistent in principle, and the concordance should settle both. (b) Apollodorus is not named inside chapter 3; his name is at the end of BER-SYN-2.19 (ἀπολλόδωρ(ος)) and in BER-POL-3.1 (ἀπολλόδωρος).

---

## Source-file observations (no decision needed; for the next source rebuild)

- **BER-APO-1.2, variant at A 25,37** ('εἴρηκε' / first look 'ἔφη κ(αὶ)', `printedAgreesWithEdition: false`): the word is in BER-SYN-3.3, which prints *εἴρηκε*. The variant is attached to the wrong unit, and the `false` comes from that.
- **Dindorf loci at the end:** by the Dindorf OCR, *ὡς γίνεσθαι … ρκ´* (BER-APO-1.11) is at 72,7–8 and *Ταῦτά μοι* (BER-SYN-3.14) begins at 72,9. The source gives 72,6 and 72,7, and the chapter scope says 'Dindorf 71,4–72,7'. The collation file says APO ends at 72,8 and the next block starts at 72,9. Both need checking.
- **BER-APO-1.11 notes** carry the OPEN item for A 26,8, which belongs to BER-SYN-3.14. It is noted in both lines.
- **Πανταβ- / παντι-:** Dindorf reports that A writes *Πανταβ-* throughout. The transcription's `imageCheck` is 'cannot decide'. A recapture is suggested.
- **Translator's 1.9 question** is settled by the rebuilt source (*[ἄρ]ξαι*).

---

## Glossary changes for review

### Central glossary

- No changes made. Cross-references only: `seven-sages-apkallu-antediluvian-knowledge-bringers-acknowledgment-cross-corpus`, `adapa-apkallu-first-antediluvian-sage-paradigm-cross-corpus`, `five-antediluvian-cities-eridug-bad-tibira-larag-zimbir-shuruppag-cross-corpus` and `ziusudra-atrahasis-utnapishtim-noach-flood-survivor-name-cluster-cross-corpus` all mention Berossus, but none applies to BER-WOH. A later central bump could add BER refIds to them. That is not done here.

### Per-translation overlay (`berossus-woh/_translation-glossary.json`; chapter-3 entries staged in `work/overlay-ch3.json`)

Book-wide conventions R1–R11 and the name concordance are the chapter-1 Editor's. This chapter cites them by ruling number and does not write them. Chapter-3 entries to merge:

- `apollodorus-excerpt-attribution-ber` (claim_type: `direct`): APO-1.1
- `annedotos-ber` (claim_type: `direct`): APO-1.2, SYN-3.3, APO-1.4
- `phanenai-appeared-ber` (claim_type: `direct`): APO-1.2, SYN-3.3, APO-1.4, APO-1.6
- `mysaros-abominable-oannes-ber` (claim_type: `direct`): APO-1.2
- `annedoton-delta-fourth-ber` (claim_type: `direct`): APO-1.4
- `ichthyos-pros-anthropon-mixis-ber` (claim_type: `direct`): APO-1.4, APO-1.6
- `kephalaiodos-kata-meros-exegesasthai-ber` (claim_type: `direct`): APO-1.7
- `syncellus-asides-in-apollodorus-ber` (claim_type: `direct`): SYN-3.3, SYN-3.9
- `arxai-basileusai-ruled-reigned-ber` (claim_type: `direct`): APO-1.2, 1.3, 1.5, 1.8, 1.9, 1.10
- `apollodorus-king-list-as-transmitted-ber` (claim_type: `direct`): APO-1.2, 1.8, 1.11
- `megalauchountes-chaldaika-boasters-ber` (claim_type: `direct`): SYN-3.14

Merge note: after the merge, the chapter's `glossaryRefs` resolve only if these ids are carried over unchanged. If the chapter-1 Editor's R4 entry also wants to list the BER-APO refIds that changed to figures, they are SYN-3.3 and APO-1.2, 1.3, 1.4, 1.5, 1.8, 1.9, 1.10 and 1.11.
