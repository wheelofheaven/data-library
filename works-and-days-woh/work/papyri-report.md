# Papyrus witness layer: *Works and Days* 109–201 (+173a–e)

Built 2026-12-14. Research only; no repository touched.
Data: `papyri-layer.json` (same folder). Working files: `pap-dl/` (downloads, crops), `pap-scripts/` (EpiDoc parser, builder).

## What was done, and how far it goes

| Witness | Text source | Checked on an image? |
|---|---|---|
| P.Berol. 21107 (2nd c.) | DCLP 60068 EpiDoc (fetched from `papyri/idp.data`, identical to the earlier download) | Image found (BerlPap 04318, 11009×2925 composite + plate A) and viewed, but the verso ink is badly abraded and the fragments are not labelled with DCLP's numbers. **Readings not verified on the image** |
| P.Oxy. 3223 (2nd c.) | **No DCLP text exists** (record 60093 is metadata only). Read by us from the Oxford image | Yes: lines 172–201 read line by line |
| P.Oxy. 3224 (2nd c.) | No DCLP text. Read by us | Yes. Scraps only |
| P.Oxy. 3222 (3rd c.) | No DCLP text. Image fetched from figshare (file 37537285) and read by us | Yes |
| P.Genav. 94 + P.Berol. 7784 (4th–5th c.) | DCLP 60155 EpiDoc | Berlin piece (199–204) checked on the BerlPap image: agrees. **Geneva images are bot-gated (Anubis), not opened** |

Caveats:
- The brief assumed DCLP texts exist for P.Oxy. 3222–3224. They don't, so there was nothing to compare our readings against. Our readings are a single first pass by an AI reader, unaccented, with doubtful letters underdotted. A second reader should check them before they bind anything.
- The Geneva text in DCLP (Nicole 1888 / BKT / Lenaerts 2013) has no `<unclear>` markup at all. "Preserved" letters there are not graded for legibility.
- Verse mapping for P.Berol. 21107 is ours. DCLP numbers lines by fragment, so we matched them to verses by content. The mapping is unambiguous: fr. 2a = 113–119; fr. 3 = 142–162; fr. 4 = 163, 164, 165, 167, 168, 170, 171, 172, 173, 173a, 173b, 173c; fr. 5 = 187–197; fr. 6 l.1 = 201.

## Substantive differences from C, with recommendations

"TEXT" means the papyrus reading goes into the text, labelled by witness, and C's reading goes to variants. "Variant" means record only.

| Line | Papyrus (preserved letters) | C | Recommendation |
|---|---|---|---|
| 146 | P.Berol. 21107 `κ]αὶ ὕβριο[ς]` | ὕβριες | **TEXT ὕβριος.** ὑβριο is clear, and the ο rules out ὕβριες. P.Oxy. 3222 keeps only `]ς ουδε τ[` and does not decide. |
| 150 | 21107 `χ̣άλκε[οι] δέ τε οἶκοι`; P.Oxy. 3222 `]λκεοι δε τ̣[` | χάλκεοι δ᾽ οἶκοι (adjudicated; no τε) | **TEXT δέ τε.** Two papyri, legible. 3222 also confirms χάλκεοι against reader A's χάλκεαι. |
| 166 | 21107 omits the line (fr. 4 l.3 = 165 is followed directly by l.4 = 167) | present | **Founder decision.** This is structural, not a reading. Recommend keeping 166 from C, with a note on the omission. P.Strasb. 2684 (163–174) could settle it; see O3. |
| 168 | 21107 `[κα]τένασσε [πατή]ρ ἐν πείρασ[ι γαίης]` | ἐς πείρατα γαίης | **TEXT ἐν πείρασι.** ἐν πείρασ is clear; the final ι is an editorial completion and should be marked as such. |
| 174 | P.Oxy. 3223 `]ω̣φελλον` (our reading); P.Genav. `ὤφελλον` | ὤφειλον | **TEXT ὤφελλον** (3223, 2nd c.; Genava agrees). A second reader should confirm the single ε. |
| 159 | P.Genav. `θ]εῖον γέν[ος` in the line | θεῖον written above the line | **TEXT θεῖον**, labelled P.Genav. 94 (C has it above the line). There is no real conflict. |
| 177 | P.Genav. `[π]αύονται` | παύσονται | **Variant until the Geneva image is read; then TEXT** if it is legible. 3223 does not preserve the verb. |
| 113 | P.Genav. `]υ ὀϊ[` (= πόνου ὀϊζύος, no καί) | πόνων καὶ ὀϊζύος | **Variant until the image is read.** If legible, the ruling puts πόνου ὀϊζύος in the text, but this is metrically harsh. Herodian quotes πόνου καί. Flag for the founder. |
| 160 | P.Genav. `γ]ενεὴ` | reader A γενεῆι / reader B γενεὴ | Settle C first. If C is dative: variant until the image is read. |
| 186 | P.Oxy. 3223 `χ̣[α]λ̣ε̣π̣ο̣ι̣ς̣ βαζοντ[` (probable) | χαλεποῖσι βάζοντες | **Variant only**: our reading of the ending is doubtful. Needs a second reader. |
| 178 | P.Genav. `]ειρόμενοι` (DCLP supplies [τ]) | φθειρόμενοι | **No.** The preserved letters fit both. τειρόμενοι rests on a supplement and a space argument, so it goes in a note only. |

