# Chapter 1 Editor Report

**Scope:** Berossus, Babyloniaca 1–2, as excerpted by Alexander Polyhistor and quoted by George Syncellus (49 sentence units, BER-SYN-1.1 to BER-SYN-1.49). The copy text is Paris, BnF grec 1711 (A, dated 1021).
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-15, under the book-wide house rulings R1–R11 (`work/house-rulings.md`).
**Chapter state after this pass:** `translation.status` = `editor-review`; `translation.version` = `1.0.0-rc1`; `editorial_questions[]` cleared (48 → 0); `notes.official` on 48 lines (all except BER-POL-4.4); `glossaryRefs` on all 49 lines; `commentary` empty on every line (R10, as in the Works and Days model); speaker "Alexander Polyhistor" added at BER-POL-6.4, 7.1 and 8.1 (R9).
**Overlay:** 28 entries in `berossus-woh/work/overlay-ch1.json`, for the orchestrator to merge into `berossus-woh/_translation-glossary.json` v1.0.0. Of these, 12 are the book-wide conventions (R1–R11 and the name concordance) and 16 are chapter-1 lexical entries. All 28 are `direct`. The overlay file itself was not written.
**Not modified:** the central glossary (6.5.0), `source-grc-1.json`, `_meta.json` and chapters 2–4.

**Surface (`i18n.en`) changes. There are ten, and an entry governs each:**

