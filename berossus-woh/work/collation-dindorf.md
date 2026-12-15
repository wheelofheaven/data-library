# Collation of A (Paris. gr. 1711) against Dindorf, *Georgius Syncellus* I (CSHB 1829)

Berossus excerpts: Polyhistor (A ff. p18–20 = Dindorf 50–56), Abydenus and Apollodorus (A p25–26 = Dindorf 69–72).
Machine-readable companion: `collation-dindorf.json`. `A-final.json` was not changed; corrected readings are proposed in the JSON key `proposed_reading_after_collation`.

## Method and caveats

- Dindorf used only A for these pages (preface: B = Par. gr. 1764 begins at p. 95,13). 'G' = Goar's edition, 'm.' = Goar's margin, 'vulgo' = Goar's text. Where Dindorf prints an emendation and gives the vulgo reading without naming A, the vulgo reading is the transmitted (A) reading; these are class *a-implied*.
- The Internet Archive OCR (`be-dl/ia/syn1.txt`) **lacks pp. 54–55 entirely**, the **p. 51 apparatus**, and most of the **p. 69 apparatus**. For pp. 54–55 Schoene's Eusebius I (Syncellus' Greek with 'Cod.' readings, refs 'Sync. 53,19' and '55,16–56,3') and Müller FHG II fr. 7 serve as proxy (class *a-proxy*). Dindorf line numbers on pp. 54–55 are estimated (marked `~`).
- Line refs give the Dindorf page,line on which each A line begins (±1 where an A line begins mid-line).
- Section refs: Müller FHG II, Berosus fr. 1 §§1–6, fr. 4, fr. 7 §§1–7, fr. 6 (Apollodorus). Abydenus is in FHG IV (not among inputs). **Jacoby / BNJ (680 F 1b, F 3a/b, F 4a/b; Abydenus 685) not checked: O5 stays open.**

## Counts per class

| class | meaning | n |
|---|---|---|
| a | apparatus names A with our reading | 17 |
| a-implied | vulgo/Goar = ours, Dindorf emended | 2 |
| a-proxy | Schoene's 'Cod.' = ours (pp. 54–55) | 4 |
| b | Dindorf prints ours without comment | 43 |
| c | third look (image re-checked) | 88 |
| d | accent/orthography/numeral/word division | 27 |
| e | OCR noise | 4 |

Total differences recorded: 185.

Class (d) summary: εἰς/ἐς, δέ/δ', σσ/ττ, iota adscript, accents (Βηρωσσός/Βήρωσσος), βασιλέας/βασιλεῖς, word division (ἀνω· δάφος; ἡλίου πόλει), and numerals written as letters in A (ι´, ιε´, β´, ρκ´, μγ´, χ´, ͵γ´, ξ´, ιη´, μ´, κϛ´, δ´) where Dindorf prints number words; all values agree.

## Third look

88 differences re-checked on the image: **44 support Dindorf** (his text, his report of A, or the transmitted vulgo/codex reading), **21 support our reading**, **23 cannot be decided**.

