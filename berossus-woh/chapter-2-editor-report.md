# Chapter 2 Editor Report

**Scope:** Abydenus' excerpt of Berossus as quoted by George Syncellus (Dindorf 69,1–70,17; A p. 25, ll. 9–34). The chapter covers the ten kings before the flood, the beings from the sea, and the flood of Sisithros, with Syncellus' lemma, aside and comment. It has 19 line objects: BER-SYN-2.1, BER-ABY-1.1–1.10, BER-SYN-2.12, BER-ABY-2.1–2.6, BER-SYN-2.19.
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-15.
**Chapter state after this pass:** `translation.status` = `editor-review`, `translation.version` = `1.0.0-rc1`. `editorial_questions[]` is cleared (29 → 0). `notes.official` is on all 19 lines; `commentary` is empty everywhere, as in the Works and Days model. `glossaryRefs` is on 15 lines.
**Overlay:** 12 chapter-2 lexical entries in `berossus-woh/work/overlay-ch2.json`, for the orchestrator to merge into `berossus-woh/_translation-glossary.json`. Per the brief, the book overlay was not written.
**Book conventions:** this pass refers to the house rulings R1–R11 of `work/house-rulings.md`. The chapter-1 Editor writes their entries. They are cited here as `{R1}-ber` … `{R11}-ber` and `{names}-ber` (the name concordance), and are not put in any `glossaryRefs`.
**Not modified:** the central glossary (6.5.0), `source-grc-2.json`, `_meta.json`, and chapters 1, 3 and 4.

**Surface (`i18n.en`) changes, each governed by an entry or a ruling:**

