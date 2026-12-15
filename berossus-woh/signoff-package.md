# berossus-woh — sign-off package (2026-12-15)

**Book:** Berossus, *Babyloniaca*, fragments on the kings before the flood: Oannes, the ten kings and the flood of Xisouthros.
**Status:** all four chapters `awaiting-human`, version `1.0.0-rc1`. Nothing is committed. Working tree: `scratchpad/wt-dl/berossus-woh/`.
**Pipeline:** source → Translator → Editor → Reviewer (independent) → Editor revision round → this package. Each chapter carries its `reviewerReport` and a `revisionsAfterReview` log. The editor reports (`chapter-N-editor-report.md`) are the pre-review record. Where they differ from the revision logs, the logs win.

## What the book is

| Ch. | Excerpt | Witness | Units | Notes |
|---|---|---|---|---|
| 1 | Alexander Polyhistor's Berossus: Oannes, the creation by Belos, the ten kings, the flood of Xisouthros | A = Paris gr. 1711 (dated 1021), the only Greek manuscript of Syncellus here | 49 (47 Berossus + 2 Syncellus) | 48 |
| 2 | Abydenus (Ionic): the kings, the beings from the sea, Sisithros' flood, the birds, the ship in Armenia; Syncellus' asides | A | 19 | 19 |
| 3 | "Apollodorus": the ten kings and the Annedotoi; Syncellus' asides | A | 14 | 13 |
| 4 | Polyhistor's ten kings, lost in Greek, from the Armenian Eusebius through the Latin of Mai & Zohrab 1818 (Müller FHG II 499). **Translation only, labelled.** | Armenian version via Latin | 28 | 24 |

Every excerpt is printed under its excerptor's name; nothing is presented as "Berossus wrote".

## The text of A, and how sure we are

- Two blind readers worked on full-width strips, and every disagreement was settled on the image (`work/A-final.json`, `adjudication-1.md`).
- The result was collated with Dindorf 1829 and with Schoene and Müller where Dindorf's scan lacks pp. 54–55 (`work/collation-dindorf.md`).
- Recapture at about twice the resolution, then a **blind forced choice** at 65 places: the readings were normalised and shuffled, with no source labels. This confirmed 34 of the 45 third looks that had gone to Dindorf and reversed 4 of them (ταῖς, πεζῆι, ἀεδώρεσχον, μιν). It also changed 3 recapture readings: φύειν, ἐλθεῖν, χαλδαϊκὰ.
- Orchestrator image rechecks during review:
  - 25,21: A reads **τὸ δὴ**, not τῷ.
  - 25,22: δ[.]σίου, a single illegible letter, so the [αι] restoration was withdrawn.
  - 19,26: β with no thousands stroke.
  - 19,11: ὀμόρκα, no ω visible (medium confidence).
  - 25,39: παντι-, not Dindorf's "Πανταβ-".
- **Caveat for the record:** these are AI readings of a faint black-and-white microfilm. Many single places rest on medium or low confidence. **16 places remain OPEN**; each is listed in the source unit notes and the chapter notes.
- **Notation:**
  - Letters lost in A and restored from the editions are bracketed [αβ]. Seven places were silently filled before review and are now marked.
  - ⟨ ⟩ is not used in the Greek.
  - The variant entries give Dindorf's reading, our first-look reading, and whether the printed text agrees with Dindorf.

## Review outcome

| Ch. | Lines: approve / revise / flag | Glossary: approve / revise / flag | Lens leakage | Revisions applied after review |
|---|---|---|---|---|
| 1 | 41 / 7 / 1 | 20 / 6 / 2 | 0 | 31 |
| 2 | 12 / 5 / 2 | 20 / 2 / 1 | 0 | 13 |
| 3 | 7 / 6 / 1 | 18 / 2 / 1 | 0 | 16 |
| 4 | 20 / 8 / 0 | 13 / 2 / 0 | 0 | 11 |

Every "revise" verdict has been applied. The flags are the decisions below.

**Glossary:** a per-book overlay, `_translation-glossary.json` v1.0.0, with 60 entries: 58 `direct`, 2 `inferred`, 0 speculative. The central glossary is untouched.

**Project readings:** four labelled project-reading sentences exist, and only inside glossary rationales. They are in the Oannes teaching, hybrids, beheading and disappearance entries. Each now cites an exact Message locus (TBWTT 2:2, 2:22, 2:26–27, 2:32; ETTMTTP 2:50; TBWTT 3:129). No Wheel of Heaven vocabulary appears in any English line or note.

## Decisions for the founder

