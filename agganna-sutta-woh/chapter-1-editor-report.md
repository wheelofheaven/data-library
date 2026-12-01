# Chapter 1 Editor Report

**Book:** The Aggañña Sutta (Dīgha Nikāya 27), WoH Translation (AGG-WOH)
**Chapter:** 1, the whole sutta (AGG-WOH-1:0–33, 34 units: opening formula, PTS §§1–32, closing formula and colophon)
**Source:** J. Estlin Carpenter (ed.), *The Dīgha Nikāya* III (PTS, London 1911), pp. 80–98, two blind readings reconciled against the page images (2026-11-30/12-01)
**Editor pass:** 2026-12-01 (claude-opus-5-5)
**Status at end of pass:** `editor-review`, version `1.0.0-draft` → `1.0.0-rc1`. New overlay `_translation-glossary.json` `1.0.0`. Central glossary unchanged (6.0.0).

---

## Summary

This is the pipeline's first Pāli text and its first Buddhist text.
The Translator's draft was literal, careful and well flagged: 42 editorial questions, each with options and a default.
The Editor checked every default against four sources:

- Rhys Davids 1921, the reference PD translation.
- Sujato 2018 (CC0), with its notes and SuttaCentral's variant apparatus.
- The extended `source.printNotes`.
- The section-aligned PTS/Mahāsaṅgīti collation.

**Counts after the pass**

- Editorial questions: **42 of 42 resolved**, and `editorial_questions[]` is cleared. None was escalated as unresolvable. The decisions listed under "Decisions flagged" below need the Reviewer's and the founder's attention.
- Overlay: **25 entries**, all new. **6 `direct`, 19 `inferred`, 0 `speculative`.**
- English edits: **17 units** changed. Each change is governed by an overlay entry:
  - The `pe` abbreviation is now unbracketed, "… and so on …" (units 4, 5, 6, 19, 27, 28, 29, 30).
  - `dhamma` replaces "the Norm" (units 7, 8, 9, 21, 23, 24, 25, 26, 31).
  - §23 *gantha*: "making texts", not "making books".
  - §24 *methuna-dhamma*: "taking up the practice of sexual intercourse", not "married life".
  - §24 *vissuta*: "well-known", not "various".
  - §27 destinations: "a state of loss, a bad destination, the downfall, hell", not "the waste, the woeful way, the downfall, purgatory".
  - No `text` field changed (checked against the pre-edit copy).
- `notes.official`: written for **31 of 34 units**. Units 2, 6 and 28 have none, because they repeat material annotated elsewhere and do not diverge. Every paragraph keeps its `notes` key and its `commentary` field (still empty).
- `glossaryRefs[]`: populated on all 34 units from the overlay's `appliesTo`.
- Wheel of Heaven notes: in **three units only** (AGG-WOH-1:10, 11, 21). Each is labelled `inferred` (structural parallel only) and names the identification it does *not* make.
- `_meta.json`: only the last sentence of the English description changed, from "Draft — not yet reviewed." to a release-candidate statement.

**Lens check.**
The translation line contains no Wheel of Heaven vocabulary:

- Ābhassara stays a name, glossed once as "[the World of Radiance]".
- The five epithets are rendered as both reference translations render them; *antalikkha-carā* is "moving through the air".
- *Cavitvā* is "pass away", so the beings arrive by rebirth, not by travel.
- *deva* stays "deva". No Pāli term is rendered "god(s)" or "Elohim".
- The savoury earth is Rhys Davids' "the savoury earth".
- Mahāsammata is chosen "by the whole people", as the Pāli says.

---

## Speculative entries requiring sign-off

**No speculative glossary entry was created.**
Three commentary notes compare the sutta with the Raëlian canon. The commentary names the speculative identification that each comparison invites, and declines to make it.
The founder should confirm the wording of each note by name, because these notes are the accountability surface for this text.
None of them depends on a canon passage about this sutta: the canon never discusses the Aggañña Sutta, and the notes say so.

### Commentary note, AGG-WOH-1:10 (the Ābhassara beings)