| A | ours (A-final) | Dindorf | Dindorf's report | image | note |
|---|---|---|---|---|---|
| 18,6 | Ἐκ τῶν ἀλεξάνδρου | ΕΚ ΤΟΥ ΑΛΕΞΑΝΔΡΟΥ | silent (note on ΑΛΕΞΑΝΔΡΟΥ cites Eusebius only) | supports us | τ-ω-ν clear; cf. Dindorf's own ΕΚ ΤΩΝ ΑΒΥΔΗΝΟΥ at 69,1 |
| 18,13 | τὴν βαβυλωνί-|αν φησὶ | τὴν Βαβυλωνίων γῆν φησι | 'βαβυλωνίων A. Βαβυλωνίαν G.' | supports Dindorf's report of A | l.14 begins γῆν (circumflex visible); l.13 ends βαβυλωνί with suspension = βαβυλωνί(ων) |
| 18,14 | φέρειν | φύειν | silent | cannot decide | φ + two letters + ρ/ν-like stroke; recapture |
| 18,15 | ὄχρον | ὦχρον | garbled in OCR ('14. ὦχρον Qo" ...') | supports us | omicron, not omega; Dindorf's note unreadable (e) |
| 18,15 | σήσαμον | σήσαμον | 'σήσαμον m. σίσαμον G.' | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied) | image reads σίσαμον; A-final normalised; σήσαμον is Goar's margin |
| 18,15 | ἐκ[..] | σεθον | ῥίζας ἐσθίεσθαι | 'ἐσθίεσθαι Scaliger. Vulgo ἐσθίεσθον.' | l.16 begins -σθον (supports the transmitted ἐσθίεσθον); l.15 end (ῥίζας? ἐσθίε-) cannot decide | recapture l.15 end / l.16 start |
| 18,16 | ταῖς κριθαῖς | ταύτας κριθαῖς | silent | supports Dindorf's text | two groups ται | τας before κριθ(αῖς) (αυ-ligature read as αι) |
| 18,21 | κ(α)τ(ὰ) τὸ ὁμοροῦν τ(ῇ) | κατὰ τὸν ὁμοροῦντα | silent (p.51 apparatus not legible in the IA OCR) | supports Dindorf's text | τ with suspension = τ(ὸν); ὁμορροῦντ(α) with ρρ (orthographic) |
| 18,23 | ἔχων | ἔχον | p.51 apparatus not legible in the IA OCR | supports us | ω favoured; minor |
| 18,25 | ραπεφυκότ(ας) ἐκ | παραπεφυκότας δὲ ἐκ | p.51 apparatus not legible in the IA OCR | supports Dindorf's text | δέ-compendium (')'-shape, as in l.26 τοῦτο δ(ὲ)) after κότ(ας) |
| 18,30 | ὑποδεικνύ(ειν) | ὑποδεικνύναι | p.51 apparatus not legible in the IA OCR | cannot decide | expansion of the suspension; -(ναι) per Dindorf |
| 18,31 | διδό(ναι) | παραδιδόναι | p.51 apparatus not legible in the IA OCR | cannot decide | παρα- may stand at the end of l.30 in the gutter; recapture |
| 18,32 | ἡλίου (no τοῦ δὲ) | τοῦ δὲ ἡλίου | p.51 apparatus not legible in the IA OCR | cannot decide | τοῦ δὲ may stand at the end of l.31 in the gutter; recapture |
| 18,32 | τοῦτον | τουτονὶ | p.51 apparatus not legible in the IA OCR | supports Dindorf's text | ι after τουτον visible |
| 19,1 | [.]διφυεῖς | εἰδιφυεῖς | 'εἰδιφυεῖς] ἰδιοφυεῖς Richter ... διφυεῖς Scaliger. αὐτοφυεῖς Maius' (A not named, i.e. A = εἰδιφυεῖς implied) | cannot decide | one narrow letter before δ (ἰδιφυεῖς?) - ι vs ει not decidable; recapture |
| 19,6 | ἰχθύος | ἰχθύος | 'ἰχθύος] Vulgo ἰχθύας. Correctum ex Eusebio.' | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied) | image reads ἰχθύας; Dindorf's text is a correction from Eusebius |
| 19,9 | πλέονα | πλείονα | silent | supports us | ε/ει spelling |
| 19,11 | ὀμόρκα | Ὁμόρωκα | 'ὁμόρωκα A, Ὁμορώκα G. Ὁμόρκα Scaliger' | supports us | no ω between ρ and κ visible; recapture to confirm against Dindorf's explicit report |
| 19,11 | εἶ(ναι) δ(ὲ) τοῦτο | εἶναι δὲ τοῦτο | 'τοῦτο m. τούτῳ G.' (A not named: A = τούτῳ implied) | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied) | image reads τούτωι |
| 19,15 | πεφυσιολογῆσθ(αι) | πεφυσιολογῆσθαι | 'πεφυσιολογεῖσθαι A. μὲν φυσιολογεῖσθαι G.' | cannot decide | ῆ/εῖ; minor |
| 19,16 | γεγενημένων | γεγεννημένων | silent | cannot decide | ν/νν |
| 19,16 | τὸ ἐ[.]ρυὲν | τὸ ῥυὲν | silent | partly supports us: a prefix ἐ + one letter before ρυὲν (ἐκρυὲν?) is written; letter cannot be decided | recapture |
| 19,21 | ἀφελόντα | ἀφελόντι | silent | cannot decide |  |
| 19,25 | τοὺς ι´ βασιλέας | τοὺς δέκα βασιλεῖς | silent | supports us | βασιλέας legible (morphological variant); numeral = d |
| 19,27 | ὡ[.] δι[.]παρακειμένων | αὖθις παρακατιὼν | silent | supports Dindorf's text | αυ-ligature + θις; παρακατιὼν legible |
| 19,27 | ἀπὸ τοῦ α´ | ἀπὸ τοῦ ἐνάτου | 'ἀπὸ τοῦ A. τοῦ om. G.' | supports Dindorf's text | numeral is θ´ (crossed oval with bar), not α´; ἀπὸ τοῦ = class a |
| 19,29 | [..]τι σάρ(ους)· | -τήσαντος | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports Dindorf's text | line begins τήσαντ(ος)· |
| 19,30 | ἀναγραφῆ δ(ὲ) | ἀναγεγράφθαι δὲ (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports Dindorf's text | ἀνα-γεγρά-φθ(αι) |
| 19,30 | κατ' ὄναρ | κατὰ τὸν ὕπνον (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports Dindorf/Schoene text (provisional): κατὰ τ(ὸν) ὕ-|[πν]ον; not κατ' ὄναρ | faint; recapture |
| 19,31 | φθαρή-|σεσθ(αι) | διαφθαρήσεσθαι (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports us | no δια- before φθαρ |
| 19,32 | θάψ(αι) | θεῖναι (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports us | θ-α-ψ favoured over θεῖ(ναι); recapture to confirm |
| 19,33 | σιππάροις | Σισπάροις (Müller: 'Σιππάροις Scaliger') | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | cannot decide | smudge at the third letter; recapture |
| 19,36 | ναυ-|πηγήσασθ(αι) | ναυπηγήσασθαι (Schoene, corr. Arm.) / ναυπηγῆσαι (Müller) | Schoene: 'ναυπηγήσαντα Cod.' | supports the codex reading reported by Schoene (proxy for Dindorf pp.54-55) | …σαντα σκάφ(ος) at the start of l.37 |
| 19,40 | καθίσῃ | καθίσαι (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | cannot decide |  |
| 19,40 | ἐληλυθέναι | ἐλθεῖν (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | cannot decide | recapture |
| 20,8 | κελευ-|σαν | κελεύουσαν (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | supports us | l.9 begins σαν |
| 20,9 | κ(αὶ) γ(ὰρ) | καὶ γὰρ (Schoene, Müller: 'vulgo παρ'') | Schoene: 'παρ' Cod.' | supports the codex reading reported by Schoene (proxy for Dindorf pp.54-55) | ʃ πᾶρ αὐτὸν |
| 20,11 | εἰπεῖν τε | εἶπέ τε (Schoene, Müller) | pp.54-55 missing from the IA scan; Dindorf's text and apparatus not available; compared with Schoene (Eusebius I, Syncellus text with 'Cod.' readings) and Müller FHG II fr.7 | cannot decide |  |
| 20,14 | πεζῆι | πεζῇ (Schoene) / πέριξ (Müller: 'scr. πεζῇ') | Schoene: 'πέριξ Cod.' | supports the codex reading reported by Schoene (proxy for Dindorf pp.54-55) | π-ε-ρ-ι-ξ: ξ in fifth position |
| 20,18 | κτίζοντ(ας) | κτίζοντας | 'κτίζοντας Scaliger. σκοτίζοντας G.' (A not named) | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied) | πολλὰς σκοτίζοντ(ας): ο between κ and τ; A-final emended silently |
| 20,19 | ὑπὸ ἀλεξ(άνδρου) | ἀπὸ Ἀλεξάνδρου | 'ἀλεξάνδρου τοῦ A. τοῦ Ἀλεξάνδρου G.' (ἀπὸ not discussed) | supports us | υ with breathing clear |
| 20,19 | δὲ (after ἀλεξ(άνδρου)) | — | Dindorf reports A as 'ἀλεξάνδρου τοῦ' (no δὲ) | cannot decide | may be part of the abbreviated name (-δρ(ου)); recapture |
| 20,20 | ἑξῆς | ἔξεστι | silent | supports Dindorf's text |  |
| 20,20 | ἐπικαλλωπιζομέν[..] | ἐπιβάλλειν βουλομένοις | silent | supports Dindorf's text | ἐπιβάλλ(ειν) βουλομέν[οις] |
| 25,10 | λέγ(ει) | λέγεται | p.69 apparatus largely lost in the OCR | cannot decide | expansion of a suspension; Goar's Latin 'dicit' |
| 25,11 | ἀποδείξοι | ἀποδείξαι | p.69 apparatus largely lost in the OCR | supports us | -οι clear |
| 25,13 | ἀμήλλαρ(ον) | Ἀμίλλαρος | p.69 apparatus largely lost in the OCR | supports Dindorf's text | suspension is a superscript ο = -(ος); ἀμη-/ἀμι- not decided |
| 25,13 | παντιβίβλ(ων) (also 25,15.16.35.39.40; 26,1) | Παντιβίβλων | 71,7 note: 'Παντ-] Πανταβ- A constanter' | cannot decide | letter after ντ ambiguous (ι/α); Dindorf's explicit report favoured; recapture |
| 25,14 | ὠάννην | Ὠάννῃ | OCR fragment '…ννην G.' (start of p.69 apparatus lost) | supports us | final ν visible |
| 25,17 | σὰ· [.]νῆ | -εῖς γῆν (Dindorf) / διφυὲς γῆν (G) | 'διφυεῖς Scaliger. διφυὲς G.' | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied); -ες· γ(ῆ)ν, letters not certain | recapture |
| 25,17 | ἀέδωκος | Εὐέδωκος | p.69 apparatus largely lost in the OCR | ligature ambiguous (αε/ευ) | initial decided εὐ- by collation (cf. 71,16 'εὐεδώραχον A') |
| 25,18 | ἀμήμεντος | Ἀνήμεντος | p.69 apparatus largely lost in the OCR | supports us | μ with descender |
| 25,18 | ἀεδωρέχου | Εὐεδωρέσχου | p.69 apparatus largely lost in the OCR | supports us (no σ before χ) | initial εὐ- by collation; cf. 25,21 where -ρεσχον is written |
| 25,18 | μεθ' ὃν μ[..]· | μεθ' ὃν | — | cannot decide | an extra short word (μ…) not in Dindorf; recapture |
| 25,19 | ἄλλοι τοί τε | ἄλλοι τε | silent | supports us | τοὶ legible |
| 25,19 | βασιλέας ι´ | βασιλεῖς δέκα | silent | supports us | βασιλέας; numeral = d |
| 25,20 | οἷς κα[..] παραλλα- | οὐκ ἀπαράλλα- | silent | supports Dindorf's text |  |
| 25,21 | ἀεδώρεχον | Εὐεδώρεσχον | silent | supports Dindorf's text (-ρεσχον: σ written) | initial εὐ- by collation |
| 25,21 | τῷ δὴ | ᾧ δὴ | 'ᾧ m. τὸ G.' (A not named) | supports the transmitted reading Dindorf reports (Goar/vulgo; A implied) | image reads τὸ |
| 25,22 | προσημαί-|νει· ἔσεσθ(αι) | προσημαίνει μὲν ἔσεσθαι | silent | supports us | no μὲν |
| 25,23 | σιππάροισιν | Σισπάροισιν | 'Σισπάροισιν] Conf. ad p. 30 b.' | cannot decide | recapture (with 19,33) |
| 25,24 | μιν κατελάμβανε | μὲν κατελάμβανε | '7. μὲν] μὴν A' | supports Dindorf's report of A | μὴν |
| 25,25 | ἐπεί τε ὧν | Dindorf's conjecture (OCR 'ἐπεὶ ὕων') | 'ἐπειτεύων A. ἔπειτα ὧν G.' | cannot decide | ἐπιτε-ων; a υ not seen; recapture |
| 25,25 | πείρην | πείρην | 'πείρην] περιῆν A' | supports Dindorf's report of A | περιὴν clearly written |
| 25,26 | οἱ δὲ | αἱ δὲ | silent | supports us | οἱ |
| 25,26 | ἐκδεκομένους | ἐκδεχομένου (κ/χ is OCR noise) | silent | supports us | -ους ending visible |
| 25,26 | ὅκῃ κα-|θορμίσον(ται) | ὅκῃ καθορμίσονται | 'ὅκῃ καθορμίσονται] ὀκεῖκα θορμίσονται A. ὤκηκα θορμίσονται G.' (OCR garbled) | cannot decide | ῃ/ει |
| 25,27 | ἐπ' αὐτῇσιν ἑτέρῃσι | ἐπ' αὐτὴν ἕτεραι | 'αὐτὴν A. αὐτῇσι G. ἕτεραι] ἑταῖραι A.' | supports Dindorf's report of A for αὐτὴν; ἕτεραι/ἑταῖραι not decided |  |
| 25,27 | τῇσι | τῇσι | 'τῇσι] τισὶ A' | supports Dindorf's report of A | τισὶ |
| 25,28 | ἀπίκατο | ἀπίκατο | 'ἀπίκατο] ἀπείκατο A' | favours ι (supports us); minor itacism |  |
| 25,28 | θεοί μιν | θεοί μιν | 'μιν] μὲν A' | supports Dindorf's report of A | μὲν |
| 25,29 | ἐπιχωρίοισι | ἐπιχωρίοις | silent | supports Dindorf's text | ends -οις |
| 25,29 | ἰδοὺ (no δὴ) | ἰδοὺ δὴ | silent | supports Dindorf's text |  |
| 25,30 | παρακλέψας | παραχαράξας | silent | supports Dindorf's text |  |
| 25,30 | κ(αὶ) χρημα-|τίζειν | κεχρηματικέναι | silent | supports Dindorf's text | κεχρημα-|τικέ(ναι) |
| 25,31 | τῶι μωσῇ | τῷ Νῶε | silent | supports Dindorf's text | νῶε |
| 25,31 | καλέσας | καλεῖσθαι | silent | supports Dindorf's text |  |
| 25,32 | δηλωθήσεται | δειχθήσεται | silent | supports Dindorf's text |  |
| 25,32 | γενομέ(νην) | ὑπ(ὸ) | γενομένου | silent | supports Dindorf's text | l.33 begins with the ν(ου) sign also seen at l.32 κρό-|ν(ου); no ὑπό |
| 25,33 | ἐτερατεύ-|σατο· [..] λέξ[..]· | τερατευόμενος οὕτω λέγει· | silent | supports Dindorf's text | τερατευό-|μεν(ος)· οὕ(τω) λέγ(ει)· |
| 25,34 | ταῦτα βηρωσσὸς ἱστορεῖ | ταῦτα μὲν ὁ Βήρωσσος ἱστόρησε | 'Βήρωσσος] Vulgo Βηρωσσός' | supports Dindorf's text | μ(ὲν) ὁ and ἱστόρησε legible |
| 25,35 | χαλδαῖον | Χαλδαῖον | 'Χαλδαῖον Scaliger … et Eusebius. Χαλδαίων G.' (A not named) | cannot decide | ending abbreviated |
| 25,37 | ἔφη κ(αὶ) | εἴρηκε | silent | supports Dindorf's text |  |
| 25,41 | τοῖς ἄλλοις | τοῖς ἄνω | silent | supports Dindorf's text |  |
| 26,2 | ὁμοίως ἔχοντα | ὅμοιον κατὰ | silent | supports Dindorf's text |  |
| 26,4 | σιωπᾷ | οὐδὲν εἶπεν | 'Vulgo Ἀβυδινός' only | supports Dindorf's text |  |
| 26,5 | δ' αὐτ(ὸν) σάρους ι´ | δὲ αὐτὸν ὄγδοον σάρους δέκα | silent | supports Dindorf's text | ὄγδοον written |
| 26,8 | ἐκ τ(ῶν) χαλδαϊκῶν | ἐκ τ[ῶν τ]ὰ Χαλδαϊκὰ (OCR 'ἐκ τὰ Χαλδαϊκὰ') | — | supports Dindorf for χαλδαϊκὰ; presence of τ(ῶν) cannot decide | recapture |

Notable: our A-final had several misreadings the image corrects toward Dindorf (e.g. 18,16 ταύτας κριθαῖς; 18,21 τὸν ὁμορροῦντα; 19,27 αὖθις παρακατιὼν … θ´; 19,30 ἀναγεγράφθαι; 20,20 ἔξεστι … ἐπιβάλλειν βουλομένοις; 25,30–34 the whole Syncellus comment). Conversely the image keeps A's own readings where Dindorf or Goar normalised: Ἐκ τῶν ἀλεξάνδρου (18,6), ὑπὸ (20,19), ἀποδείξοι, Ὠάννην, ἀμήμεντος, ἄλλοι τοί τε, no μὲν after προσημαίνει, οἱ δὲ, ἐκδεκομένους; and the transmitted readings σίσαμον, ἰχθύας, τούτωι, σκοτίζοντας, τὸ (25,21), πέριξ, παρ' αὐτὸν, ναυπηγήσαντα, which A-final had silently normalised.

## Unresolved words

- decided by collation, compatible with image: 92
- not decided: 15
- decided against A-final: image + collation: 24

Full list in the JSON (`unresolved_decided`). No clear image reading was overridden: where the image is clear and differs from Dindorf it is kept and the item marked 'not decided' or recorded under 'supports us'.

## Recapture list

| A | what |
|---|---|
| 18,14 | φέρειν / φύειν |
| 18,15 | ἐκ[..] | σεθον / ῥίζας ἐσθίεσθαι |
| 18,30 | ὑποδεικνύ(ειν) / ὑποδεικνύναι |
| 18,31 | διδό(ναι) / παραδιδόναι |
| 18,32 | ἡλίου (no τοῦ δὲ) / τοῦ δὲ ἡλίου |
| 19,1 | [.]διφυεῖς / εἰδιφυεῖς |
| 19,11 | ὀμόρκα / Ὁμόρωκα |
| 19,15 | πεφυσιολογῆσθ(αι) / πεφυσιολογῆσθαι |
| 19,16 | γεγενημένων / γεγεννημένων |
| 19,16 | τὸ ἐ[.]ρυὲν / τὸ ῥυὲν |
| 19,21 | ἀφελόντα / ἀφελόντι |
| 19,30 | κατ' ὄναρ / κατὰ τὸν ὕπνον (Schoene, Müller) |
| 19,32 | θάψ(αι) / θεῖναι (Schoene, Müller) |
| 19,33 | σιππάροις / Σισπάροις (Müller: 'Σιππάροις Scaliger') |
| 19,40 | καθίσῃ / καθίσαι (Schoene, Müller) |
| 19,40 | ἐληλυθέναι / ἐλθεῖν (Schoene, Müller) |
| 20,11 | εἰπεῖν τε / εἶπέ τε (Schoene, Müller) |
| 20,19 | δὲ (after ἀλεξ(άνδρου)) / — |
| 25,10 | λέγ(ει) / λέγεται |
| 25,13 | παντιβίβλ(ων) (also 25,15.16.35.39.40; 26,1) / Παντιβίβλων |
| 25,17 | σὰ· [.]νῆ / -εῖς γῆν (Dindorf) / διφυὲς γῆν (G) |
| 25,18 | μεθ' ὃν μ[..]· / μεθ' ὃν |
| 25,23 | σιππάροισιν / Σισπάροισιν |
| 25,25 | ἐπεί τε ὧν / Dindorf's conjecture (OCR 'ἐπεὶ ὕων') |
| 25,26 | ὅκῃ κα-|θορμίσον(ται) / ὅκῃ καθορμίσονται |
| 25,35 | χαλδαῖον / Χαλδαῖον |
| 26,8 | ἐκ τ(ῶν) χαλδαϊκῶν / ἐκ τ[ῶν τ]ὰ Χαλδαϊκὰ (OCR 'ἐκ τὰ Χαλδαϊκὰ') |

## Blocks

- **HEAD_POL**: A p18 l.6 'Ἐκ τῶν ἀλεξάνδρου' – l.9 'γραμμένα:'; Dindorf 50,1–50,5
- **POL**: A p18 l.9 'βηρωσσὸς δ(ὲ)' – p20 l.19 'βα-|βυλῶνα·'; Dindorf 50,6–56,3; Müller fr.1 §§1–6 (50,6–53,15), fr.4 (53,16–19), fr.7 §§1–7 (53,19–56,3)
  - frames inside: p19 l.23–24 'ταῦτά φησιν ὁ πολυΐστωρ … φάσκειν' (53,14–15) Polyhistor
  - frames inside: p19 l.24–26 'ἐν δ(ὲ) τῆι δευτέραι … κατακλυσμοῦ' (53,16–19) Polyhistor's summary of Book 2 = Müller fr.4
  - frames inside: p19 l.26–28 'λέγει γὰρ ὁ αὐτὸς ἀλέξανδρος … οὕτως' (53,19–20) Polyhistor/Syncellus frame = start of Müller fr.7
  - syncellus asides: p19 l.12 'κατὰ δ(ὲ) ἰσόψηφον σελήνη' (52,18–19), so Müller (Eusebius omits it)
- **SYN_after_POL**: A p20 l.19 'τούτων δὴ' – l.20 and beyond scope; Dindorf 56,4 ff.
- **HEAD_ABY**: A p25 l.9; Dindorf 69,1–2
- **ABY**: A p25 l.10 'χαλδαίων μὲν' – l.29 'παρείχετο·'; Dindorf 69,3–70,15
  - syncellus asides: p25 l.20–21 'κ(αὶ) π(ερὶ) τοῦ κατακλυσμοῦ· παρόμοια μ(ὲν)· οὐκ ἀπαραλλα-|κ(τα) λέγ(ει) οὕτως·' (70,1–2): the excerptor's transition
  - kings: p25 l.10 – l.20 'σάρους ρκ´·' (69,3–70,1)
  - flood: p25 l.21 'μετὰ εὐεδώρεσχον' – l.29 'παρείχετο·' (70,2–15)
- **SYN_comment**: A p25 l.29 'ἰδοὺ δὴ' – l.34 'οὕ(τω) λέγ(ει)·'; Dindorf 70,15–71,4
  - includes the introduction of Apollodorus 'πρὸς τούτοις κ(αὶ) ἀπολλόδωρ(ος) ὁμοίως τούτοις τερατευό-|μεν(ος) οὕ(τω) λέγ(ει)·' (71,3–4)
- **APO**: A p25 l.34 'ταῦτα μ(ὲν) ὁ βηρωσσὸς ἱστόρησε' – p26 l.8 'σάρους δ(ὲ) ρκ´·'; Dindorf 71,4–72,8; Müller fr.6
  - syncellus asides: p25 l.36 'τ(ὸν) μυσαρ(ὸν) ὠάνν(ην)' (71,8–9; Schoene brackets it)
  - syncellus asides: p25 l.37–38 'ὅπερ ἀλέξανδρ(ος) προλαβὼν … μετὰ σάρους κϛ´·' (71,9–11; Schoene brackets it)
  - syncellus asides: p26 l.4 'π(ερὶ) τούτου ἀβυδηνὸς οὐδὲν εἶπ(εν)·' (72,2; Müller and Schoene bracket it)
- **SYN_after_APO**: A p26 l.8 'Ταῦτά μοι …' and beyond; Dindorf 72,9 ff.

## Segmentation

74 Berossus sentence units (POL 47, ABY 16, APO 11), plus 8 non-Berossus units (lemmata, Syncellus' comments and asides; no BER refId).
POL § numbers run continuously over Müller: §1–6 = fr. 1 §§1–6, §7 = fr. 4, §8–14 = fr. 7 §§1–7. This does not match the plan's §3.2 examples (BER-POL-4.1 = Oannes, BER-POL-14.1 = flood): here Oannes is §3 and the flood §8–14. **The § numbering must be re-based on Jacoby/BNJ once O5 is resolved**; until then the refIds are provisional. ABY §1 king list, §2 flood; APO §1 (Müller fr. 6). The Greek in the segments uses the proposed post-collation reading.

| refId | Müller | Dindorf | Greek (start) |
|---|---|---|---|
| HEAD-POL |  | 50,1 | Ἐκ τῶν ἀλεξάνδρου τοῦ πολυΐστορος. π(ερὶ) τῶν πρὸ τοῦ κατακλυσμοῦ βασι… |
| BER-POL-1.1 | Müller fr.1 §1 | 50,5 | βηρωσσὸς δ(ὲ) ἐν τῇ πρώτῃ τῶν βαβυλωνιακῶν φησὶ γενέσθ(αι) μ(ὲν) αὐτ(ὸ… |
| BER-POL-1.2 | Müller fr.1 §1 | 50,7 | ἀναγραφὰς δ(ὲ) πολλῶν ἐν βαβυλῶνι φυλάττεσθ(αι)· μετὰ πολλῆς ἐπιμελεία… |
| BER-POL-1.3 | Müller fr.1 §1 | 50,9 | περιέχειν δ(ὲ) τὰς ἀναγραφὰς ἱστορίας· περὶ τοῦ οὐ(ρα)νοῦ κ(αὶ) θαλάσσ… |
| BER-POL-2.1 | Müller fr.1 §2 | 50,11 | κ(αὶ) πρῶτον μ(ὲν) τὴν βαβυλωνί(ων) γῆν φησὶ κεῖσθ(αι) ἐπὶ τοῦ τίγριδο… |
| BER-POL-2.2 | Müller fr.1 §2 | 50,12 | φέρειν δ' αὐτὴν πυροὺς ἀγρίους· κ(αὶ) κριθὰς κ(αὶ) ὄχρον κ(αὶ) σίσαμον… |
| BER-POL-2.3 | Müller fr.1 §2 | 50,15 | [...] [.]ικας κ(αὶ) μῆλα· κ(αὶ) τὰ λοιπὰ ἀκρόδρυα· κ(αὶ) ἰχθύας κ(αὶ) … |
| BER-POL-2.4 | Müller fr.1 §2 | 50,16 | εἶ(ναι) δ(ὲ) αὐτῆς· τὰ μ(ὲν) κ(α)τ(ὰ) τὴν ἀραβίαν μέρη· ἄνυδρά τε κ(αὶ… |
| BER-POL-2.5 | Müller fr.1 §2 | 50,19 | ἐν δ(ὲ) τῇ βαβυλῶνι· πολὺ πλῆθος ἀν(θρώπ)ων γενέσθ(αι)· ἀλλοεθνῶν κατο… |
| BER-POL-3.1 | Müller fr.1 §3 | 51,2 | ἐν δ(ὲ) τῶι πρώτωι ἐνιαυτῶι φανῆ(ναι) ἐκ τῆς ἐρυθρᾶς θαλάσσης· κ(α)τ(ὰ… |
| BER-POL-3.2 | Müller fr.1 §3 | 51,7 | εἶ(ναι) δ(ὲ) αὐτῷ φωνὴν ἀν(θρώπ)ου· τὴν δ(ὲ) εἰκόνα αὐτοῦ ἔτι κ(αὶ) νῦ… |
| BER-POL-3.3 | Müller fr.1 §3 | 51,8 | τοῦτο δ(ὲ) φησὶ τὸ ζῶον· τὴν μ(ὲν) ἡμέραν διατρί[...] μετὰ τῶν ἀν(θρώπ… |
| BER-POL-3.4 | Müller fr.1 §3 | 51,15 | ἀπὸ δ(ὲ) τοῦ χρόνου ἐκείνου· οὐδὲν ἄλλο περισσὸν εὑρεθῆ(ναι)·… |
| BER-POL-3.5 | Müller fr.1 §3 | 51,17 | ἡλίου δύναντ(ος)· τὸ ζῶον τουτονὶ· ὠάννην δῦναι πάλιν ἐς τὴν θάλασσαν·… |
| BER-POL-3.6 | Müller fr.1 §3 | 51,18 | ὕστερον δ(ὲ) φανῆ(ναι) κ(αὶ) ἕτερ(α) ζῶα· ὅμοια τούτωι· περὶ ὧν ἐν τῆι… |
| BER-POL-3.7 | Müller fr.1 §3 | 51,19 | τ(ὸν) [.] ὠάννην· π(ερὶ) γενεᾶς κ(αὶ) πολιτείας γράψ(αι)· κ(αὶ) π(αρα)… |
| BER-POL-4.1 | Müller fr.1 §4 | 51,21 | γενέσθ(αι) φησὶ χρόνον· ἐν ᾧ τὸ πᾶν σκότος κ(αὶ) ὕδωρ εἶ(ναι)· κ(αὶ) ἐ… |
| BER-POL-4.2 | Müller fr.1 §4 | 52,2 | ἀν(θρώπ)ους γὰρ διπτέρους γεννηθῆ(ναι)· ἐνίους δ(ὲ) κ(αὶ) τετραπτέρους… |
| BER-POL-4.3 | Müller fr.1 §4 | 52,8 | ζωογονηθῆ(ναι) δ(ὲ) κ(αὶ) ταύρους· ἀν(θρώπ)ων κεφαλὰς ἔχοντ(ας)· κ(αὶ)… |
| BER-POL-4.4 | Müller fr.1 §4 | 52,12 | κ(αὶ) ἄλλα δ(ὲ) ζῶα παντοδαπῶν θηρίων μορφ(ὰς) ἔχοντα·… |
| BER-POL-4.5 | Müller fr.1 §4 | 52,13 | πρὸς δ(ὲ) τούτοις· ἰχθύας· κ(αὶ) ἑρπετὰ· κ(αὶ) ὄφεις· κ(αὶ) ἄλλα ζῶα π… |
| BER-POL-4.6 | Müller fr.1 §4 | 52,16 | ἄρχειν δ(ὲ) τούτων πάντων γυναῖκα· ᾗ ὄνομα ὀμόρκα· εἶ(ναι) δ(ὲ) τούτωι… |
| BER-POL-5.1 | Müller fr.1 §5 | 52,19 | οὕτως δ(ὲ) τῶν ὅλων συνεστηκότων· ἐπανελθόντα βῆλον· σχίσαι τὴν γυναῖκ… |
| BER-POL-5.2 | Müller fr.1 §5 | 53,2 | ἀλληγορικῶς δ(ὲ) φησὶν· τοῦτο πεφυσιολογῆσθ(αι)·… |
| BER-POL-5.3 | Müller fr.1 §5 | 53,2 | ὑγροῦ γὰρ ὄντος τοῦ παντός· κ(αὶ) ζώων ἐν αὐτῶι γεγενημένων· τοῦτον τ(… |
| BER-POL-6.1 | Müller fr.1 §6 | 53,6 | τ(ὸν) δ(ὲ) βῆλον· ὃν δία μεθερμηνεύουσιν· μέσον τεμόντα τὸ σκότ(ος)· χ… |
| BER-POL-6.2 | Müller fr.1 §6 | 53,9 | ἰδόντα δ(ὲ) τὸν βῆλον χώραν ἔρημον κ(αὶ) καρποφόρον· κελεῦσαι ἑνὶ τῶν … |
| BER-POL-6.3 | Müller fr.1 §6 | 53,13 | ἀποτελέσ(αι) δ(ὲ) τὸν βῆλον κ(αὶ) ἄστρα· κ(αὶ) ἥλιον κ(αὶ) σελήνην· κ(… |
| BER-POL-6.4 | Müller fr.1 §6 | 53,13 | ταῦτά φησιν ὁ πολυΐστωρ ἀλέξανδρος. τ(ὸν) βηρωσσὸν ἐν τῆι πρώτηι φάσκε… |
| BER-POL-7.1 | Müller fr.4 | 53,14 | ἐν δ(ὲ) τῆι δευτέραι τοὺς ι´ βασιλέας τῶν χαλδαίων· κ(αὶ) τὸν χρόνον τ… |
| BER-POL-8.1 | Müller fr.7 §1 | 53,17 | λέγει γὰρ ὁ αὐτὸς ἀλέξανδρος· ὡς ἀπὸ τῆς γραφῆς τῶν χαλδαίων· αὖθις πα… |
| BER-POL-8.2 | Müller fr.7 §1 | 53,20 | ἀρδάτου δ(ὲ) τελευτήσαντ(ος)· τ(ὸν) υἱὸν αὐτοῦ ξίσουθρον· βασιλεῦσαι σ… |
| BER-POL-8.3 | Müller fr.7 §1 | ~54,3 | ἀναγεγράφθ(αι) δ(ὲ) τ(ὸν) λόγον οὕτως·… |
| BER-POL-9.1 | Müller fr.7 §2 | ~54,3 | τὸν κρόνον αὐτῷ· κατὰ τ(ὸν) ὕ⟨πν⟩ον ἐπιστάντα φάναι· μηνὸς δαισίου ιε´… |
| BER-POL-9.2 | Müller fr.7 §2 | ~54,6 | κελεῦσαι οὖν διὰ γραμμάτων πάντων ἀρχὰς κ(αὶ) μέσα κ(αὶ) τελευτὰς· ὀρύ… |
| BER-POL-9.3 | Müller fr.7 §2 | ~54,10 | ἐρωτώμενον δ(ὲ)· ποῦ πλεῖ φάναι· πρὸς τοὺς θεοὺς· εὐξάμενον ἀν(θρώπ)οι… |
| BER-POL-10.1 | Müller fr.7 §3 | ~54,11 | τὸν δ' οὐ παρακούσαντα· ναυπηγήσαντα σκάφος· τὸ μ(ὲν) μῆκος σταδίων πέ… |
| BER-POL-11.1 | Müller fr.7 §4 | ~54,16 | γενομένου δ(ὲ) τοῦ κατακλυσμοῦ· κ(αὶ) εὐθέως λήξαντ(ος)· τ(ῶν) ὀρνέων … |
| BER-POL-11.2 | Müller fr.7 §4 | ~54,18 | τ(ὸν) δ(ὲ) ξίσουθρον ⟨πάλιν⟩ μετά τινας ἡμέρας ἀφιέναι τὰ ὄρνεα· ⟨ταῦ⟩… |
| BER-POL-11.3 | Müller fr.7 §4 | ~54,20 | τὸ δ(ὲ) τρίτ(ον) ἀφεθέντα· οὐκέτι ἐλθ(εῖν) ἐς τὸ πλοῖον·… |
| BER-POL-11.4 | Müller fr.7 §4 | ~54,21 | τὸν δ(ὲ) ξίσουθρον ἐννοηθῆ(ναι)· γῆν ἀναπεφηνέ(ναι)· διελόντα τε τ(ῶν)… |
| BER-POL-12.1 | Müller fr.7 §5 | ~55,6 | τοὺς δ' ὑπομείναντ(ας) ἐν τῶι πλοίωι· μὴ ἐσπορευομένων· τ(ῶν) περὶ τ(ὸ… |
| BER-POL-12.2 | Müller fr.7 §5 | ~55,7 | τ(ὸν) δ(ὲ) ξίσουθρον· αὐτὸν μ(ὲν) αὐτοῖς οὐκέτι ὀφθῆ(ναι)· φωνὴν δ' ἐκ… |
| BER-POL-12.3 | Müller fr.7 §5 | ~55,11 | τῆς δ' αὐτῆς τιμῆς· κ(αὶ) τὴν γυναῖκα αὐτοῦ· κ(αὶ) τὴν θυγατέρα· κ(αὶ)… |
| BER-POL-13.1 | Müller fr.7 §6 | ~55,13 | εἰπεῖν τε αὐτοῖς· ὅτι ἐλεύσον(ται) πάλιν ἐς βαβυλῶνα· κ(αὶ) ὡς εἵμαρ(τ… |
| BER-POL-13.2 | Müller fr.7 §6 | ~55,15 | τοὺς δ' ἀκούσαντ(ας) ταῦτα· θῦσαί τε τοῖς θεοῖς· κ(αὶ) πέριξ πορευθῆ(ν… |
| BER-POL-14.1 | Müller fr.7 §7 | ~55,17 | τοῦ δ(ὲ) πλοίου τούτ(ου) κατακλιθέντ(ος) ἐν τῆι ἀρμενίαι· ἔτι μέρος τι… |
| BER-POL-14.2 | Müller fr.7 §7 | ~55,20 | ἐλθόντας οὖν τούτ(ους) ἐς βαβυλῶνα· τά τε ἐκ σισπάρων γράμματα ἀνορύξα… |
| SYN |  | 56,2 | τούτων δὴ· ὑπὸ ἀλεξ(άνδρου) δὲ τοῦ πολυΐστορ(ος) ὡς ἀπὸ βηρωσσοῦ· τοῦ … |
| HEAD-ABY |  | 69,1 | Ἐκ τῶν ἀβυδηνοῦ· περὶ τῆς τῶν χαλδαίων βασιλείας:… |
| BER-ABY-1.1 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,3 | χαλδαίων μὲν τῆς σοφίης· π(ερὶ) τοσαῦτα·… |
| BER-ABY-1.2 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,3 | βασιλεῦσαι δ(ὲ) τῆς χώρας· πρῶτον, λέγ(ει) ἄλωρ(ον)· τ(ὸν) δ(ὲ) [.]π[.… |
| BER-ABY-1.3 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,4 | βασιλεῦσαι δ(ὲ) σάρους ι´·… |
| BER-ABY-1.4 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,6 | σάρος δ' ἐστὶν χ´ κ(αὶ) ͵γ´ ἔτεα· νῆρος δ' χ´· σῶσσος δ' ξ´·… |
| BER-ABY-1.5 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,6 | μετὰ δ(ὲ) τοῦτον ἀλάπαρον [..]ξ[..] σάρους γ´· μεθ' ὃν ἀμήλλαρ(ος) ἐκ … |
| BER-ABY-1.6 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,9 | μεθ' ὃν ἀ[.]μένων· ἐκ παντιβίβλ(ων)· ἦρξε σάρους ιβ´·… |
| BER-ABY-1.7 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,11 | μεθ' ὃν μεγάλαρ(ος) ἐκ παντιβίβλ(ων) ἦρξε(ν) σάρους ιη´·… |
| BER-ABY-1.8 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,12 | εἶτα δάως ποιμὴν· ἐκ παντιβίβλ(ων)· ἐβασίλευσε σάρους ι´· ἐφ' οὗ δ´ δι… |
| BER-ABY-1.9 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,15 | ἐπὶ δ(ὲ) τοῦ μετὰ ταῦτα· εὐεδωρέχου· ἀνω· δάφος·… |
| BER-ABY-1.10 | Abydenus king list (Müller's Berosus notes cite 'Abyden. fr. 1'; FHG IV not in inputs) | 69,15 | μεθ' ὃν μ[..]· ἄλλοι τοί τε ἦρξαν· κ(αὶ) σίσουθρος ἐπὶ τούτοις· ὡς τοὺ… |
| SYN-aside |  | 70,1 | κ(αὶ) π(ερὶ) τοῦ κατακλυσμοῦ· παρόμοια μ(ὲν)· οὐκ ἀπαραλλακ(τα) λέγ(ει… |
| BER-ABY-2.1 | Abydenus flood (FHG IV not in inputs) | 70,2 | μετὰ εὐεδώρεσχον· ἄλλοι τινὲς ἦρξαν· κ(αὶ) σίσιθρ(ος)· τὸ δὴ κρόν(ος) … |
| BER-ABY-2.2 | Abydenus flood (FHG IV not in inputs) | 70,4 | κελεύ(ει) δ(ὲ) πᾶν ὅ τι γραμμάτων ἦν ἐχόμενον· ἐν ἡλίου π(όλει) τῆι ἐν… |
| BER-ABY-2.3 | Abydenus flood (FHG IV not in inputs) | 70,5 | σίσιθρος δ(ὲ) ταῦτα ἐπιτελέα ποιήσας· εὐθέως ἐπ' ἀρμενίης· ἀνέπλωε· κ(… |
| BER-ABY-2.4 | Abydenus flood (FHG IV not in inputs) | 70,7 | τρίτῃ δ' ἡμέρῃ ἐπεί τε ὧν ἐκόπασε· μετίει τῶν ὀρνίθων· περιὴν ποιεύμεν… |
| BER-ABY-2.5 | Abydenus flood (FHG IV not in inputs) | 70,11 | ὡς δ(ὲ) τισὶ τρίτῃσιν εὐτύχεεν ἀπίκατο γὰρ δὴ πηλ(οῦ)· κατάπλεοι τοὺς … |
| BER-ABY-2.6 | Abydenus flood (FHG IV not in inputs) | 70,12 | τὸ δ(ὲ) πλοῖο(ν) ἐν ἀρμενίηι· περίαπτα· ξύλων ἀλεξιφάρμακα· κ(αὶ) τοῖσ… |
| SYN |  | 70,14 | ἰδοὺ δὴ κ(αὶ) οὗτ(ος) ἐξηλλαγμένῃ τινὶ φράσει· τὰ μωσαϊκὰ παραχαράξας·… |
| BER-APO-1.1 | Müller fr.6 (no §§) | 71,4 | ταῦτα μ(ὲν) ὁ βηρωσσὸς ἱστόρησε· πρῶτον γενέσθ(αι) βασιλ(έα)· ἄλωρον· … |
| BER-APO-1.2 | Müller fr.6 (no §§) | 71,5 | βασιλεῦσ(αι) δ(ὲ) σάρους ι´· κ(αὶ) καθεξῆς ἀλάπαρον· κ(αὶ) ἀμήλωνα τ(ὸ… |
| SYN-aside |  | 71,8 | ὅπερ ἀλέξανδρ(ος) προλαβὼν· εἴρηκε φανῆ(ναι)· τ(ῷ) πρώτωι ἔτ(ει)· οὗτ(… |
| BER-APO-1.3 | Müller fr.6 (no §§) | 71,10 | εἶτα μεγάλαρον ἐκ παντιβίβλων πόλεως· βασιλεῦσ(αι) δ' αὐτ(ὸν)· σάρους … |
| BER-APO-1.4 | Müller fr.6 (no §§) | 71,13 | κ(α)τ(ὰ) τοῦτον πάλιν φησὶ φανῆ(ναι)· ἐκ τῆς ἐρυθρ(ᾶς) ἀννήδωτ(ον)· δ´… |
| BER-APO-1.5 | Müller fr.6 (no §§) | 71,16 | εἶτα ἄρξαι εὐεδώραχον ἐκ παντιβίβλ(ων)· κ(αὶ) βασιλεῦσ(αι) σάρους ιη´·… |
| BER-APO-1.6 | Müller fr.6 (no §§) | 71,16 | ἐπὶ τ(ού)τ(ου) φησὶν ἄλλ(ον) φανῆ(ναι) ἐκ τῆς ἐρυθρᾶς θαλάσσης· ὅμοιον… |
| BER-APO-1.7 | Müller fr.6 (no §§) | 71,19 | τούτ(ους) δ(έ) φησιν πάντ(ας)· τὰ ὑπὸ ὠάννου κεφαλαιωδῶς ῥηθέντα· κ(α)… |
| SYN-aside |  | 72,1 | π(ερὶ) τούτου ἀβυδηνὸς οὐδὲν εἶπ(εν)·… |
| BER-APO-1.8 | Müller fr.6 (no §§) | 72,1 | εἶτα ἄρξαι ἀμέμψινον χαλδαῖον ἐκ λαράγχων· βασιλεῦσ(αι) δ' αὐτ(ὸν) ὄγδ… |
| BER-APO-1.9 | Müller fr.6 (no §§) | 72,3 | εἶτα ἄρξαι ὠτιάρτην χαλδαῖον ἐκ λαράγχων· βασιλεῦσ(αι) δ(ὲ) σάρους η´·… |
| BER-APO-1.10 | Müller fr.6 (no §§) | 72,4 | ὠτιάρτ(ου) δ(ὲ) τελευτήσαντ(ος)· τ(ὸν) υἱὸν αὐτοῦ ξίσουθρον· βασιλεῦσα… |
| BER-APO-1.11 | Müller fr.6 (no §§) | 72,6 | ὡς γίνεσθ(αι) ὁμοῦ πάντας βασιλέας ι´· σάρους δ(ὲ) ρκ´·… |
| SYN |  | 72,7 | Ταῦτά μοι ἐκ τ(ῶν) χαλδαϊκῶν μεγαλαυχούντ[..]·… |