Recommendations come first; a plain "ok" accepts them all.

**Rules set by the orchestrator (overturn any):**

1. **R1, the intended word for nonsense in A.** Three places:
   - 14.2: A's σκοτίζοντας "darkening" becomes **"founding"** (κτίζοντας, Scaliger).
   - SYN-2.19: χρόνον becomes **"Kronos"**. No edition prints Κρόνον, but τοῦ Κρόνου follows in the same sentence.
   - ABY-2.4: περιῆν is translated by sense, as πείρην.

   Recommendation: keep. Each has a full note.
2. **R2 as amended.** Ordinary Greek ellipsis is unmarked. ⟨ ⟩ appears only for a word A leaves out or a supplied unit (7.1 "2 ⟨thousand⟩"; ABY-2.5 "⟨him⟩", supported by Eusebius' μιν).
3. **R3, names in A's spelling with Greek -os endings.** Belos, Xisouthros, Amellaros, Amementos, Euedorechos and others. Chapter 4 keeps its witness's Latin forms (Alorus … Xisuthrus).
4. **R5 "Erythraean Sea"; R7 "the god" in lower case.**
5. **R9, speaker tags.** Syncellus' frame sentences, which speak about Polyhistor in the third person, are tagged "Syncellus (frame)".

**Readings:**

6. **12.2 παρ' αὐτόν**, "he was going to him", is kept over the editors' καὶ γάρ. The image, Schoene's report of the codex and the blind check all give παρ'. *Keep A.*
7. **14.1 "Korkyraeans"** (A) is kept, rather than the editors' Kordyaeans: a name, so R3 applies. *Keep.*
8. **APO-1.2 "the abominable Oannes"** for μυσαρόν, rather than Cory's "Musaros" as a name. It is probably Syncellus' own insertion, and the note says so. *Keep.*
9. **APO-1.4 "a 4th Annedotos"**: A's δ´ with a singular noun. *Keep; or "a fourth" if ordinals should be words.*
10. **4.6, Omorka.** A's ὀμόρκα gives 301, the value of σελήνη "moon". The note says so and claims no novelty, because Scaliger's Ὁμόρκα may rest on the same sum. It is not used as evidence for the reading. *Keep.*
11. **ABY-2.3 κατελάμβανε τὰ ἐκ τοῦ θεοῦ**: the English is literal; the reading as "the foretold rains" is in the note only (`inferred`). *Keep.*
12. **Chapter 4:**
    - "a neros and a sossos of some sort" (*nescio quem*).
    - Lanchara.
    - "Assyrians", as the version says.
    - Figures as transmitted, not Karst's emendations.
    - Müller's brackets and glosses go to notes, not the English.

    *Keep.*

**Style:**

13. **ἄνθρωπος → "men"** throughout. Switching to "humans" would be one pass over the whole book. *Keep for this release.*
14. **Place names.** Pantibiblon is the transmitted genitive, Laranchai a rebuilt nominative, and chapter 4 has Lanchara. *Keep as they stand; unify later if wanted.*

**Scope:**

15. **SYN-3.14** ends mid-sentence ("…"). The sentence continues on A p. 26 l. 9, and extending it needs one more transcribed line. *Leave for the next source pass.*

## Open checks (to record and come back to, not blocking)

- **O4:** Matenadaran 2679 (981), an abridged Armenian text that opens with the ten kings: not edited or online.
- **O5:** Jacoby FGrH 680/685 and BNJ fragment numbers for the refIds. The refIds are provisional.
- **Eusebius, *Praeparatio Evangelica* 9.12** (printed by Schoene), **Cyril, *Against Julian* I**, and the **Armenian Chronicle** (Karst) for the Abydenus flood passage (ABY-2.1–2.6): not yet collated. A remains the copy text, as the oldest Syncellus witness. It is still to be checked whether a PE manuscript older than 1021 carries book 9.
- **Chapter 4:** Aucher 1818 and Petermann (Schoene 1875) are not collated. Mai's notes (1)–(8) are verified on the Müller page images.
- **De Breucker, BNJ 680:** not consulted (Omorka/isopsephy, Apollodorus).
- **Upstream (Mesopotamian) parallels** are not part of this book.

## After sign-off

- Set reviewer and reviewedAt, version 1.0.0, status `stable`.
- Release the overlay as v1.0.0.
- Fix the catalog entry and docs (D8/O7: name the witness, not just the editions).
- Then the publish recipe: data-library, www/api submodules, HF/Kaggle dataset, content page, OG card, www pushed last.
- Gallica images are never published; only our transcription is.