No other preserved letters differ from C in substance.

## Orthographic and minor differences (not for the text)

- 115: 21107 θαλίη\ι/σι, with the iota adscript added above the line. Same as C.
- 116: 21107 ὧς θ᾽ with τ᾽ written above. Base text = C ὥσθ᾽.
- 117: P.Genav. ἔφερεν (ν-movable), C ἔφερε. In 21107 the ν is only supplied.
- 152: 3222 σφετερηισι (adscript), as C.
- 165: 21107 ἠυκόμ- (no diaeresis).
- 173a: 21107 ἐν[βασιλεύει], unassimilated ἐν-.
- 182: 3223 παιδεσσιν. C reader A has παίδεσσιν, reader B παίδεσιν; 3223 supports σσ.
- 194: 3224 σι[…]κολι: the gap may hold ν-movable (μύθοισιν; C μύθοισι). Not legible.
- 198: 3223 φαρε[…]σσι: a crack hides whether it is φάρεσσι or φαρέεσσι.
- Punctuation: high points in 21107 (114, 142, 156, 190) are not collated.

## The Kronos block (173a–e)

Preserved letters only. Concordance: Rzach 1902 numbers these lines 169, 169b–e; Evelyn-White numbers them 169, 169a–d.

| n | Rzach | E-W | Preserved | Witness |
|---|---|---|---|---|
| 173a | 169 | 169 | `[…]νος ἐν[…]` | P.Berol. 21107 fr. 4 l.10, directly after 173 |
| 173b | 169b | 169a | `[…]ιν ἔλυσε πατ[…]` + `[…]ν τε θε[…]` | P.Genav. fol. 7r l.1; P.Berol. 21107 fr. 4 l.11 |
| 173c | 169c | 169b | `[…] ̣ετα τοισι τιμὴ […]` + `[…]χ̣ει ὣς ἐ̣[…]` | P.Genav. fol. 7r l.2; P.Berol. 21107 fr. 4 l.12 |
| 173d | 169d | 169c | `[…]λλο γένος θηκ[…]` | P.Genav. fol. 7r l.3 |
| 173e | 169e | 169d | `[…] ̣ γεγάασιν ἐπὶ […]` | P.Genav. fol. 7r l.4, followed by 174 |