| Line | Draft | Now | Governing |
|---|---|---|---|
| SYN-2.1 | From the [writings] of Abydenus | From the writings of Abydenus | `{R2}-ber` (square brackets are reserved for lost text; matches BER-SYN-1.1) |
| ABY-1.2 | put about an account […] himself, that God would | put about an account concerning himself, that the god would | `{R2}-ber` ([.]π[.]ρ = ὑπέρ, identity not in doubt); `{R7}-ber`; `poimen-shepherd-of-the-people-ber` |
| ABY-1.3 | ten sars | 10 sars | `{R4}-ber` |
| ABY-1.4 | three thousand six hundred years, a neros six hundred, a sossos sixty | 600 and 3,000 years, a neros 600, a sossos 60 | `{R4}-ber` (figures; A's order kept) |
| ABY-1.5 | Alaparos […] three sars; … Amillaros … thirteen | Alaparos ruled 3 sars; … Amellaros … 13 | `{R2}-ber` ([..]ξ[..] = ἄρξαι); `{names}-ber` (A's ἀμήλλαρος); `{R4}-ber` |
| ABY-1.6 | A[…]menon … twelve | Ammenon … 12 | `{R2}-ber`; `{R4}-ber` |
| ABY-1.7 | eighteen | 18 | `{R4}-ber` |
| ABY-1.8 | ten sars; … four double-formed [beings] …; Anementos | 10 sars; … 4 beings of double nature …; Amementos | `diphyes-double-nature-ber`; `{R4}-ber`; `{names}-ber` (A's ἀμήμεντος) |
| ABY-1.9 | Euedoreschos | Euedorechos | `{names}-ber` (A's εὐεδωρέχου) |
| ABY-1.10 | ten in all; … one hundred and twenty sars | 10 in all; … 120 sars | `{R4}-ber` |
| ABY-2.1 | After Euedoreschos …; the fifteenth of Daisios | After Aedoreschos …; the 15th of Daisios | `{names}-ber` (A's ἀεδώρεσχον); `{R4}-ber` |
| ABY-2.2 | the City of the Sun | the city of the sun | `writings-hidden-in-sippara-ber` (matches BER-POL-9.2) |
| ABY-2.3 | what came from God | what came from the god | `{R7}-ber`; `katelambane-ta-ek-tou-theou-ber` |
| ABY-2.5 | make [him] vanish | make ⟨him⟩ vanish | `{R2}-ber` (word the sense requires, A has μέν); `aphanizo-make-vanish-ber` |
| ABY-2.6 | the vessel in Armenia | the boat in Armenia | `{R6}-ber` (πλοῖον 'boat'); `ploion-amulets-armenia-ber` |
| SYN-2.19 | the Mosaic [account] | the Mosaic account | `{R2}-ber` |

All other English is the Translator's draft, unchanged: ABY-1.1, SYN-2.12, ABY-2.4, and the rest of each line listed above. The Translator's construals of ABY-2.4 (Dindorf's sense of the bird sentence, πείρην for A's περιήν) and of SYN-2.19 ('Kronos' for A's χρόνον) already followed R1.

---

## Speculative entries requiring sign-off

**None.** I created no `claim_type=speculative` entry. The 12 entries are 11 `direct` and 1 `inferred` (`katelambane-ta-ek-tou-theou-ber`). There is therefore no speculative gate on the status.

**Speculative project readings recorded in rationales only.** These are listed for audit under R7. None of them appears in any English line or in any `notes.official`. Each is labelled in its rationale as the project's reading, as speculative, and as not founded on the dictated Messages, which do not name Berossus, Oannes or the flood hero:

- `hemidaimon-demigod-ber`: the Oannes-type figures read as human instructors, not hybrid gods.
- `diphyes-double-nature-ber`: the 'double nature' read as a man in a garment or suit. The rationale separates this from the mainstream observation that Neo-Assyrian art shows apkallū wearing fish-cloaks (Wiggermann 1992).
- `kronos-foretells-the-rain-ber`: the warning god read in the light of the canon's flood account.
- `aphanizo-make-vanish-ber`: the hero's removal 'from among men' read as a human taken away by the Elohim.

**Recommendation:** the founder may keep these four rationale sentences as the audit trail or strike them. If any of them is ever moved into a reader-facing note, it needs its own `speculative` entry and sign-off by name.

---

## Items needing a founder decision

### 1. Name forms: A's spelling against the R3 list (`{names}-ber`)

**Issue:** R3 says to transliterate "from the excerpt's own Greek spelling … (as each excerpt writes)", but its list gives "Amillaros", which is Dindorf's *Ἀμίλλαρος*. A writes *ἀμήλλαρ(ος)*, with η. I followed the principle and wrote **Amellaros**. For the same reason the English now has **Amementos** (A *ἀμήμεντος*, image supports μ; Dindorf *Ἀνήμεντος*), **Euedorechos** at 1.9 (A *εὐεδωρέχου*, no σ) and **Aedoreschos** at 2.1 (A *ἀεδώρεσχον*). It also keeps Sisouthros at 1.10 beside Sisithros at 2.1–2.4, as R3 already directs. Each note gives the usual form.
**Options considered:** (A) A's spellings throughout, as done; (B) the R3 list and Dindorf's forms (Amillaros, Anementos, Euedoreschos at both places).
**Why escalating:** the two parts of R3 conflict at one name, and the orchestrator merges the concordance. **Recommendation:** keep (A). If the founder prefers (B), the change is four words, and the notes already carry the usual forms.

### 2. Lost letters translated unmarked under R2

**Issue:** three places in A have letters lost round a surviving one. At 1.2 *[.]π[.]ρ* → ὑπέρ 'concerning'. At 1.5 *[..]ξ[..]* → ἄρξαι 'ruled'. At 1.6 *ἀ[.]μένων* → Ammenon. In each place only one word fits the gap and the construction, so under R2 the English translates it unmarked and the note names the restoration. The Translator had left all three as […].
**Recommendation:** ship. The source keeps the gaps as gaps, so the restoration is visible in the Greek and the note.

### 3. ABY-2.3 *κατελάμβανε τὰ ἐκ τοῦ θεοῦ* (`katelambane-ta-ek-tou-theou-ber`, `inferred`)

**Issue:** the English is literal ('what came from the god overtook him'). The note takes 'the things from the god' to be the foretold rains. Cory reads 'inspired by God', and Goar's Latin makes Sisithros guess the god's decrees.
**Recommendation:** ship as `inferred`. The English does not commit to my reading.

### 4. ABY-1.5 'a second Annedotos' and the chapter-3 rendering (`annedotos-beings-from-the-sea-ber`)

**Issue:** chapter 2 takes *δεύτερον* with the noun ('a second Annedotos'), with Goar, Müller and Cory. Syncellus' summary of the same passage in chapter 3 (BER-SYN-3.3, *τὸ δεύτερον ἀννήδωτον*) is drafted adverbially there: 'an Annedotos … the second time'. The Greek allows both readings in both places.
**Recommendation:** keep chapter 2. Have the chapter-3 Editor either align with it or note in chapter 3 that the two Greek phrases differ (*τὸ δεύτερον* is more naturally adverbial).

### 5. 'the city of the sun' (`writings-hidden-in-sippara-ber`)

**Issue:** I lower-cased the draft's 'City of the Sun' to match the chapter-1 draft at BER-POL-9.2 ('the city of the sun, Sippara').
**Recommendation:** the chapter-1 Editor keeps lower case at POL-9.2. If chapter 1 capitalises instead, chapter 2 should follow.

### 6. Older witnesses for the flood passage: an open check under the oldest-witness rule

**Issue:** Dindorf's apparatus notes that ABY-2.1–2.6 is also quoted from Abydenus by Eusebius, *Praeparatio Evangelica* 9.12, and by Cyril of Alexandria, *Against Julian* I. A (1021) is the only manuscript of Syncellus, but the *Praeparatio*'s manuscript tradition may reach back before 1021. That would make Eusebius, not A, the oldest witness for these six sentences. Neither quotation has been collated, and the SYN-2.12 note says so.
**Recommendation:** before sign-off, record this in the source file and the sign-off package as an open check (`library-sources.md`). Collate PE 9.12 from a public-domain edition at least. Several OPEN places (t23, t24, t27, 2.4 *περιήν*, 2.5 *μέν*) may be settled by that witness.

### 7. SYN-2.19 *χρόνον*: the premise of R1 at this place

**Issue:** the draft said Dindorf prints *Κρόνον*. He does not. His text keeps A's *χρόνον* (70,16), and Goar's Latin translates it literally ('coaevum Noe … tempus denotat'), making Syncellus say that Abydenus 'marks a time' for Noah. R1 rules that the sense needs *Κρόνον*, and I have applied it: the genitive *τοῦ Κρόνου* that follows and Abydenus' *Κρόνος* at 2.1 make Kronos the giver of the oracle. The note now reports A, Dindorf and Goar accurately.
**Options considered:** (A) 'Kronos' per R1, as done; (B) 'time', with Dindorf and Goar ('says that a time was given by oracle to Noah').
**Why escalating:** R1 was drafted on the Translator's statement that Dindorf emends, so the founder should confirm the ruling knowing that no edition in hand does. **Recommendation:** keep (A).

---

## Unresolved editorial questions

**None remain in the chapter file.** All 29 were resolved:

| # | refId | Resolution | Entry / ruling |
|---|---|---|---|
| 1 | ABY-1.2 | OPEN r18: 'he says' (printed λέγ(ει)) kept; λέγεται in note | `{R1}-ber`, `{R11}-ber` |
| 2 | ABY-1.2 | [.]π[.]ρ = ὑπέρ, 'concerning', unmarked | `{R2}-ber` |
| 3 | ABY-1.2 | ὁ θεός 'the god' | `{R7}-ber`, `poimen-shepherd-of-the-people-ber` |
| 4 | ABY-1.4 | sar/sars, neros/neroi, sossos/sossoi; figures; A's order '600 and 3,000' | `{R4}-ber` |
| 5 | ABY-1.5 | [..]ξ[..] = ἄρξαι, 'ruled', unmarked | `{R2}-ber` |
| 6 | ABY-1.5 | Amellaros (A); Pantibibla; Πανταβ- report and Bad-tibira in note | `{names}-ber`; founder item 1 |
| 7 | ABY-1.5 | 'a second Annedotos'; adverbial reading in note | `annedotos-beings-from-the-sea-ber`; founder item 4 |
| 8 | ABY-1.5 | 'demigod'; ὠάννην (acc.) noted | `hemidaimon-demigod-ber`, `{R7}-ber` |
| 9 | ABY-1.6 | Ammenon, unmarked | `{R2}-ber`, `{names}-ber` |
| 10 | ABY-1.8 | '4 beings of double nature' (= POL-4.1) | `diphyes-double-nature-ber` |
| 11 | ABY-1.8 | Euedokos, Eneugamos, Eneuboulos, Amementos (A) | `{names}-ber`; founder item 1 |
| 12 | ABY-1.9 | Euedorechos (A); Anodaphos as one name; ellipsis kept | `{names}-ber`, `annedotos-beings-from-the-sea-ber` |
| 13 | ABY-1.10 | μ[..] marked […]; 'others too' (τοί); Sisouthros as written | `{R2}-ber`, `{R11}-ber`, `{names}-ber` |
| 14 | ABY-2.1 | Aedoreschos (A) | `{names}-ber` |
| 15 | ABY-2.1 | OPEN t23: τὸ δή, 'This, then, Kronos foretells'; ᾧ δή in note | `kronos-foretells-the-rain-ber`, `{R11}-ber` |
| 16 | ABY-2.1 | 'Kronos' (Ea in note); 'Daisios'; 'a great quantity of rain'; '15th' | `kronos-foretells-the-rain-ber`, `{R4}-ber` |
| 17 | ABY-2.2 | 'everything that had to do with writings' | `writings-hidden-in-sippara-ber` |
| 18 | ABY-2.2 | 'the city of the sun'; Sippara (A σιππάροισιν) | `writings-hidden-in-sippara-ber`, `{names}-ber`; founder item 5 |
| 19 | ABY-2.3 | OPEN t24 μιν; 'what came from the god overtook him' | `katelambane-ta-ek-tou-theou-ber`, `{R7}-ber`, `{R11}-ber`; founder item 3 |
| 20 | ABY-2.4 | περιήν → 'trial' (πείρην). The `grc` field is the reading of record; the former 'ours' πείρην is now `firstLookReading` | `{R1}-ber`, `bird-trial-abydenus-ber` |
| 21 | ABY-2.4 | bird-sentence grammar: Dindorf's sense, A's forms in note | `{R1}-ber`, `bird-trial-abydenus-ber` |
| 22 | ABY-2.4 | ἐπ' αὐτήν 'after it'; ἑταῖραι undecided, in note | `bird-trial-abydenus-ber` |
| 23 | ABY-2.5 | OPEN t27 τισί, εὐτύχεεν as printed | `bird-trial-abydenus-ber`, `{R11}-ber` |
| 24 | ABY-2.5 | 'make ⟨him⟩ vanish'; μιν (Dindorf) in note; θεοί 'the gods' | `aphanizo-make-vanish-ber`, `{R2}-ber`, `{R7}-ber` |
| 25 | ABY-2.6 | πλοῖον 'boat'; amulets wording kept; ἐπιχωρίοις is the `grc` of record (image supports) | `ploion-amulets-armenia-ber`, `{R6}-ber` |
| 26 | SYN-2.19 | χρόνον → 'Kronos' (Dindorf keeps χρόνον; Goar 'tempus') | `{R1}-ber`, `kronos-foretells-the-rain-ber`; founder item 7 |
| 27 | SYN-2.19 | OPEN t32: 'gave an oracle'; Heb 11:7 in note | `chrematizo-gave-an-oracle-ber`, `{R11}-ber` |
| 28 | SYN-2.19 | Xisithros as written | `{names}-ber` |
| 29 | SYN-2.19 | polemic kept at full strength; OPEN t36 γενομένου | `syncellus-polemic-vocabulary-ber`, `{R11}-ber` |

---

## Source-file issues (for the source owner; no edit made)

- **Notes and variants attached to the wrong line in `source-grc-2.json`:**
  - The OPEN r18 note sits on ABY-1.1 as well as ABY-1.2; it belongs to 1.2.
  - The *διφυεῖς* variant (A 25,16) sits on ABY-1.7; it belongs to 1.8.
  - The *Εὐεδωρέσχου* variant (A 25,18) sits on ABY-1.8; it belongs to 1.9.
  - The *Εὐεδώρεσχον* and *ᾧ δή* variants and the OPEN t23 note sit on SYN-2.12; they belong to ABY-2.1.
  - The *ὅ τι* variant sits on ABY-2.1; it belongs to 2.2.
  - The OPEN t24 note is repeated on ABY-2.4, and the OPEN t27 note on ABY-2.4; they belong to 2.3 and 2.5.

  Each note in the chapter is written on the correct line.
- **Contradictory statements about t23:** the variant on SYN-2.12 has `printedAgreesWithEdition: true` against Dindorf's *ᾧ δή*, and its `imageCheck` "supports the transmitted reading". But ABY-2.1 prints *τὸ δή*, and the OPEN note says "not in crop". The `printedAgreesWithEdition` flag was evidently computed against the SYN-2.12 line. The chapter note treats t23 as OPEN.
- **ABY-2.1 *ιε´*:** the image check notes "looks τε". The printed *ιε´* agrees with Dindorf's explicit report of A ('ιε΄ A'), so I made no change. Worth a look on the next image pass.

---

## Open image checks (no decision needed)

- **A (Gallica):**
  - 25,10 *λέγ(ει)* / *λέγεται* (r18)
  - 25,18 the word after *μεθ' ὃν*
  - 25,21 *τὸ* / *ᾧ* / *τῷ δή* (t23; not in crop)
  - 25,24 *μιν* / *μήν* (t24)
  - 25,25 *ἐπεί τε ὧν*
  - 25,26 *ὅκῃ καθορμίσονται* division
  - 25,27 *τισί* / *τῇσι* (t27; not in crop), *ἕτεραι* / *ἑταῖραι*, *εὐτύχεεν*
  - 25,30 *κεχρηματικέναι* (t32)
  - 25,32 *γενομένου* (t36)
  - 25,13 ff. *παντιβίβλ-* against Dindorf's *Πανταβ-* report
  - 25,14 *ἀννήδωτον* (letters look *αμμηλωτ*)
  - 25,17 *εὐ-/αε-* in *εὐέδωκος*
- **Eusebius, PE 9.12 and Cyril, *Against Julian* I:** collation for ABY-2.1–2.6 (founder item 6).
- **Jacoby numbering (O5):** the notes cite FGrH 685 only in general; no fragment numbers were assigned.

---

## Name forms in chapter 2 (rows for the `{names}-ber` concordance)

| refId | A's spelling (as printed) | English | Dindorf | Other excerpts / note |
|---|---|---|---|---|
| SYN-2.1 | ἀβυδηνοῦ | Abydenus | Ἀβυδηνοῦ | author; usual English form |
| SYN-2.1, ABY-1.1 | χαλδαίων | Chaldaeans | Χαλδαίων | usual English form |
| ABY-1.2 | ἄλωρ(ον) | Aloros | Ἄλωρον | Apollodorus ἄλωρον (APO-1.1) |
| ABY-1.5 | ἀλάπαρον | Alaparos | Ἀλάπαρον | APO-1.2 ἀλάπαρον |
| ABY-1.5 | ἀμήλλαρ(ος) | Amellaros | Ἀμίλλαρος | APO-1.2 ἀμήλωνα (Amelon); R3 list "Amillaros" (founder item 1) |
| ABY-1.5–1.8 | παντιβίβλ(ων) (gen.); ἐκ πόλε(ως) παντιβίβλ(ων) | Pantibibla | Παντιβίβλων ('Πανταβ- A constanter') | APO Pantibiblon; ch. 4 Pantibiblon; = Bad-tibira |
| ABY-1.5 | ἀννήδωτον | Annedotos | Ἀννήδωτον | APO-1.2, 1.4; image letters unclear |
| ABY-1.5 | ὠάννην (acc. for dat.) | Oannes | Ὠάννῃ | POL-3.1 etc. |
| ABY-1.6 | ἀ[.]μένων | Ammenon | Ἀμμένων | APO-1.2 ἀμμένωνα |
| ABY-1.7 | μεγάλαρ(ος) | Megalaros | Μεγάλαρος | APO-1.3 μεγάλαρον |
| ABY-1.8 | δάως | Daos | Δάως | APO-1.3 δάωνον (Daonos); = Dumuzi |
| ABY-1.8 | εὐέδωκος (εὐ-/αε- ambiguous) | Euedokos | Εὐέδωκος | |
| ABY-1.8 | ἐνεύγαμος | Eneugamos | Ἐνεύγαμος | |
| ABY-1.8 | ἐνεύβουλος | Eneuboulos | Ἐνεύβουλος | |
| ABY-1.8 | ἀμήμεντος | Amementos | Ἀνήμεντος | Cory 'Anementus' |
| ABY-1.9 | εὐεδωρέχου (gen.) | Euedorechos | Εὐεδωρέσχου | APO-1.5 εὐεδώραχον (Euedorachos); = Enmeduranki |
| ABY-1.9 | ἀνω· δάφος | Anodaphos | Ἀνώδαφος | A divides the word |
| ABY-1.10 | σίσουθρος | Sisouthros | Σίσουθρος | |
| ABY-2.1 | ἀεδώρεσχον (acc.) | Aedoreschos | Εὐεδώρεσχον | same king as 1.9 |
| ABY-2.1, 2.3, 2.4 | σίσιθρ(ος), σίσιθρος, σίσιθρον | Sisithros | Σίσιθρος | POL/APO ξίσουθρος (Xisouthros) |
| ABY-2.1 | κρόν(ος) | Kronos | Κρόνος | POL-9.1 κρόνον |
| ABY-2.1 | δ[αι]σίου | Daisios | Δαισίου (vulgo Δεσίου) | POL-9.1 δαισίου |
| ABY-2.2 | ἡλίου π(όλει) | the city of the sun | Ἡλίου πόλει | POL-9.2 'the city of the sun' |
| ABY-2.2 | σιππάροισιν (dat. pl.) | Sippara | Σισπάροισιν | POL-9.2 σιππάροις; POL-13.1, 14.2 σισπάρων |
| ABY-2.3 | ἀρμενίης | Armenia | Ἀρμενίης | |
| ABY-2.6 | ἀρμενίηι | Armenia | Ἀρμενίῃ | |
| SYN-2.19 | χρόνον (for Κρόνον); κρόν(ου) | Kronos | χρόνον (unemended); Κρόνου | R1; Goar's Latin *tempus* |
| SYN-2.19 | νῶε | Noah | Νῶε | |
| SYN-2.19 | ξισίθρωι | Xisithros | Ξισίθρῳ | Syncellus' own form |
| SYN-2.19 | μωσαϊκὰ | Mosaic | Μωυσαϊκὰ | adjective |
| SYN-2.19 | ἀπολλόδωρ(ος) | Apollodorus | Ἀπολλόδωρος | author; usual English form |

---

## Glossary changes for review

### Central glossary

- No changes made. **Recommendation for the orchestrator:** at the next central bump, add BER-ABY-2.4 and BER-ABY-2.5 to `bird-test-flood-narrative-cross-corpus-gilgamesh-genesis-qur-an` `appliesTo`. Optionally add BER-ABY-1.10, 2.1, 2.3–2.5 and SYN-2.19 to `ziusudra-atrahasis-utnapishtim-noach-flood-survivor-name-cluster-cross-corpus`, whose rationale already lists Xisouthros. Both are minor bumps with no semantic change.

### Per-translation overlay (`berossus-woh/_translation-glossary.json`, to be merged from `work/overlay-ch2.json`)

Added, chapter-2 lexical decisions:
- `poimen-shepherd-of-the-people-ber` (claim_type: `direct`)
- `annedotos-beings-from-the-sea-ber` (claim_type: `direct`)
- `hemidaimon-demigod-ber` (claim_type: `direct`)
- `diphyes-double-nature-ber` (claim_type: `direct`)
- `kronos-foretells-the-rain-ber` (claim_type: `direct`)
- `writings-hidden-in-sippara-ber` (claim_type: `direct`)
- `katelambane-ta-ek-tou-theou-ber` (claim_type: `inferred`)
- `bird-trial-abydenus-ber` (claim_type: `direct`)
- `aphanizo-make-vanish-ber` (claim_type: `direct`)
- `ploion-amulets-armenia-ber` (claim_type: `direct`)
- `chrematizo-gave-an-oracle-ber` (claim_type: `direct`)
- `syncellus-polemic-vocabulary-ber` (claim_type: `direct`)

Referenced, not written (chapter-1 Editor): `{R1}-ber` … `{R11}-ber`, `{names}-ber`.

### Notes for the other chapter Editors

- **Chapter 1:** keep 'the city of the sun' lower case at POL-9.2 (item 5). 'Of double nature' for *διφυεῖς* at POL-4.1 is now shared with ABY-1.8.
- **Chapter 3:** SYN-3.3 'the second time' against ABY-1.5 'a second Annedotos' (item 4). The chapter-3 draft spells out letter-numerals in words ('ten sars', 'eighteen sars'), against R4.