**Source:** *Ābhassara-kāyā cavitvā itthattaṃ āgacchanti … manomayā pīti-bhakkhā sayam-pabhā antalikkha-carā subhaṭṭhāyino*.

**Canon anchors quoted:** ETTMTTP-2:64 (the Buddha among the prophets at the meal of the Eternals) and TBWTT-5:54 ("the Buddhist religion" among the traditions that testify to the Elohim's work).

**Label as written:** structural parallel, labelled `inferred`: radiant beings come down from a higher world into a world of water.

**Differences the note states:**

- The beings are not makers.
- They are reborn by kamma.
- They become humanity's ancestors by degeneration.
- The sutta assigns no role to a creator.

**Why speculative:** Identifying the Ābhassara beings with the Elohim, or reading *antalikkha-carā* as travel in craft, goes beyond anything the Pāli or the canon states. The note labels both identifications `speculative` and declines them.

**Recommendation:** ship as written.

### Commentary note, AGG-WOH-1:11 (the water-world)

**Canon anchor quoted:** TBWTT-2:7: "The Earth was then entirely covered with water and thick mists."

**Label as written:** `inferred`, an image parallel only.

**Differences the note states:** In TBWTT the land is raised and life is made deliberately. In the sutta nothing is made: the savoury earth forms of itself on the water.

**Recommendation:** ship. Alternatively, drop the note if the founder finds an image-only parallel too thin to keep.

### Commentary note, AGG-WOH-1:21 (the first king and geniocracy)

**Canon anchors quoted:** ETTMTTP-3:82, 3:84 and 3:86 (geniocracy; "a problem of technique of choice"; "total democracy is not good").

**Label as written:** `inferred`. Both texts make the choice of a ruler a deliberate human act.

**Differences the note states:**

- Mahāsammata is chosen by general agreement, for his looks and standing, and is paid in rice.
- Geniocracy restricts both electors and candidates by measured intelligence.

The note explicitly denies that the sutta is a precedent for geniocracy.

**Recommendation:** ship as written. This note is the most likely of the three to be misread as an endorsement, and it is worded against that reading.

**Alternative for all three notes.** If the founder applies the Oomoto ruling of 2026-07-03 (no Raëlian reference in any note on a non-Raëlian text; see `oomoto-shinyu-woh/chapter-1.json`), delete the three paragraphs headed "Wheel of Heaven note". Nothing else in the commentary depends on them. The Kalpa Sūtra pilot shipped with two such notes, so keeping them is consistent with the most recent precedent.

---

## Decisions flagged for Reviewer and founder attention

Each of these was resolved by the Editor and is not open. Each one changes or confirms the draft on a point where a specialist could disagree.

### `dhamma`: kept untranslated in its normative sense (AGG-WOH-1:7–9, 21, 23–26, 31)

**Issue:** The draft followed Rhys Davids' "the Norm".

**Decision:** Lowercase "dhamma" in the line: "by dhamma, not against dhamma"; "For dhamma, Vāseṭṭha, is the best among this people"; "dhamma-born, dhamma-made, heir of dhamma"; "censuring his own dhamma" (§26). The PTS-capitalised designations in §9 keep their capitals ("Dhamma-body", "Dhamma-become"). Context renderings stay where the word is not the normative term ("things", "sexual intercourse", "in this present life", "qualities", "a talk on doctrine").

**Grounds:**

- Rhys Davids himself varies within this sutta: "the Norm", "a norm", "norm (a standard)", "a norm [a fitness, justly]".
- The word is contested between the brahminical and the Buddhist use, which Gombrich (1992) linked to *Bṛhadāraṇyaka Upaniṣad* 1.4.14.
- The generic passages (§§21, 26) rule out "the Dhamma" in the sense of the Buddhist teaching.
- The Kalpa Sūtra pilot set the Indic-term policy of keeping such words untranslated.

**Why flagged:** This is the largest visible change from the reference translation. Sujato's "principle" was the main alternative.

### `vissuta` (AGG-WOH-1:24): "well-known", not "various"

PTS *vissuta* is Skt. *viśruta*, "renowned". "Various" translates the *visu-*/*visuṃ* of other recensions, so the copy-text policy applies. The pun on *vessa* survives either way.

**Check required:** SuttaCentral reports `pts1ed` as *vissutaṃ kammante*, two words, where the project transcription reads *vissuta-kammante*. Recheck p. 95. The sense does not change.

### `methuna-dhamma` (AGG-WOH-1:24): same English as §16

The draft had "taking up married life" (Rhys Davids). The line now reads "taking up the practice of sexual intercourse".

**Grounds:** §16 and §24 use the same phrase, and §17's "what was regarded as improper is now regarded as proper" links them. "Married life" supplies an institution the Pāli does not name.

**Why flagged:** The new English is blunt in a passage about the origin of a class.

### `gantha` (AGG-WOH-1:23): "making texts", not "making books"

"Books" suggests written volumes, which is anachronistic for oral Vedic learning.

### Destinations (AGG-WOH-1:27): "a state of loss, a bad destination, the downfall, hell"

**Grounds:**

- The line now shows the Pāli opposition between *duggati*, "a bad destination", and *sugati*, "a happy destination" (§28).
- "Purgatory" implied purification on the way to salvation, which *niraya* does not carry.
- The commentary notes that *niraya* is not eternal.

### `pe` (eight units): rendered without brackets

*Pe* is a word of the printed text, so the English keeps it visible and unbracketed, as in the Kalpa Sūtra pilot, which did the same with the Prakrit *jāva*.

### PTS readings kept against Rhys Davids

The Translator's policy is confirmed: the PTS text binds, and Rhys Davids is the default where the printed Pāli admits more than one reading. These places keep PTS against Rhys Davids:

- §8 *anuttaro*
- §10 *itthattaṃ*
- §12 *acchādesi*: "it delighted him", construed with the genitive. Rhys Davids' "suffused" is the commentary's gloss.
- §15 *puṭṭhā* = *phuṭṭhā*, "touched"
- §16 *akaṭṭha-pāka*, "ripening untilled"
- §17 *pātabbataṃ*, "indulgence"
- §24 *vissuta* (above)

Two PTS readings agree with Rhys Davids but not with the Mahāsaṅgīti text, and are kept:

- §8 *Nanu*: Rhys Davids follows it. Sujato prefers MS *na naṃ*; the commentary on AGG-WOH-1:8 sets out both.
- §4 *Brahmānaṃ*, "Brahmā": Rhys Davids reads it so. Sujato's "the brahmins" follows MS.

**Why flagged:** §12 and §15 rest on grammatical construals that the Reviewer should recheck. The Editor did not open PED or the Sumaṅgalavilāsinī as page images.

### Footnoted print forms read in the sense the context requires

- **§20 *khīyi … garahi***: rendered as imperatives (MS *khīya, garaha*).
- **§22 *paṇṇa-musalā***: read as *panna-musalā*, "with the pestle laid down" (MS, Rhys Davids).

Both forms are printed so by Carpenter and footnoted as variant points (printNotes 11). The departure is declared in the PTS policy entry and in both notes.

### Recension absences translated as absent

Four words absent from PTS are translated as absent, each noted:

- §16 *suddho*. Rhys Davids brackets "[Pure,]" here.
- §25 *khuddâcārā* in the narrative sentence.
- §29 *diṭṭhi-* in the samaṇa clause.
- §31 *vusitavā*. Rhys Davids also lacks it.

Carpenter's apparatus is quoted where printNotes gives it (§16, §31).

---

## Unresolved items and checks before sign-off

None of these blocks `editor-review`. Each should be done or waived before the status passes `reviewed`.

1. **Page recheck, p. 95:** *vissuta-kammante* or *vissutaṃ kammante* (see above).
2. **Secondary literature stated from general scholarship.** None of the following was checked against a PD source in this pass. Each is worded as an attribution ("argued", "notes"). Verify or trim:
   - Gombrich, "The Buddha's Book of Genesis?", *Indo-Iranian Journal* 35 (1992), on the refrain answering *BĀU* 1.4.14 (AGG-WOH-1:7; `dhamma` entry).
   - Collins, "The Discourse on What is Primary", *Journal of Indian Philosophy* 21 (1993), as the source of the chapter title (AGG-WOH-1:0; `aggañña` entry).
   - PED's second verb *chādeti*, "to please" (AGG-WOH-1:12).
   - The loci of the Sanaṃkumāra verse: DN 3, MN 53, SN 6.11 (AGG-WOH-1:32).
   - The namesakes in DN 13 and MN 98 (AGG-WOH-1:1).
3. **Commentarial glosses.** These are cited as reported in Sujato 2018's notes, not from a Sumaṅgalavilāsinī edition:
   - *bandhu* = Brahmā (§3)
   - *acchādesi* = "suffused" (§12)
   - *seṭṭhi* = ash (§16)
   - *liṅga* including beard and whiskers (§16, via the Vinaya commentary)
4. **Gombrich/Collins as bibliography.** If the founder wants these two works in the source program, they need resource entries. Licensing: both are in copyright; cite them, do not quote at length.

---

## Resolution of the 42 editorial questions

| # | refId | Question | Resolution |
|---|---|---|---|
| 1 | 0 | drafting policy (RD default, PTS where RD departs) | **Confirmed** and made an overlay entry (`pts-copy-text-and-reference-translation-policy`). §24 *vissuta*, where the draft had followed RD's "various" against its own policy, is brought into line. |
| 2 | 0 | brackets and parentheses | Kept: [ ] for supplements only, ( ) for pun words. **Changed:** *pe* is unbracketed, "… and so on …". The class names stay in Pāli form. |
| 3 | 0 | *aggañña*, *akkhara*, *anupatanti* | Ratified: "primordial"; "saying" (§§13–16) / "expression" (§§21–25), with the identity noted; "follow" (PTS). The title is explained in the commentary on 0. |
| 4 | 0 | core Buddhist terms | Ratified: Exalted One; recluse; deva (also in §32); arahant; Tathāgata and bhikkhu untranslated. |
| 5 | 7 | *dhamma* | **Changed:** untranslated lowercase "dhamma" in the normative sense, replacing "the Norm". Context renderings kept. See the flagged decisions. |
| 6 | 7 | *kusala / akusala* | Ratified: moral / immoral (RD). The modern alternatives are given in commentary on 5. |
| 7 | 3 | *vaṇṇa* | Ratified: class / complexion / colour by context, with the pun explained in 3 and 13. PTS singular translated as printed; MS plural noted. |
| 8 | 3 | *ibbha*, *bandhu* | Ratified: "menials"; "our kinsman" lowercase, with Brahmā and RV 10.90.12 in commentary. |
| 9 | 3 | *orasa* | Ratified: "true-born of his breast", the same in §§3, 4, 7 and 9. |
| 10 | 4 | *Brahmānaṃ* | Ratified: "They misrepresent Brahmā" (PTS capital; RD). Sujato's MS-based reading noted. |
| 11 | 8 | *anuttaro* vs *anantarā* | Ratified: PTS "the unsurpassed"; RD's "adjacent" (= MS) noted. |
| 12 | 8 | *nanu* vs *na naṃ* | Ratified: PTS question; MS/Sujato noted. See the flagged decisions. |
| 13 | 9 | *Dhamma-kāyo … Brahma-bhūto* | Literal compounds kept, with "Norm-" now "Dhamma-". *brahma* (neuter, "the highest") is distinguished from the god Brahmā in commentary. |
| 14 | 10 | *saṃvaṭṭati / vivaṭṭati* | Ratified: dissolves / evolves, with the literal "roll up / unroll" in commentary. |
| 15 | 10 | Ābhassara and the epithets | **Ruled explicitly:** no divergence. Ābhassara [the World of Radiance] once; "mind-made, feeding on rapture, self-luminous, moving through the air, abiding in glory". The comparative reading is confined to a labelled note. The entry is `direct`. |
| 16 | 10 | *itthattaṃ*, *te ca* / *tedha* | Ratified: "come to this state of being"; PTS "And they are", MS noted. |
| 17 | 11 | paradise-by-negation entry | **Not applied.** §11 describes undifferentiated darkness, not a paradise of absent ills. Its "render literally" rule is followed in effect. A new cross-corpus entry is proposed (below), not created. |
| 18 | 11 | *rasa-paṭhavī*, *samatāni* | Ratified: "the savoury earth"; "spread out over the water". Sujato's "curdled" noted. |
| 19 | 12 | *acchādesi* | Ratified: "it delighted him", construed with the genitive. RD = the commentary's gloss; Sujato emends. Flagged for a lexicon check. |
| 20 | 13 | *kharatta* | Ratified: "solidity". *okkami* is "came down into" throughout (overlay entry). |
| 21 | 14 | *bhūmi-pappaṭaka* | Ratified: "an outgrowth of the ground"; *ahicchattaka* "a mushroom". |
| 22 | 14 | *badālatā*, *kalambukā* | Ratified: "the badā-creeper"; "bamboo" (RD), marked uncertain. MS *padālatā* and bj *bhadālatā* noted. |
| 23 | 15 | *puṭṭhā* | Ratified: "touched by some painful thing" (*puṭṭha* = *phuṭṭha*); RD's "being asked" noted. |
| 24 | 16 | *akaṭṭha-pāka*, *suddho* | Ratified: "rice ripening untilled"; §16 without "pure", as printed (Carpenter p. 88 n. 6). |
| 25 | 16 | sex vocabulary | *liṅga* "characteristic" and §16 "sexual intercourse" ratified. **Changed:** §24 now uses the same English as §16. |
| 26 | 16 | *seṭṭhi* | Ratified: "ashes" (the commentary, RD); Sujato's "clods" noted. |
| 27 | 17 | *pātabbataṃ* | Ratified: "fell into excessive indulgence"; RD's rendering is not derivable from the Pāli. |
| 28 | 19 | *daṇḍâdāna* | Ratified: "the taking up of the rod". It follows the beating "with a stick". |
| 29 | 20 | *khīyati*; *khīyi/garahi* | Ratified: "be rightly indignant …". The printed forms are read as imperatives, a footnoted variant point (printNotes 11). |
| 30 | 21 | Mahāsammata | Ratified: "Mahāsammata [the Great Elect]"; "agreed upon by the whole people". Sujato's *mahājana* point noted. |
| 31 | 21 | the four classes | Ratified: Pāli names. **Changed** in §24, *vissuta* "well-known" (see #35). |
| 32 | 22 | *paṇṇa-musalā* | Resolved by printNotes 11 (printed so and footnoted). Read *panna-*, "with the pestle laid down", and declared in the policy entry. |
| 33 | 22 | *jhāyaka / ajjhāyaka* | Ratified: Pāli forms with [meditators] / [reciters]; the pun is explained in 23. |
| 34 | 23 | *gantha* | **Changed:** "making texts". |
| 35 | 24 | *vissuta* | **Changed:** "well-known (vissuta) trades", applying policy #1. Page recheck requested. |
| 36 | 25 | *sudda* etymology; PTS omission | Ratified: "of hunting conduct, of base conduct"; the PTS absence in the narrative sentence is kept. |
| 37 | 27 | destinations | **Changed:** "a state of loss, a bad destination, the downfall, hell". *Niraya* is noted as not eternal. |
| 38 | 29 | *diṭṭhi-* absent | Ratified: as printed (printNotes 12). |
| 39 | 30 | seven *bodhi-pakkhiyā* | Ratified: "the seven qualities that are wings of awakening … attains complete extinction"; both counts are reported in commentary. |
| 40 | 31 | *vusitavā* absent | Ratified: as printed (Carpenter p. 97 n. 6; RD also lacks it). |
| 41 | 32 | the Sanaṃkumāra verse | Ratified: name kept; "rely on lineage"; "devas and humans". Each printing translated as printed; no "But" supplied. |
| 42 | 0 | misprints read silently | Ratified: no line note. The commentary on 0 points to `source.printNotes`. |

---

## Glossary changes for review

### Central glossary

**No changes.** The version stays at 6.0.0. No Pāli term in this sutta is yet attested in a second corpus book, so no term qualifies for the central file.

**Proposals, not applied:**

- **`dhamma-dharma-indic-normative-term-policy`** (claim_type `inferred`): keep *dhamma*/*dharma* untranslated in its normative sense in Indic texts, with context renderings for "things/qualities/states". Promote when a second Pāli or Sanskrit text enters the corpus. It would pair with the Kalpa pilot's still-pending `deva-policy` and `vimana` proposals; this pilot uses *deva* exactly as `deva-policy` would prescribe.
- **`primordial-undifferentiated-state-by-negation-cross-corpus`** (claim_type `direct`): the near-neighbour of `paradise-by-negation-…`. It covers beginnings defined by the absence of distinctions (luminaries, time, sex), not of ills. Candidates: DN 27 §11; Gen 1:2; *Enūma eliš* I 1–8; RV 10.129. Propose only after the Reviewer agrees that the two figures should stay distinct.

### Per-translation overlay (`agganna-sutta-woh/_translation-glossary.json`, new, 1.0.0)

**Added, `direct` (6):**

- `romanization-name-and-rendering-convention-agganna-sutta-woh`
- `pe-abbreviation-and-bracket-convention-agganna-sutta-woh`: changes the draft's `[and so on]`
- `pts-copy-text-and-reference-translation-policy-agganna-sutta-woh`
- `abhassara-beings-agganna-sutta-woh`: records the explicit no-divergence ruling
- `primordial-waters-and-differentiation-by-negation-agganna-sutta-woh`
- `kharatta-and-okkamati-agganna-sutta-woh`

**Added, `inferred` (19):**

- `dhamma-agganna-sutta-woh`: changes "the Norm"
- `kusala-akusala-agganna-sutta-woh`
- `vanna-class-colour-complexion-agganna-sutta-woh`
- `brahmin-claim-orasa-and-brahma-compounds-agganna-sutta-woh`
- `brahmin-abuse-mundaka-samanaka-ibbha-bandhu-agganna-sutta-woh`
- `core-buddhist-terms-agganna-sutta-woh`
- `samvattati-vivattati-world-cycle-agganna-sutta-woh`
- `rasa-pathavi-samatani-acchadesi-agganna-sutta-woh`
- `bhumi-pappataka-badalata-kalambuka-agganna-sutta-woh`
- `akattha-paka-sali-agganna-sutta-woh`
- `agganna-akkhara-refrain-agganna-sutta-woh`
- `sex-vocabulary-methuna-dhamma-and-linga-agganna-sutta-woh`: changes §24
- `danda-adana-and-the-four-evils-agganna-sutta-woh`
- `mahasammata-and-sammata-agganna-sutta-woh`
- `four-classes-names-and-folk-etymologies-agganna-sutta-woh`: changes §24 *vissuta*
- `brahmana-jhayaka-ajjhayaka-panna-musala-gantha-agganna-sutta-woh`: changes §23
- `destinations-after-death-agganna-sutta-woh`: changes §27
- `bodhipakkhiya-parinibbana-and-arahant-formula-agganna-sutta-woh`
- `sanamkumara-verse-agganna-sutta-woh`

Every entry carries all the required fields:

- `id`, `source`, `translit`, `strongs`
- `partOfSpeech`, `literal`, `standardEnglish`, `wohChoice`
- `claim_type`, `rationale` (at least three sentences), `appliesTo`

`strongs` is `null`. Following the Kalpa practice, the auditable index is in two extra fields, `lemma` and `lexiconRef` (PED headword, PTS page).

---

## Notes for the Reviewer

- **Files.** The Editor's scripts and the pre-edit copy of `chapter-1.json` are in the session scratchpad at `agganna-editor/`:
  - `apply_en.py`: the English edits, each asserted by occurrence count.
  - `glossary_entries.py` and `build_glossary.py`: the overlay.
  - `notes.py` and `apply_meta.py`: the notes, `glossaryRefs` and status.

  They must not be re-run over the edited files.
- **`.work/`** (transcriptions A and B) is untracked in the worktree and was not touched.
- **Nothing is committed or pushed** (branch `library/agganna-sutta-pilot`).