- **O4 resolved.** P.Berol. 21107 fr. 4 l.12 `[ἔ]χει ὣς ἐ[πιεικές]` is not an unknown line. It is the end of 173c: Genava has the middle (μ]ετὰ τοῖσι τιμή[ν]) and 21107 the end (ἔχει ὡς ἐπιεικές).
- **Supplements contradicted.** Evelyn-White's bracketed supplement for 173c, "τοῖσι δ᾽ ὁμῶς νεάτοις τιμὴ καὶ κῦδος ὀπηδεῖ", is contradicted by both papyri. His "δεσμὸ]ν ἔλυσε" in 173b does not fit DCLP's `]ιν ἔλυσε`. This is one more reason to print preserved letters only.
- **P.Oxy. 3223 does not have the block.** It has none of 173a–e (checked on the image): 173 (`]αλλοντα φε[…]ρος αρου[`) is followed directly by 174 (`]ωφελλον … πεμπτοισι`). So the 2nd-century papyri disagree: 21107 has the block after 173, 3223 does not. 3223 starts at 172, so we cannot tell whether it had 169 after 168. **Worth putting to the founder:** the ruling to print 173a–e stands on 21107 and Genava, against 3223, C and the medieval tradition.
- **Line 169 is not after 168 in 21107** (fr. 4 l.5 = 168, l.6 = 170). That fits the plan to print it as 173a, with ERGA-169 as an alias.
- **Literature** (cited by BerlPap): E. Livrea, "I versi 'vaganti' nel logos esiodeo delle razze (Erga 173 a–e West)", in Bastianini–Casanova (eds.), *Esiodo. Cent'anni di papiri*, 43–53.

## Open checks

- **O3, partly resolved.** The DCLP set adds **P.Strasb. gr. 2684** (2nd c., roll; ZPE 4 (1969) 176–178), which covers **122–138 and 163–174**. It is missing from the plan's §1.1 table. DCLP has no text for it, and we found no image. It matters for 166, for 169 and for the Kronos lines; keep it open. The other records checked do not overlap 109–201: P.Vindob. G 19815 is 210+, P.Berol. 17042 is a commentary on 612ff., Bodl. P is 765+, P.Ant. 118 is 484+, Leiden BPG 109 is 347, and P.Oxy. 3220, 3221 (93–108), 3225–3231, 4651 and 4659–4663 are all outside the range. West's OCT list (copyright) was not consulted, so the list may still be incomplete.
- **O4, resolved** (see above). 3223 checked: no 173a–e.
- **O5, partly resolved.** The Geneva images are at archives.bge-geneve.ch (ark:/17786/vta0ebe2ac8fe67addf, vta9a165e505238b128, vtac5662215a93ad9af, vtaeb22877f51c25608, from the DCLP header). They sit behind an Anubis bot gate and were not opened; please open them in a browser to check 113, 159, 160, 174, 177 and 173b–e. P.Berol. 7784 (BerlPap 02260) images were downloaded. The recto confirms 200 `Αἰδὼς καὶ Νε̣[…]` and 201 `θνητοῖς ἀνθ[…]`. BerlPap's terms (verbatim gist): images are available to anyone for study, but are not to be published in this form; publication-quality images on request; commercial use via BPK. Printed plate: ZPE 6 (1970) pl. IVb (173b–182).
- **New, O8:** verify P.Berol. 21107 fr. 4 (168, 173a–c) and fr. 3 l.5 and l.9 (146, 150) on the BerlPap image, or on BKT IX pl. 3–5 / ZPE 4 pl. Va–b. The three TEXT recommendations from 21107 rest on DCLP's transcription.

## Sources and licences

- DCLP EpiDoc 60068, 60155 (and metadata records 60093, 60094, 60103, 60134) from `https://raw.githubusercontent.com/papyri/idp.data/master/DCLP/60/…`: © Digital Corpus of Literary Papyri (and LDAB/Trismegistos for 60068). **CC BY 3.0**, so credit DCLP in `source.witnesses[]`.
- P.Oxy. 3222/3223/3224 images, Oxford via figshare: **In Copyright** (rightsstatements InC, EES). Read only; not republished. Our transcriptions are our own work.
- BerlPap images (P. 21107, P. 7784): study only, not to be published.
- C readings: `reader-a.json`, `reader-b.json`, `adjudication-1.md`. Collation reference: Perseus/Evelyn-White (CC BY-SA, used for comparison only) and the Rzach 1902 OCR (PD).