| Line | Draft | Now | Entry |
|---|---|---|---|
| POL-2.5 | …men of other races… | …men of other nations… | `alloethneis-without-order-ber` |
| POL-3.5 | …plunged back into the sea… | …went down again into the sea… (keeps the verb shared with the setting sun) | `amphibion-went-down-ber` |
| POL-4.5 | …the temple of Bel. | …the temple of Belos. | `r3-character-names-greek-forms-ber` |
| POL-4.6 | …thalassa, 'sea', and by isopsephy selēnē, 'moon'. | …thalassa, 'sea'; and by isopsephy, selēnē, 'moon'. | `omorka-thalatth-isopsephy-ber` |
| POL-5.1 | Bel came… | Belos came… | `r3-character-names-greek-forms-ber` |
| POL-6.1 | And Bel, whom… | And Belos, whom… | `r3-character-names-greek-forms-ber` |
| POL-6.2 | And Bel, seeing… | And Belos, seeing… | `r3-character-names-greek-forms-ber` |
| POL-6.3 | And Bel also… | And Belos also… | `r3-character-names-greek-forms-ber` |
| POL-9.2 | …living creatures, winged and four-footed… | …creatures, winged and four-footed… | `zoon-creature-ber` |
| POL-14.2 | …darkening many cities… | …founding many cities… (A's σκοτίζοντας; R1) | `r1-copy-text-a-as-printed-ber` |

The rest of the English is the Translator's draft, unchanged.

---

## Speculative entries requiring sign-off

**No entry is `speculative`.** Every entry's `wohChoice` is the English rendering, and each rendering is literal or a dictionary sense. So all 28 entries are `direct`, as in the Works and Days model.

**Lens content to sign off by name.** House ruling R7 allows a Wheel of Heaven reading only in the apparatus, only where it is load-bearing, and never above `inferred`/`speculative`. The canon (ADR 0018) does not name Oannes, Berossus or Xisouthros. Four entry rationales therefore carry a sentence marked "Project reading, labelled (speculative, not reflected in the English or the notes)". None of these sentences appears in the English or in `notes.official`. Each is the accountability point the speculative gate is meant for, so I ask for sign-off on each by name:

### `oannes-teaching-civilizing-ber`

**Source:** γραμμάτων καὶ μαθημάτων καὶ τεχνῶν παντοδαπῶν ἐμπειρίαν … πρὸς ἡμέρωσιν … βίου (BER-POL-3.3, 3.4, 3.7)
**WoH choice:** 'practical knowledge … the civilizing of life' (standard).
**Labelled project reading:** culture-bringers from outside who teach the arts are comparanda for the canon's account that humanity received its knowledge from its makers.
**Why speculative:** the canon does not name Oannes, and the link is the project's own synthesis.
**Recommendation:** ship, labelled as is.

### `hybrid-creatures-catalogue-ber`

**Source:** the primeval hybrids (BER-POL-4.1–4.5)
**WoH choice:** word-for-word renderings.
**Labelled project reading:** catalogues of composite beings may preserve memories of early attempts at making life.
**Why speculative:** nothing in the source or the canon states this.
**Recommendation:** ship labelled, or drop the sentence. It is the weakest of the four.

### `beheading-blood-earth-humans-ber`

**Source:** BER-POL-5.3, 6.2 (humans formed from earth mixed with a god's blood; rational, sharing in divine understanding)
**WoH choice:** literal.
**Labelled project reading:** read alongside the canon's statement that humanity was made by its makers in their own image.
**Why speculative:** the canon does not mention this text.
**Recommendation:** ship, labelled as is.

### `xisouthros-disappearance-voice-ber`

**Source:** BER-POL-11.4–13.1 (Xisouthros becomes 'unseen' and goes to dwell with the gods)
**WoH choice:** literal; A's παρ' αὐτόν kept.
**Labelled project reading:** read alongside the canon's account that some humans were taken to live among the Elohim.
**Why speculative:** the canon does not name Xisouthros.
**Recommendation:** ship, labelled as is.

**Status gate:** the chapter stays at `editor-review` until these four labelled readings and the founder decisions below are confirmed.

---

## Items needing a founder decision

### 1. `BER-POL-4.6`: the isopsephy works for A's Omorka (`omorka-thalatth-isopsephy-ber`)

**Finding:** the brief asked that the note say plainly that the sums do not match. They do not, for the words the sentence seems to pair: θάλασσα = 442 and σελήνη = 301; Θαλάτθ = 350; θάλαττα = 642. But A's spelling of the woman's name gives the right total: **Ὀμόρκα = 70+40+70+100+20+1 = 301 = σελήνη**. Dindorf's Ὁμόρωκα gives 1101. The clause κατὰ δὲ ἰσόψηφον σελήνη runs parallel to Χαλδαϊστὶ μέν / Ἑλληνιστὶ δέ as a third name for the woman, so it can refer to Omorka. The note now says both things plainly. The English punctuation changes from a comma to a semicolon, so the equation is no longer tied to *thalassa*.
**Caveats:** the observation is not in Dindorf's or Müller's apparatus as read here. Later commentaries (De Breucker, BNJ 680; Verbrugghe & Wickersham) were not checked and may already make it. Dindorf reports Ὁμόρωκα for A, while our blind image check gives ὀμόρκα. The isopsephy now supports our reading.
**Recommendation:** ship. Before publication, recheck ὀμόρκα on a higher-resolution crop and look for the observation in De Breucker. If it is already published, cite it in the note.

### 2. `BER-POL-12.2`: A's καὶ παρ' αὐτόν against the editors' καὶ γὰρ αὐτόν (`xisouthros-disappearance-voice-ber`)

**Issue:** A reads 'and that … he was going to him, to dwell with the gods'. Schoene and Müller print καὶ γάρ 'for he himself was going …', and the Armenian version supports that sense. Müller calls παρ' the vulgate, and Schoene reports it for the codex.
**Options considered:** (A) A literally, as now; (B) the editors' καὶ γάρ, with A in the note; (C) leave παρ' αὐτόν untranslated.
**Why escalating:** under R1, A's words can be construed ('to him' = the god of 9.1, Kronos), so the English keeps them. But the sense is strained, and π/γ confusion is an easy scribal error.
**Recommendation:** keep (A). The note gives (B) in full.

### 3. `BER-POL-14.2`: σκοτίζοντας → 'founding' (`r1-copy-text-a-as-printed-ber`)

**Issue:** A clearly reads σκοτίζοντας 'darkening' (Goar's text). 'Darkening many cities' makes nonsense beside 're-establishing temples … founded Babylon again'. R1 says not to leave nonsense in the English, so the English gives Scaliger's κτίζοντας 'founding', unmarked because no word is missing. The note gives the transmitted form.
**Recommendation:** ship. This is the only place in chapter 1 where R1's intended-word clause changes a real Greek word.

### 4. `BER-POL-14.1`: Korkyraeans kept (`r3-character-names-greek-forms-ber`)

**Issue:** A's κορκυραίων 'Corcyraeans' (people of Corfu) is geographically absurd in Armenia. The editions print Κορδυαίων 'Kordyaeans' (Gordyene). I treated it as a name, so it falls under R3 (A's spelling kept), not under R1's intended-word clause. This is the same treatment as Sispara.
**Recommendation:** ship 'Korkyraeans'. If the founder prefers to apply R1 to names as well, 'Kordyaeans' would also be justified, and then the Sippara/Sispara decision should be reconsidered with it.

### 5. ἄνθρωπος: 'men' or 'humans', book-wide (`anthropos-men-ber`)

**Issue:** 'men' (generic) is kept, as in every chapter draft and in Cory. The cost shows at BER-POL-4.2, where generic ἀνθρώπους and gendered ἀνδρείαν both come out as 'man'.
**Why escalating:** a switch to 'humans' would be more exact, but it must be made in all four chapters at once, and the other chapters are being edited in parallel.
**Recommendation:** keep 'men' for this release. Decide on 'humans' as a single book-wide pass if wanted.

### 6. `BER-POL-7.1`: μυριάδας μγ´ καὶ β´ (`r4-units-and-numerals-ber`)

**Issue:** 120 sars = 432,000, so the β´ stands for 2 thousand, but A writes no thousands sign. The English keeps A's figure ('43 myriads of years and 2'), and the note gives the arithmetic and the Armenian 'two thousand'.
**Options:** keep as is; or render '2 ⟨thousand⟩'.
**Recommendation:** keep. A sign is missing, not a word (R2), and R4 forbids conversion in the English.

### 7. `BER-POL-3.1`: ἄφρενον 'without reason' (`aphrenon-without-reason-ber`, `r8-oannes-not-softened-ber`)

R8 already decides this item; I list it only for confirmation. The note gives J. Voss's ἄρρεν ὄν (Müller), the ἔμφρονον / ἔμφρενον correction, Schoene's report of the codex and the Armenian 'monstrous beast'.

---

## Unresolved editorial questions

**None remain in the chapter file.** All 48 are resolved:

| # | refId | Resolution | Entry |
|---|---|---|---|
| 1 | SYN-1.1 | Overlay opened. Central entries cited in notes and rationales, not extended (see Glossary changes) | `name-concordance-ber` and lexical entries |
| 2 | SYN-1.1 | Names and numerals as drafted, except Bel → Belos | `r3-…`, `r4-…`, `name-concordance-ber` |
| 3 | SYN-1.1 | 'From the writings of' (unmarked ellipsis); 'monstrous' at both places | `r2-…`, `teratodes-monstrous-ber` |
| 4 | SYN-1.1 | Gap convention as drafted = R2 | `r2-gaps-and-supplied-words-ber` |
| 5 | POL-1.1 | 'was of an age with' kept; Syncellus' ἀκμάσας paraphrase in note | — (note only) |
| 6 | POL-1.2 | '15 myriads' kept | `r4-…`, `anagraphai-records-protogonia-ber` |
| 7 | POL-1.3 | 'the first generation' kept | `anagraphai-records-protogonia-ber` |
| 8 | POL-2.1 | 'of the Babylonians' kept | `r1-…` |
| 9 | POL-2.2 | Gap kept (OPEN r01); 'vetch'; 'gongai' | `r11-…`, `r2-…`, `r1-…` |
| 10 | POL-2.3 | Both gaps kept; Dindorf's φοίνικας in note | `r2-…` |
| 11 | POL-2.5 | 'nations' replaces 'races' (surface change) | `alloethneis-without-order-ber` |
| 12 | POL-3.1 | 'creature' throughout | `zoon-creature-ber` |
| 13 | POL-3.1 | 'without reason' (A); emendations in note; founder item 7 | `aphrenon-without-reason-ber`, `r8-…` |
| 14 | POL-3.1 | 'Erythraean Sea'; OPEN t03 note | `r5-…`, `r11-…` |
| 15 | POL-3.3 | As drafted; OPEN r02 note | `oannes-teaching-civilizing-ber` |
| 16 | POL-3.4 | As drafted | `oannes-teaching-civilizing-ber` |
| 17 | POL-3.5 | 'amphibious'; 'plunged back' → 'went down again' | `amphibion-went-down-ber` |
| 18 | POL-3.6 | 'other creatures' | `zoon-creature-ber` |
| 19 | POL-3.7 | '[…] Oannes'; 'generation and polity'; 'the following account' | `r2-…`, `oannes-teaching-civilizing-ber` |
| 20 | POL-4.1 | Gap kept (OPEN r05); Dindorf's apparatus in note | `hybrid-creatures-catalogue-ber`, `r11-…` |
| 21 | POL-4.2 | Literal catalogue; 'creeping things' | `hybrid-creatures-catalogue-ber` |
| 22 | POL-4.6 | 'Omorka'; 'name' supplied as idiom; isopsephy arithmetic; founder item 1 | `omorka-thalatth-isopsephy-ber` |
| 23 | POL-4.5 | **'Belos'** (R3) at 4.5, 5.1, 6.1–6.3; 'Zeus' | `r3-…`, `belos-creation-ber` |
| 24 | POL-5.1 | 'came … destroyed' kept; the ἀφανίζω / ἀφανής echo in note | `belos-creation-ber` |
| 25 | POL-5.2 | As drafted | `belos-creation-ber` |
| 26 | POL-5.3 | As drafted; Goar's αὐτῆς / σῶμα in note | `beheading-blood-earth-humans-ber` |
| 27 | POL-6.1 | As drafted | `belos-creation-ber` |
| 28 | POL-6.2 | Ambiguity kept (OPEN r10) | `beheading-blood-earth-humans-ber`, `r11-…` |
| 29 | POL-6.3 | 'completed' | `belos-creation-ber` |
| 30 | POL-6.4 | Speaker "Alexander Polyhistor" at 6.4, 7.1, 8.1 | `r9-speaker-tags-ber` |
| 31 | POL-7.1 | Units kept, no 'thousand'; founder item 6 | `r4-…` |
| 32 | POL-8.1 | As drafted; OPEN t08 note; Müller's 'deb. Ὀτιάρτου' | `r11-…`, `name-concordance-ber` |
| 33 | POL-9.1 | 'Kronos'; Ea comparison in note | `kronos-dream-warning-ber` |
| 34 | POL-9.2 | As drafted; Sippara / Sispara as A writes them | `sippara-buried-writings-ber`, `r3-…` |
| 35 | POL-9.2 | vessel / boat / ship / ark | `r6-flood-and-ship-words-ber` |
| 36 | POL-9.2 | 'living' dropped (surface change) | `zoon-creature-ber` |
| 37 | POL-9.3 | 'having prayed' (A) | `kronos-dream-warning-ber` |
| 38 | POL-10.1 | Stades kept; Schoene's δέκα πέντε in note (the draft's statement corrected: Schoene reports πέντε for the codex) | `vessel-birds-landing-ber`, `r4-…` |
| 39 | POL-11.1 | As drafted; OPEN r14 note | `vessel-birds-landing-ber` |
| 40 | POL-11.2 | ⟨again⟩ kept | `r2-…` |
| 41 | POL-11.4 | 'disappeared' | `xisouthros-disappearance-voice-ber` |
| 42 | POL-12.2 | A literal; founder item 2 | `xisouthros-disappearance-voice-ber` |
| 43 | POL-13.1 | 'And it told them'; OPEN r16 note gives the Xisouthros alternative | `xisouthros-disappearance-voice-ber`, `r11-…` |
| 44 | POL-13.2 | 'on foot' | `r1-…` |
| 45 | POL-14.1 | 'Korkyraeans'; founder item 4 | `vessel-birds-landing-ber`, `r3-…` |
| 46 | POL-14.2 | **'founding'** under R1 (surface change); founder item 3 | `r1-…` |
| 47 | SYN-1.49 | As drafted | `teratodes-monstrous-ber` |
| 48 | POL-2.5 | 'men' kept; founder item 5 | `anthropos-men-ber` |

**Corrections to the draft's questions:**
- **Q35:** OPEN t13 concerns the verb at BER-POL-10.1 (ναυπηγήσαντα / ναυπηγησάμενον), not 9.2.
- **Q38:** Schoene *prints* δέκα πέντε and *reports* πέντε for the codex. Müller notes 'fifteen' for Eusebius.

---

## Open checks (no decision needed; image checks before publication)

- **A, f24 (p. 19, l. 11):** ὀμόρκα against Dindorf's report ὁμόρωκα (founder item 1).
- **OPEN places in A:** r01 (2.2), t03 (3.1), r02 (3.3), r05 (4.1), r10 (6.2), t08 (8.1), t13 (10.1), r14 (11.1), r16 (13.1). Each has a one-line note.
- **O5:** refIds follow Müller's paragraphs and are not yet checked against Jacoby FGrH 680.
- **Not consulted in this pass:** Verbrugghe & Wickersham 1996; De Breucker, BNJ 680 commentary. No note cites them.

---

## For the orchestrator

1. **Merge.** `work/overlay-ch1.json` holds the 12 book-wide entries and 16 chapter-1 entries. For the book-wide entries (`r1-` … `r11-`, `name-concordance-ber`), `appliesTo` already includes chapters 2–4. Those refIds were computed from the chapter files and sources: names, units, the Erythraean Sea, flood and ship words, gods, Oannes and the Annedotoi, speaker tags, gap marks, OPEN notes, and A–edition divergences. The chapter 2–4 editors cite R1–R11 by number. Their reports map onto these ids one to one: R*n* → `r<n>-…-ber`. `r10-notes-official-commentary-empty-ber` applies to all 110 lines but is deliberately left out of the lines' `glossaryRefs`.
2. **Name inconsistencies left for one decision** (all recorded in `name-concordance-ber`):
   - **Pantibibla** (ch. 2) against **Pantibiblon** (ch. 3, ch. 4). I recommend Pantibiblon everywhere. Only ch. 2's four lines would change.
   - **Amellaros** (ch. 2, from A's ἀμήλλαρος) against R3's **Amillaros** (Dindorf's spelling). I recommend Amellaros: it is A's spelling, so it follows R3's own principle.
   - Dindorf reports **Πανταβ-** for A "constanter". This is not confirmed on the image; add it to the image list.
   - **Laranchai** (ch. 3, Greek) and **Lanchara** (ch. 4, Latin) are different witnesses and stay different under R3.
3. **Central glossary (not touched).** The following central entries name Berossus forms but do not list BER refIds: `ziusudra-atrahasis-utnapishtim-noach-flood-survivor-name-cluster-cross-corpus`, `adapa-apkallu-first-antediluvian-sage-paradigm-cross-corpus`, `five-antediluvian-cities-eridug-bad-tibira-larag-zimbir-shuruppag-cross-corpus`, `bird-test-flood-narrative-cross-corpus-gilgamesh-genesis-qur-an`, `kupru-koper-bitumen-pitch-flood-boat-waterproofing-cross-corpus`, `marduk-babylonian-chief-god-amar-utu-merodach-cross-corpus` and `tiamat-akkadian-primordial-sea-goddess-enuma-elish-cross-corpus`. The notes cite them by id. I recommend adding the BER refIds to their `appliesTo` in the next central bump; that is a minor bump, and no semantic field changes. Chapter 3's report makes the same recommendation.
4. **`translit`:** the Works and Days lines carry a `translit` field. The Translator's draft of this book has none, and this pass does not add one.

---

## Glossary changes for review

### Central glossary

- No changes made (see point 3 above).

### Per-translation overlay (`berossus-woh/_translation-glossary.json` v1.0.0, new; entries staged in `work/overlay-ch1.json`)

Book-wide conventions (all `direct`):
- `r1-copy-text-a-as-printed-ber`
- `r2-gaps-and-supplied-words-ber`
- `r3-character-names-greek-forms-ber`
- `r4-units-and-numerals-ber`
- `r5-erythraean-sea-ber`
- `r6-flood-and-ship-words-ber`
- `r7-gods-lower-case-no-lens-vocabulary-ber`
- `r8-oannes-not-softened-ber`
- `r9-speaker-tags-ber`
- `r10-notes-official-commentary-empty-ber`
- `r11-open-places-noted-ber`
- `name-concordance-ber` (all four chapters; it includes the name rows sent by the chapter 3 and chapter 4 editors)

Chapter-1 lexical entries (all `direct`):
- `teratodes-monstrous-ber`
- `anagraphai-records-protogonia-ber`
- `alloethneis-without-order-ber`
- `anthropos-men-ber`
- `zoon-creature-ber`
- `aphrenon-without-reason-ber`
- `amphibion-went-down-ber`
- `oannes-teaching-civilizing-ber` (labelled project reading)
- `hybrid-creatures-catalogue-ber` (labelled project reading)
- `omorka-thalatth-isopsephy-ber`
- `belos-creation-ber`
- `beheading-blood-earth-humans-ber` (labelled project reading)
- `kronos-dream-warning-ber`
- `sippara-buried-writings-ber`
- `vessel-birds-landing-ber`
- `xisouthros-disappearance-voice-ber` (labelled project reading)

---

## Revisions after review (2026-12-15)

These revisions apply the Reviewer's `requiredRevisions` together with the orchestrator rulings of 2026-12-15. `translation.status` stays `awaiting-human`. Every change is listed in `translation.revisionsAfterReview`. Each overlay entry that changed carries `entryVersion` 1.0.1 and a `revisionNote`.

**English changes:**

| Line | Before | Now | Basis |
|---|---|---|---|
| POL-3.5 | When the sun set, … | When the sun went down, … | The echo with δῦναι is now visible in the English |
| POL-5.3 | …; ⟨therefore⟩ they are… | …; therefore they are… | R2 amended: [δι' ὃ] is a restoration in a faded gap (Dindorf: 'δι᾽ ὃ A') |
| POL-7.1 | …43 myriads of years and 2, … | …43 myriads of years and 2 ⟨thousand⟩, … | Image recheck: the β has no thousands stroke. The sense and all editions (δύο χιλιάδας) require 2,000 |
| POL-11.2 | And Xisouthros ⟨again⟩, … | And Xisouthros again, … | R2 amended: [πάλιν] is a restoration, not an omission |

**Speakers:** 6.4, 7.1 and 8.1 change from 'Alexander Polyhistor' to 'Syncellus (frame)' (R9 amended). These lines name Polyhistor in the third person.

**Notes rewritten or corrected:** 3.1, 3.5, 4.6, 5.3, 6.4, 7.1, 8.1, 9.1, 11.2, 12.2.
- **3.1:** ἔχων is now treated as an ο/ω spelling. The note draws no inference that Oannes is a person.
- **4.6:** τούτωι is masculine or neuter, so it refers to the name. ὀμόρκα is now given at medium confidence, against Dindorf's explicit report of ὁμόρωκα for A. Scaliger's Ὁμόρκα, which Schoene prints, was probably prompted by the 301 equation. The note claims no novelty, and the isopsephy is not used as evidence for the reading of A.
- **12.2:** the note now gives the image evidence for παρ'. The first look's κ(αὶ) γ(ὰρ) was a normalised misreading that the collation corrected. The third look on the image read πᾶρ αὐτόν, Schoene reports παρ' for the codex, and the blind choice chose παρ' (medium confidence).

**Overlay entries revised (12 entries, v1.0.1):**
- `r2-gaps-and-supplied-words-ber` (R2 amended: restorations; unmarked ellipsis; ⟨ ⟩ only for scribal omissions and supplied units)
- `r4-units-and-numerals-ber` (a thousands numeral without its stroke is read as thousands, marked ⟨thousand⟩)
- `r9-speaker-tags-ber` (now 'Syncellus (frame)'; `appliesTo` unchanged, since the three lines are still tagged)
- `zoon-creature-ber` (the ἔχων claim is dropped)
- `amphibion-went-down-ber`
- `omorka-thalatth-isopsephy-ber`
- `beheading-blood-earth-humans-ber`
- `kronos-dream-warning-ber` ([ ] notation)
- `xisouthros-disappearance-voice-ber` (image evidence for παρ')
- `name-concordance-ber`:
  - the Omorka confidence caveat is added
  - kings 8 and 9 are marked "not named by Abydenus"
  - Euedorechos and Aedoreschos are kept apart
  - Laranchai and Lanchara are recorded as they stand; the place-name principle is a founder item.

**Canon audit of the labelled project readings.** Each of the four readings now gives an exact locus in the dictated Messages, all checked in data-library:
- `oannes-teaching-civilizing-ber`: TBWTT-2:32
- `hybrid-creatures-catalogue-ber`: TBWTT-2:2 and 2:22, where the creators' experiments produced "monsters". The reading is kept because a locus exists.
- `beheading-blood-earth-humans-ber`: TBWTT-2:26–27
- `xisouthros-disappearance-voice-ber`: ETTMTTP-2:50, with TBWTT-3:129

All four remain labelled as speculative and appear only in the rationales.

**Founder item 2 (12.2) updated:** keep παρ' αὐτόν, on the image evidence above. **Founder item 6 (7.1) closed:** the line now reads "2 ⟨thousand⟩".
- `r11-open-places-noted-ber` (orchestrator): the chapter-2 open places are added. They are ἀμη-/ἀμι- at A 25,13, δ[.]σίου at A 25,22, and an indirect-witness check (Eusebius PE 9.12, Cyril, the Armenian) for ABY-2.1–2.5. t23 at 25,21 is now recorded as resolved: A reads τό.
