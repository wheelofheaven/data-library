# Works and Days 109–201 — sign-off package

**Book:** `works-and-days-woh`, chapter 1 (the five races)
**Status:** `stable` · **Version:** `1.0.0` · signed off by the founder 2026-12-14 (177 papyrus present printed; δαίμονες = 'spirits'; items 3–7 accepted as recommended) · compiled 2026-12-14
**Copy text:** Paris, BnF grec 2771 (C, 10th c.), with papyrus readings where legibly preserved (oldest-witness rule, founder rulings 2026-12-14).

## Summary

| | |
|---|---|
| Line objects | 96 (C lacks 120 and 169; 173a–e from papyri) |
| Papyrus readings printed over C | 5 (146, 150, 159, 168, 174) |
| Papyrus-only fragment lines | 5 (173a–e) |
| Lines with commentary | 43 |
| Overlay glossary | v1.0.1 — 27 entries: 26 direct, 1 inferred |
| Central glossary | unchanged (pinned 2.93.0) |
| Reviewer, lines | 86 approve, 8 revise, 2 flag-for-human (revisions applied after review) |
| Reviewer, glossary | 1 revise, 22 approve, 2 flag-for-human |
| Lens leakage | 0 flags |

## Items requiring decision

1. **177 tense.** C has the future παύσονται ("will cease"). P.Genav. 94 + P.Berol. 7784 preserves ]αύονται (present), and Rzach 1902 independently reports ΠΑΥΟΝΤΑΙ from the same codex. Under the copy-text rule the present enters the text ("never by day do they cease"). **Recommended: accept.**
2. **δαίμονες** — "spirits" (as in the Theogony translation) or "daimones". Sets the precedent for later Greek texts. **Recommended: "spirits".**
3. **μερόπων ἀνθρώπων** — "mortal men", the same English as θνητῶν ἀνθρώπων at 123 and 201. **Recommended: keep.**
4. **"Troia"** for Τροίη at 165 (Ionic forms normalised, as with Hestia). **Recommended: keep.**
5. **166** — omitted by P.Berol. 21107. Your ruling kept it with a note; the question is only whether the reader page marks it. **Recommended: note in commentary only, no mark in the text.**
6. **Overlay mechanism** — extension entries keep their home ids with an `extends` pointer; a tool that merged all overlays by id would see duplicates. **Recommended: accept; the book builder resolves it.**
7. **Overlay version** — 1.0.1 although this pass also modified entries; v1.0.0 never shipped. **Recommended: 1.0.1.**

Settled, no decision needed: **137** καί is clear on the image (rechecked 2026-12-14; faint gloss ἔθιμα above ἤθεα); **134** ἐδύνατο is a slip for ἐδύναντο (metre), rendered "they could not"; **126** plural "they received" (Reviewer concurs).

## Open checks (do not block sign-off)

- C on a better image: 111, 121, 122, 126, 135, 138, 142 and some light points.
- P.Oxy. 3222 needs a second reader (image download is bot-gated; one reader only). Lines 146 and 150 also rest on P.Berol. 21107.
- Geneva images for P.Genav. 94 (113, 160, 177).
- P.Strasb. gr. 2684 (2nd c., 122–138, 163–174), not yet in our layer.

## Reviewer fact checks

- Evelyn-White wording: 'pure spirits dwelling on the earth', 'wherever they dwell', 'men never rest' — **verified** (Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14)
- Evelyn-White wording for absent line 120 quoted as 'rich in flocks, dear to the blessed gods' — **fails: actual 'rich in flocks and loved by the blessed gods' (ERGA-119)** (Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14)
- Other Evelyn-White quotations ('blessed spirits of the underworld by men', 'royal right', 'sprung from ash-trees', 'fearful men', 'deeds of violence', 'violent dealing', 'the fear of the gods', 'praise', 'at their birth', 'seven-gated Thebe') — **verified** (Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14)
- Plato, Cratylus 397e–398a quotes Op. 122 with ἁγνοί — **verified in part: 397e quotes 121 (κατὰ μοῖρ' ἐκάλυψεν), 398a reads οἱ μὲν δαίμονες ἁγνοὶ ὑποχθόνιοι καλέονται / ἐσθλοί, ἀλεξίκακοι, φύλακες θνητῶν ἀνθρώπων. ἁγνοί and καλέονται are confirmed, but Plato has ὑποχθόνιοι, not the ἐπιχθόνιοι behind Evelyn-White's 'dwelling on the earth', so 'Plato quotes the passage in that form' is imprecise (ERGA-122)** (Perseus canonical-greekLit tlg0059.tlg005.perseus-grc2 (Burnet))
- Op. 124–125 recur at 254–255 — **verified verbatim (252–255: τρὶς γὰρ μύριοι … ἠέρα ἑσσάμενοι, πάντη φοιτῶντες ἐπ' αἶαν)** (Perseus canonical-greekLit tlg0020.tlg002)
- Iliad 3.381 (mist hiding a god's protégé) and 12.23 (ἡμιθέων γένος ἀνδρῶν) — **verified: 3.381 ἐκάλυψε δ' ἄρ' ἠέρι πολλῇ; 12.23 καὶ ἡμιθέων γένος ἀνδρῶν** (Perseus canonical-greekLit tlg0012.tlg001)
- Theogony 9, 66, 151–153, 223, 384, 991 and Iliad 12.283 as cited in commentary and glossary — **verified** (Perseus canonical-greekLit tlg0020.tlg001, tlg0012.tlg001)
- Rzach reports for C: ἐδύνατο (134), ἐδίδων m¹ (139), μεγάλοι τε later hand (148), θεῖον first-hand superscript (159), προτέρηι γενεῆι (160), ὤφειλον (174), γινόμενοι with ε added (181) — **consistent with the Rzach apparatus (OCR text)** (Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14))
- Rzach silent at 137, at 141 (θνητοί) and at 187 (οὔτε) — **fails: at 137 Rzach positively reports ἀνθρώποισι κατ' for the manuscripts; at 141 θνητοί is the majority manuscript reading and θνητοῖς a conjecture; at 187 οὔτε is the reading of all manuscripts and οὐδέ is the Aldine's** (Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14))
- 177 papyrus present awaits the Geneva images — **new information: Rzach reports ΠΑΥΟΝΤΑΙ for his papyrus B, which carries 174–180 (apparently P.Berol. 7784)** (Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14))

## Reviewer verdicts — lines

- **ERGA-109** — approve. Re-parsed: χρύσεον … γένος μερόπων ἀνθρώπων. 'Mortal men' for the formula is the conventional rendering, and the commentary says that μέροψ is not θνητός. The commentary also records that its meaning is uncertain (the editor's founder item 2 is a matter of house style). *Sources:* LSJ s.v. μέροψ; Chantraine, DELG s.v. μέροπες; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-110** — approve. ἀθάνατοι ποίησαν, with the participle phrase ὀλύμπια δώματ' ἔχοντες, rendered exactly. 'Made', not 'created', is the plain sense of ποιέω. *Sources:* LSJ s.v. ποιέω
- **ERGA-111** — approve. ἐπί + genitive of a ruler = 'in the time of' (LSJ ἐπί A.II). Reading C's ὅ τ' as ὅτ' is harmless: both the papyrus and the sense support it. οὐρανῷ is correctly a common noun here. *Sources:* LSJ s.v. ἐπί A.II; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-112** — approve. ὥς τε θεοί … ἔζωον ἀκηδέα θυμὸν ἔχοντες: 'like gods they lived, having a spirit free from care' is literal.
- **ERGA-113** — approve. νόσφιν ἄτερ τε πόνων καὶ ὀϊζύος: the redundant 'apart from and without' is kept honestly. The unverified Geneva reading is correctly left as a variant.
- **ERGA-114** — approve. γῆρας ἐπῆν … πόδας καὶ χεῖρας ὁμοῖοι: rendered exactly across the line break.
- **ERGA-115** — approve. τέρποντ' ἐν θαλίῃσι κακῶν ἔκτοσθεν ἁπάντων: literal and correct.
- **ERGA-116** — approve. θνῆσκον … ὥσθ' ὕπνῳ δεδμημένοι: 'died as if overcome by sleep' is correct. C's odd θ' does not affect the sense.
- **ERGA-117** — approve. ζείδωρος ἄρουρα 'grain-giving ploughland', with καρπὸν ἔφερε: correct.
- **ERGA-118** — approve. αὐτομάτη πολλόν τε καὶ ἄφθονον: 'of itself, abundant and unstinted' is exact. ἐθελημοί 'willingly' is correct.
- **ERGA-119** — revise. The English is correct. ἔργ' ἐνέμοντο = 'dwelt upon their lands' follows the standard construal, and LSJ ἔργον for tilled lands is borne out by Iliad 12.283 ἀνδρῶν πίονα ἔργα, which I verified. But the commentary misquotes the reference translation for the absent line 120: Evelyn-White has 'rich in flocks and loved by the blessed gods', not 'rich in flocks, dear to the blessed gods'. Correct the quotation, or drop the quotation marks. *Sources:* Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; Iliad 12.283 (Perseus canonical-greekLit tlg0012.tlg001)
- **ERGA-121** — approve. αὐτὰρ ἐπεί κεν … κατὰ γαῖα κάλυψεν: 'But when the earth covered over this race' is correct. C's κεν (Rzach reports κε/κεν in part of the tradition) does not affect the English. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-122** — revise. The English renders C's τοὶ μὲν δαίμονές εἰσι Διὸς μεγάλου διὰ βουλάς exactly. The commentary's witness statement needs correcting. (1) Rzach shows that C's form of 122–123 is that of the Hesiodic manuscripts as a whole ('libri'). The ἁγνοί/καλέονται/ἀλεξίκακοι form comes from the indirect tradition (Plato, Aristides, Olympiodorus, Theodoretus, Proclus) and was adopted by modern editors. So 'That form is not in C' should read 'That form is in no manuscript of Hesiod'. (2) Plato does not quote 'that form' exactly. Cratylus 398a (Burnet) reads οἱ μὲν δαίμονες ἁγνοὶ ὑποχθόνιοι καλέονται, / ἐσθλοί, ἀλεξίκακοι, φύλακες θνητῶν ἀνθρώπων, with ὑποχθόνιοι 'beneath the earth', not the ἐπιχθόνιοι behind Evelyn-White's 'dwelling on the earth', and 397e has κατὰ μοῖρ' ἐκάλυψεν at 121. Proposed wording: 'Plato quotes a form with ἁγνοί, καλέονται and ἀλεξίκακοι (Cratylus 397e–398a, where his best manuscripts read ὑποχθόνιοι); Evelyn-White's Greek has ἐπιχθόνιοι.' I verified the Evelyn-White quotation 'pure spirits dwelling on the earth'. *Sources:* Plato, Cratylus 397e–398a (Burnet OCT via Perseus canonical-greekLit tlg0059.tlg005, checked 2026-12-14); Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; LSJ s.v. δαίμων
- **ERGA-123** — approve. ἐσθλοὶ ἐπιχθόνιοι φύλακες θνητῶν ἀνθρώπων: 'good ones, upon the earth, guardians of mortal men' is exact.
- **ERGA-124** — approve. οἵ ῥα φυλάσσουσί τε δίκας καὶ σχέτλια ἔργα: correct. ἔργα = 'deeds' here.
- **ERGA-125** — approve. ἠέρα ἑσσάμενοι = 'clothed in mist' (epic ἀήρ). I verified the cited parallels: Iliad 3.381 ἐκάλυψε δ' ἄρ' ἠέρι πολλῇ; Theogony 9 κεκαλυμμέναι ἠέρι πολλῇ. Op. 124–125 recur verbatim at 254–255 (Perseus Op. 252–255). The claim that 'some editors suspect the lines here' holds: Rzach 1902 brackets 124–125. *Sources:* Iliad 3.381; Theogony 9; Works and Days 254–255 (Perseus canonical-greekLit, checked 2026-12-14); Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. ἀήρ I
- **ERGA-126** — approve. The plural 'they received' is defensible. (a) The singular is itself unconfirmed: it is an open check on a poor image with ε/ο confusion, and Rzach records no ἔσχεν for C. (b) No singular subject is available: the sentence runs τοὶ μέν … δαίμονες … φύλακες … πλουτοδόται, all plural. A singular English verb would require inventing a subject. Reviewer note: the commentary's alternative, 'a collective construction with γένος (121)', is weak. γένος is the object of the temporal clause, and τοὶ μέν intervenes. I recommend dropping it so that the ε/ο explanation stands alone. The C form stays verbatim in the text field. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. ἔχω; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-127** — approve. δεύτερον αὖτε γένος πολὺ χειρότερον μετόπισθεν: exact.
- **ERGA-128** — approve. ἀργύρεον ποίησαν … ὀλύμπια δώματ' ἔχοντες: exact. 'Made' is consistent with the other making verbs.
- **ERGA-129** — approve. χρυσέῳ οὔτε φυὴν ἐναλίγκιον οὔτε νόημα: exact.
- **ERGA-130** — approve. ἑκατὸν … ἔτεα παρὰ μητέρι κεδνῇ: 'careful mother' is within LSJ κεδνός ('careful, diligent; dear'). *Sources:* LSJ s.v. κεδνός
- **ERGA-131** — approve. ἐτρέφετ' ἀτάλλων μέγα νήπιος ᾧ ἐνὶ οἴκῳ: 'was reared, playing, a great simpleton, in his own house' is accurate.
- **ERGA-132** — approve. ἀλλ' ὅτ' ἂρ ἡβήσῃ τε καὶ ἥβης μέτρον ἵκοιτο (C's subjunctive is confirmed by Rzach): rendered correctly as a general past temporal clause. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-133** — approve. παυρίδιον ζώεσκον ἐπὶ χρόνον ἄλγε' ἔχοντες: exact. The shift from singular παῖς to plural is the Greek's own.
- **ERGA-134** — approve. I verified the metrical argument by re-scanning the line: ἀφραδί|ῃς ὕβ|ριν γὰρ ἀ|τάσθαλον| οὐκ ἐδύ|ναντο. The fifth foot is οὐκ ἐ-δυ (a dactyl), so the sixth foot must begin -ναν-. With ἐδύνατο the sixth foot would begin with short -να- (υ in δύναμαι is short), which the hexameter does not allow. Rzach confirms that C has ἐδύνατο (others οὔ κε δύναντο), so the slip is C's, whether by a lost nasal or a missed suspension. The plural rendering is right. 'Reckless outrage' for ὕβριν ἀτάσθαλον is accurate. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. δύναμαι; LSJ s.v. ὕβρις; Fisher, Hybris (1992)
- **ERGA-135** — approve. ἀλλήλων ἀπέχειν, οὐδ' ἀθανάτοις θεραπεύειν: the dative after θεραπεύειν is irregular (the vulgate has the accusative ἀθανάτους), but the English 'serve the immortals' is the same either way. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-136** — approve. οὐδ' ἔρδειν μακάρων ἱεροῖς ἐπὶ βωμοῖς: 'make sacrifice on the holy altars of the blessed ones' is exact.
- **ERGA-137** — flag-for-human. Rzach's apparatus is not silent here. It prints ἀνθρώποις κατά as an editor's correction and gives ἀνθρώποισι κατ' as the reading of the manuscripts ('libri'). This is a positive report of κατ' that includes C, so the source's καί stands against a named collation of C, not against silence. If καί is confirmed, the English 'which is right for humans, and customary' is a fair but strained rendering: it turns the noun ἤθεα into a predicate adjective, and no edition construes it this way. If the image shows a κατ' compendium, the line should read 'as is right for humans in their dwellings' (Evelyn-White's sense, κατὰ ἤθεα) or '… according to their ways'. I could not reach the Gallica images (DNS failure), so this needs a human check of the image before sign-off. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. ἦθος; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; Theogony 66; Works and Days 67, 78 (Perseus)
- **ERGA-138** — approve. Ζεὺς Κρονίδης ἔκρυψε χολωσάμενος (C; vulgate χολούμενος): 'hid away in his anger' fits either form. οὕνεκα τιμάς runs on correctly. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-139** — approve. οὐκ ἐδίδων μακάρεσσι θεοῖς οἳ Ὄλυμπον ἔχουσιν: Rzach confirms ἐδίδων for C's first hand. The English is exact. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-140** — approve. Formula as at 121/156: exact.
- **ERGA-141** — revise. The English 'these, beneath the earth, are called blessed mortals' correctly renders C's nominative θνητοί. The commentary and the apparatus convention frame θνητοί as C departing from the vulgate, and that framing is wrong. Rzach's apparatus gives θνητοί for the bulk of the manuscripts (and Proclus). The dative θνητοῖς, which Evelyn-White's Greek prints and his 'by men' translates, is a modern conjecture that Rzach adopted with reference to Pindar's ἥρωες ἁγνοὶ πρὸς ἀνθρώπων καλεῦνται (fr. 133). Proposed wording: 'C, with most manuscripts, has the nominative θνητοί; the dative θνητοῖς of Rzach's text and Evelyn-White is a conjecture.' Rzach also seems to record a superscript γρ. θεοί in C, which the source should check. The note on ὑπο- (later hand over an erasure) matches Rzach. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; Pindar fr. 133 Snell-Maehler (as cited in Rzach ad loc.)
- **ERGA-142** — approve. δεύτεροι· ἀλλ' ἔμπης τιμὴ καὶ τοῖσιν ὀπηδῇ: 'second in rank; but nonetheless honor attends these too' is exact. ὀπηδῆ/ὀπηδεῖ does not affect the sense.
- **ERGA-143** — approve. Ζεὺς δὲ πατὴρ τρίτον ἄλλο γένος μερόπων ἀνθρώπων, with ποίησ' (144) brought forward as 'made': an acceptable redistribution across lines.
- **ERGA-144** — approve. χάλκειον … οὐκ ἀργυρέῳ οὐδὲν ὁμοῖον: exact.
- **ERGA-145** — revise. ἐκ μελιᾶν 'from ash-trees' is correct, and the commentary fairly records the Meliai (Theogony 187) and ash-spear readings. The revision concerns the English across 145–146; see 146. Proposed 145: 'from ash-trees, terrible and mighty, who cared for the groaning works of Ares'. *Sources:* LSJ s.v. μελία; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; West, Works and Days (1978), comm. ad 145
- **ERGA-146** — revise. Printing the papyrus ὕβριος over C's ὕβριες follows the copy-text rule and is correctly labelled (P.Berol. 21107). With the genitive, ἔργ' … στονόεντα governs both Ἄρηος and ὕβριος: 'the groaning works of Ares and of outrage'. The current English, '…the works of Ares, / full of groaning, and of outrage', invites the reading 'full of groaning and full of outrage', which is neither witness's construction. Proposed 146: 'and of outrage; nor any bread'. That moves στονόεντα into 145 as 'groaning', a redistribution like the one already made at 143–144. *Sources:* LSJ s.v. στονόεις; LSJ s.v. ὕβρις; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-147** — approve. οὐδέ τι σῖτον ἤσθιον, ἀλλ' ἀδάμαντος ἔχον κρατερόφρονα θυμόν: exact.
- **ERGA-148** — approve. ἄπλατοι = 'unapproachable' (LSJ ἄπλατος = ἄπλητος). Rzach gives ἄπλατοι for part of the tradition, ἄπλαστοι for the rest. The fill μεγάλη δέ is correctly labelled. Rzach reports C's μεγάλοι τε as a later hand over an erasure and the first hand as probably μεγάλη δέ, so the fill is well founded. I verified the parallels at Theogony 151 (ἄπλαστοι) and 153 (ἄπλητος). *Sources:* LSJ s.v. ἄπλατος; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Theogony 151–153 (Perseus)
- **ERGA-149** — approve. ἐξ ὤμων ἐπέφυκον ἐπὶ στιβαροῖσι μέλεσσι, verbatim = Theogony 152 (verified): 'that grew from their shoulders upon their sturdy limbs' is exact. *Sources:* Theogony 152 (Perseus)
- **ERGA-150** — approve. δέ τε from the papyri: 'Of bronze was their armor, and of bronze their houses' is correct. Rzach and Evelyn-White's Greek already print δέ τε, so this is not a departure from the vulgate. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-151** — approve. χαλκῷ δ' εἰργάζοντο· μέλας δ' οὐκ ἔσκε σίδηρος: exact.
- **ERGA-152** — approve. χείρεσσιν ὑπὸ σφετέρῃσι δαμέντες: 'overcome by their own hands' is exact.
- **ERGA-153** — approve. εὐρώεντα δόμον κρυεροῦ Ἀΐδαο: 'the dank house of chill Hades' is exact. The Hades normalization follows the signed-off convention.
- **ERGA-154** — approve. νώνυμοι (C; Rzach's text νώνυμνοι) 'nameless': correct. The concessive ἐκπάγλους περ ἐόντας is rendered correctly. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-155** — approve. εἷλε μέλας· λαμπρὸν δ' ἔλιπον φάος ἠελίοιο: exact.
- **ERGA-156** — approve. Formula: exact.
- **ERGA-157** — approve. αὖτις ἔτ' ἄλλο τέταρτον ἐπὶ χθονὶ πουλυβοτείρῃ: exact.
- **ERGA-158** — approve. Ζεὺς Κρονίδης ποίησε, δικαιότερον καὶ ἄρειον: exact.
- **ERGA-159** — approve. θεῖον from the papyrus, confirmed by C's first-hand superscript. Rzach has 'm. eadem superscr.' in C, which I verified. I also verified that Iliad 12.23 reads ἡμιθέων γένος ἀνδρῶν. 'A divine race of men, heroes' is accurate. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Iliad 12.23 (Perseus); LSJ s.v. θεῖος
- **ERGA-160** — approve. C's dative προτέρῃ γενεῇ (Rzach confirms C) is correctly kept against the unverified Geneva nominative. 'In the former generation' is exact. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-161** — approve. πόλεμός τε κακὸς καὶ φύλοπις αἰνή: exact.
- **ERGA-162** — approve. ὑφ' ἑπταπύλῳ Θήβῃ: 'below seven-gated Thebe' is correct for ὑπό + dative. The singular Thebe matches Evelyn-White and the signed-off Theogony convention.
- **ERGA-163** — approve. ὤλεσε μαρναμένους μήλων ἕνεκ' Οἰδιπόδαο: exact.
- **ERGA-164** — approve. ἐν νήεσσιν ὑπὲρ μέγα λαῖτμα θαλάσσης: exact.
- **ERGA-165** — approve. ἐς Τροίην ἀγαγών: 'it led to Troia' correctly keeps war (πόλεμος) as subject. 'Troia' applies the signed-off normalization rule (Parnassos, Hestia precedents). The cost to reader familiarity is a house-style matter that the editor has already escalated.
- **ERGA-166** — approve. ἔνθ' ἤτοι τοὺς μὲν θανάτου τέλος ἀμφεκάλυψε: exact. The omission in P.Berol. 21107 is stated honestly, per the founder ruling.
- **ERGA-167** — approve. δίχ' ἀνθρώπων βίοτον καὶ ἤθε' ὀπάσσας: 'abodes' is the Homeric sense of the plural (cf. Iliad 6.511). *Sources:* LSJ s.v. ἦθος I
- **ERGA-168** — approve. Papyrus ἐν πείρασι over C's ἐς πείρατα (Rzach's text and Evelyn-White's Greek also have ἐς πείρατα). Correctly labelled; 'at the ends of the earth' fits the locative. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-170** — approve. ναίουσιν ἀκηδέα θυμὸν ἔχοντες: exact.
- **ERGA-171** — approve. ἐν μακάρων νήσοισι παρ' Ὠκεανὸν βαθυδίνην: exact. Lower-case 'islands of the blessed' is defensible.
- **ERGA-172** — approve. ὄλβιοι ἥρωες, τοῖσιν μελιηδέα καρπόν: exact.
- **ERGA-173** — approve. τρὶς ἔτεος θάλλοντα φέρει ζείδωρος ἄρουρα: exact. The papyrus split is stated honestly.
- **ERGA-173a** — approve. Only ]νος ἐν[ survives. ἐν[ is open on the right and very likely the start of ἐν[βασιλεύει] (Rzach 169 ἐμβασιλεύει), so it is correctly not a whole word. '[…]' alone is right. *Sources:* DCLP 60068; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-173b** — approve. Whole words only: ἔλυσε and τε, with πατ[ and θε[ left untranslated. 'And' for τε stands in the right place relative to the lost words. Word division in the papyrus is DCLP's editorial division (scriptio continua), and the commentary could say so. *Sources:* DCLP 60155; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-173c** — approve. Whole words: τοισι, τιμή, ως. Choosing 'so' to leave ὣς/ὡς open is sound. ]̣ετα and ]χ̣ει are correctly left untranslated. Rzach reports the same letters (ΕΤΑΤΟΙΣΙΤΙΜΗ) for his papyrus B. *Sources:* DCLP 60155; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-173d** — approve. Only γένος is whole. ]λλο and θηκ[ are correctly not translated, although ἄλλο … θῆκ[ε] is the obvious supplement. *Sources:* DCLP 60155
- **ERGA-173e** — approve. γεγάασιν (perfect of γίγνομαι) and ἐπί are whole. 'Have been born upon' is correct, and the object is lost. *Sources:* DCLP 60155; LSJ s.v. γίγνομαι
- **ERGA-174** — approve. Papyrus ὤφελλον over C's ὤφειλον (Rzach confirms C ὤφειλον and the papyrus ὤφελλον). Unattainable wish: 'Would that I were no longer among the fifth' is correct. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-175** — approve. ἀλλ' ἢ πρόσθε θανεῖν ἢ ἔπειτα γενέσθαι: exact.
- **ERGA-176** — approve. νῦν γὰρ δὴ γένος ἐστὶ σιδήρεον: exact. No making verb, as the commentary notes.
- **ERGA-177** — flag-for-human. The English correctly renders C's future παύσονται. But the reason for keeping the papyrus present [π]αύονται as an unverified variant does not hold as stated. Rzach 1902 already reports ΠΑΥΟΝΤΑΙ for his papyrus B. By his own note, B carries 174–180 and comes from the same codex as Nicole's Geneva fragments, so it appears to be the Berlin part, P.Berol. 7784. If so, the present is attested independently of the Geneva images. Under the copy-text rule ('where a 2nd–5th-c. papyrus legibly differs, the papyrus reading is printed'), the text would then print παύονται and the English would read 'never by day do they cease'. Evelyn-White's own Greek is παύονται ('men never rest'). This is a decision about the text at source level, with a semantic consequence (present fact vs prophecy). It needs a human check against the Berlin images, or Rzach's printed page. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; DCLP 60155 (P.Genav. inv. 94 + P.Berol. 7784)
- **ERGA-178** — approve. φθειρόμενοι· χαλεπὰς δὲ θεοὶ δώσουσι μερίμνας: exact.
- **ERGA-179** — approve. ἀλλ' ἔμπης καὶ τοῖσι μεμίξεται ἐσθλὰ κακοῖσι: exact. (Rzach brackets 179–181 as an interpolation; C has the lines, and they are rightly translated.) *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-180** — approve. Ζεὺς δ' ὀλέσει καὶ τοῦτο γένος μερόπων ἀνθρώπων: exact.
- **ERGA-181** — approve. γινόμενοι (C first hand), corrected to γεινόμενοι, which is the papyrus reading. Rzach confirms 'ε m. alia superscr.' The birth sense is the standard reading and the commentary records the alternative. The English is accurate. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. γείνομαι; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-182** — approve. οὐδὲ πατὴρ παίδεσσιν ὁμοίιος: 'be at one with' is a fair rendering of ὁμοίιος in the sense 'like-minded' (Evelyn-White 'agree with'). *Sources:* Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-183** — approve. οὐδὲ ξεῖνος ξεινοδόκῳ καὶ ἑταῖρος ἑταίρῳ: exact.
- **ERGA-184** — approve. οὐδὲ κασίγνητος φίλος ἔσσεται ὡς τὸ πάρος περ: exact.
- **ERGA-185** — revise. αἶψα δὲ γηράσκοντας ἀτιμήσουσι τοκῆας: in the Greek, γηράσκοντας agrees unambiguously with τοκῆας. The English 'they will dishonor their parents as they grow old' lets 'they' be read as the children. Proposed: 'And swiftly they will dishonor their parents as these grow old', or '…their aging parents'. The construal of αἶψα with the verb, not with the participle as in Evelyn-White's 'grow quickly old', is acceptable. *Sources:* LSJ s.v. γηράσκω; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-186** — approve. μέμψονται δ' ἄρα τοὺς χαλεποῖσι βάζοντες ἔπεσσι: exact. The P.Oxy. 3223 χαλεποῖς is rightly kept as a variant.
- **ERGA-187** — revise. The English is correct, and 'watchful regard' for ὄπις stays within LSJ ('regard', 'visitation') and the etymology (*okʷ- 'see', Chantraine). But the witness framing is wrong. Rzach reports οὔτε as the reading of the manuscripts ('libri', Tzetzes, Moschopulus); οὐδέ is the reading of the Aldine edition. Likewise οὐδὲ μέν at line-end is the manuscript reading, and the οὐδέ κεν printed by Rzach and Evelyn-White is Brunck's correction. The commentary should say so rather than present οὔτε as peculiar to C. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. ὄπις; Chantraine, DELG s.v. ὄπις; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-188** — approve. γηράντεσσι τοκεῦσιν ἀποθρεπτήρια δοῖεν: 'repay their aged parents the cost of their rearing' is exact.
- **ERGA-189** — revise. χειροδίκαι: 'men whose justice is in their fists' goes slightly beyond the Greek (χείρ = hand) and breaks the echo with 192 δίκη δ' ἐν χερσί, which is rendered 'Justice will be in their hands'. Proposed: 'men whose justice is in their hands; one will sack another's city.' *Sources:* LSJ s.v. χειροδίκης; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-190** — approve. οὐδέ τις εὐόρκου χάρις ἔσσεται οὐδὲ δικαίου: exact. Rzach confirms C's οὐδέ. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **ERGA-191** — approve. κακῶν ῥεκτῆρα καὶ ὕβριν ἀνέρα: 'the man of outrage' keeps the noun ὕβρις.
- **ERGA-192** — approve. ἀνέρα τιμήσουσι· δίκη δ' ἐν χερσί, καὶ αἰδώς: correct. 'Justice' is capitalized only because it begins a sentence, and αἰδώς is correctly a common noun here.
- **ERGA-193** — approve. οὐκ ἔσται· βλάψει δ' ὁ κακὸς τὸν ἀρείονα φῶτα: exact.
- **ERGA-194** — approve. μύθοισι σκολιοῖς ἐνέπων, ἐπὶ δ' ὅρκον ὀμεῖται: 'swear an oath upon them' (= Evelyn-White) is correct. *Sources:* Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-195** — approve. ζῆλος δ' ἀνθρώποισιν ὀϊζυροῖσιν ἅπασι: capitalizing Envy follows the reference translation and the personification of 196. *Sources:* Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-196** — approve. δυσκέλαδος κακόχαρτος ὁμαρτήσει στυγερώπης: the three epithets and 'will keep them company' are exact.
- **ERGA-197** — approve. καὶ τότε δὴ πρὸς Ὄλυμπον ἀπὸ χθονὸς εὐρυοδείης: exact.
- **ERGA-198** — approve. λευκοῖσιν φαρέεσσι καλυψαμένω χρόα καλόν: the dual participle is rendered correctly with a plural English pronoun.
- **ERGA-199** — approve. ἴτην is formally an unaugmented past dual of εἶμι, and the commentary is right about this. Rendering it as a future within the prophecy follows Evelyn-White and is noted. 'The two' honestly reflects the dual morphology. *Sources:* LSJ s.v. εἶμι; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ERGA-200** — approve. Αἰδὼς καὶ Νέμεσις transliterated as a pair: consistent with Theogony 223 Nemesis, which I verified. The link to 192 is carried in the commentary. *Sources:* Theogony 223 (Perseus)
- **ERGA-201** — approve. θνητοῖς ἀνθρώποισι· κακοῦ δ' οὐκ ἔσσεται ἀλκή: exact.

## Reviewer verdicts — glossary

- **copy-text-witness-apparatus-convention-erga** — revise. The convention is sound and honestly applied. Two factual characterizations need correcting. (1) wohChoice lists '137 καί, 141 θνητοί, 187 οὔτε' as readings where C departs from the vulgate. Rzach gives θνητοί (141) as the majority manuscript reading and οὔτε (187) as the reading of all manuscripts; the forms they are contrasted with (θνητοῖς, οὐδέ) are a conjecture and the Aldine edition's reading. Only 137 καί is a reading singular to C. (2) 177 is listed among unverified papyrus readings, but Rzach 1902 already reports ΠΑΥΟΝΤΑΙ for his papyrus B (apparently P.Berol. 7784), so that status should be revisited (see ERGA-177). *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **papyrus-only-fragments-preserved-words-only-erga** — approve. The rule is conservative and correctly applied at 173a–e: only whole words are translated, and ἐν[ at 173a is rightly treated as partial. Suggest adding one sentence: word division in the papyri is the DCLP editors' (scriptio continua), so 'whole word' means whole under that division. *Sources:* DCLP 60068, 60155; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **number-anomalies-in-c-rendered-by-sense-erga** — approve. The metrical argument at 134 is sound (sixth foot – ×; δύναμαι has short υ), and Rzach confirms ἐδύνατο for C. At 126 the plural is defensible because the reading is unconfirmed and there is no singular subject. I recommend deleting the 'collective construction with γένος (121)' alternative, which the syntax does not support (τοὶ μέν is the subject). *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. δύναμαι
- **meropes-anthropoi-mortal-men-erga** — approve. Accurate: the meaning of μέροψ is unknown, and the 'dividing the voice' etymology is unproven. The conventional 'mortal men' is honestly disclosed. Whether to mark the formula separately in the English is a house-style question, already with the founder. *Sources:* LSJ s.v. μέροψ; Chantraine, DELG s.v. μέροπες; Beekes, EDG s.v. μέροψ
- **genos-genee-race-generation-erga** — approve. 'Race' for γένος and 'generation' for γενεή (160) is lexically sound and consistent. Evelyn-White's interchangeable use of the two words is correctly reported (verified: 'a second generation', 'a brazen race'). *Sources:* LSJ s.v. γένος; LSJ s.v. γενεά; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **poieo-made-races-erga** — approve. 'Made' is the plain sense, and the refusal of 'created'/'designed' keeps the lens out of the text. The observation about how the making verbs are distributed is accurate (110, 128, 144, 158; none at 176). *Sources:* LSJ s.v. ποιέω
- **kronos-golden-race-time-erga** — approve. ἐπί + genitive of a ruler is temporal (LSJ ἐπί A.II). The ὅ τ'/ὅτ' handling and the common-noun οὐρανῷ are correct. *Sources:* LSJ s.v. ἐπί; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **erga-works-fields-erga** — approve. The context-sensitive rendering is justified. ἔργα = tilled lands is supported by Iliad 12.283 ἀνδρῶν πίονα ἔργα, which I verified, and Evelyn-White's 'upon their lands' is correctly quoted. *Sources:* LSJ s.v. ἔργον; Iliad 12.283; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **daimones-spirits-golden-race-erga** — approve. 'Spirits' matches Evelyn-White (quotation 'pure spirits dwelling on the earth' verified) and THEO-991. The rationale is careful to say that the ἁγνοί form comes from the indirect tradition. Optional precision: that form is in no Hesiod manuscript (Rzach), and Plato's best manuscripts read ἁγνοὶ ὑποχθόνιοι, not ἐπιχθόνιοι. *Sources:* LSJ s.v. δαίμων; Plato, Cratylus 397e–398a (Burnet); Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **aer-mist-erga** — approve. Epic ἀήρ = mist. Iliad 3.381, Theogony 9 and the 254–255 recurrence are all verified. 'Clothed in mist' adds nothing beyond the Greek. *Sources:* LSJ s.v. ἀήρ; Iliad 3.381; Theogony 9; Works and Days 254–255
- **hybris-outrage-erga** — approve. One English word for ὕβρις is defensible (LSJ; Fisher). The quotations of Evelyn-White's variations are accurate in substance (his wording is 'from sinning and from wronging one another', 'deeds of violence', 'violent dealing'). *Sources:* LSJ s.v. ὕβρις; Fisher, Hybris (1992); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **makares-blessed-erga** — approve. Consistent 'blessed' is sound. Optional precision at 141: θνητοί is the majority manuscript reading, and the dative behind Evelyn-White's 'by men' is a conjecture (Rzach). *Sources:* LSJ s.v. μάκαρ; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **ethea-custom-abode-erga** — flag-for-human. The lexical evidence is real: ἦθος = custom/disposition at Op. 67, 78 and Theog. 66, and 'haunts' at Iliad 6.511 (all checked). But the inferred construal depends on C reading καί. Rzach positively reports κατ' for the manuscripts ('ἀνθρώποισι κατ' libri'), which is stronger than the silence the entry assumes. Until the image is checked for a compendium, the entry should not be ratified. If κατ' is read, withdraw 137 from the entry and revert to the κατ' ἤθεα rendering. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. ἦθος; Theogony 66; Works and Days 67, 78 (Perseus)
- **ek-melian-ash-trees-erga** — approve. The literal 'from ash-trees' (= Evelyn-White 'sprung from ash-trees', verified) is correct. The alternatives are fairly recorded and the scope relative to meliai-crux-theogony is correctly limited. *Sources:* LSJ s.v. μελία; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; Theogony 187
- **aplatoi-unapproachable-erga** — approve. ἄπλατοι = ἄπλητος. Rzach shows the ἄπλατοι/ἄπλαστοι split in the tradition, and Theogony 151/153 are verified. Evelyn-White's 'fearful men' is correctly quoted. *Sources:* LSJ s.v. ἄπλατος; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Theogony 151–153; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **heroes-hemitheoi-erga** — approve. Standard renderings. Iliad 12.23 is verified, and the θεῖον witness basis (papyrus plus C's first-hand superscript) is confirmed in Rzach. *Sources:* LSJ s.v. ἡμίθεος; Iliad 12.23; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14)
- **iron-race-prophetic-tenses-erga** — flag-for-human. The 199 half is sound: ἴτην is a past dual, and its rendering as a future is disclosed. The 177 half rests on 'the papyrus present is unverified because the Geneva images could not be seen'. But Rzach 1902 reports ΠΑΥΟΝΤΑΙ for his papyrus B, apparently the Berlin part of the same codex, which he says carries 174–180. If confirmed, the copy-text rule would print the present, and the entry's 177 decision would reverse. *Sources:* Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); LSJ s.v. εἶμι; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **geinomenoi-grey-at-birth-erga** — approve. The birth sense is supported by the papyrus and the C correction (both confirmed in Rzach). The alternative is fairly recorded, and Evelyn-White's 'at their birth' is verified. *Sources:* LSJ s.v. γείνομαι; Rzach, Hesiodi Carmina (Teubner 1902), apparatus ad loc. (archive.org hesiodicarmina00hesigoog, OCR text checked 2026-12-14); Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **opis-divine-regard-erga** — approve. 'Watchful regard' stays within LSJ ('regard'; 'visitation, vengeance'), and the root *okʷ- 'see' supports 'watchful'. Evelyn-White's 'the fear of the gods' is quoted accurately. The witness remark about οὔτε belongs in the corrected copy-text entry (see ERGA-187). *Sources:* LSJ s.v. ὄπις; Chantraine, DELG s.v. ὄπις; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **personified-abstractions-iron-race-erga** — approve. Applies the Theogony principle consistently (Nemesis Th. 223 and Zelos Th. 384 verified). Evelyn-White's 'Envy' and 'Aidos and Nemesis' are quoted accurately. *Sources:* Theogony 223, 384; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14; LSJ s.v. αἰδώς
- **theogony-name-and-title-conventions** — approve. An unchanged extension of the signed-off convention. Correctly scoped to ERGA refIds. *Sources:* theogony-woh overlay v1.3.0
- **place-name-greek-forms-block-c-theogony** — approve. An unchanged extension. 'Troia' follows the normalization precedent (Parnassos, Hestia), and 'Thebe' matches Evelyn-White (verified: 'seven-gated Thebe'). *Sources:* theogony-woh overlay v1.3.0; Evelyn-White, Hesiod (Loeb 1914), Project Gutenberg #348, checked 2026-12-14
- **dialectal-theonym-normalization-theogony** — approve. Ἀΐδαο → Hades: an unchanged extension. *Sources:* theogony-woh overlay v1.3.0; LSJ s.v. Ἅιδης
- **time-geras-moira-honor-vocabulary-theogony** — approve. An unchanged extension, consistently applied at 126, 138, 142, 185, 192 and 173c. *Sources:* theogony-woh overlay v1.3.0; LSJ s.v. τιμή
- **paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus** — approve. The central entry (v2.93.0) is claim_type direct and prescribes literal rendering of each negation, which 112–116 do. The extension does not change the claim_type. *Sources:* central translation-glossary.json v2.93.0; LSJ s.v. ἀκηδής

## Reviewer notes

- **Lens leakage:** Lens-leakage check performed on all 96 lines. None of the English carries Wheel of Heaven interpretation: ποιέω = 'made' (not created/designed), δαίμονες = 'spirits', ἠέρα ἑσσάμενοι = 'clothed in mist', no Raëlian terminology, and no ambiguity resolved in the lens's favour. Every lens-salient point (makers of races, watchers, heroes) stays in commentary and glossary rationale.
- **134:** Sound. ἀφραδί|ῃς ὕβ|ριν γὰρ ἀ|τάσθαλον| οὐκ ἐδύ|ναντο: the fifth foot is a dactyl οὐκ ἐ-δυ, so the sixth must open with a long syllable, and only -ναν- supplies one. ἐδύνατο would give short -να- (υ of δύναμαι is short). The plural is metrically required, and Rzach confirms that C has the singular.
- **126:** The plural 'they received' is defensible and is preferred to following C literally: the singular is an unconfirmed reading, and every possible subject is plural. Drop the γένος-collective alternative from the commentary and glossary.
- **173a–e:** Confirmed: only whole preserved words are translated at 173a–e (ἔλυσε, τε; τοισι, τιμή, ως; γένος; γεγάασιν, ἐπί). All partials and supplements are untranslated, and 173a's ἐν[ is correctly treated as partial. 'Whole' rests on the DCLP word division.
- **After the escalation report:** Read after my initial verdicts. No verdict changed. The report confirms my independent findings and adds nothing that overturns them. Item 1 (137): the editor treats Rzach as silent, but Rzach's apparatus positively reports κατ'. This strengthens the editor's own recommendation to check the image, and the flag stands. Items 4 and 5 (134, 126): agree. Items 2, 3, 6, 7 and 9 are house-style or structural matters already escalated by the editor; I take no position beyond approving the entries as philologically sound. Item 8 (173c): agree. The open-image-check list for the Geneva images includes 177: per Rzach, that reading should be checkable on the Berlin side of the codex (see ERGA-177).
- **Summary:** Approve 86 of 96 lines. Revise 8 (119, 122, 141, 187: commentary facts; 145–146, 185, 189: English wording). Flag 2 for human (137 καί vs κατ', 177 papyrus present attested in Rzach). Glossary: 22 approve, 1 revise (copy-text convention), 2 flag-for-human (ethea, prophetic tenses). Zero lens-leakage flags. Status → awaiting-human.

---

# Editor's escalation report (inlined)


**Scope:** Works and Days 109–201, the five races (96 line objects, including the papyrus-only fragments 173a–e).
**Editor:** claude-opus-5-5 acting as woh-editor, 2026-12-14.
**Chapter state after this pass:** `translation.status` = `editor-review`, `translation.version` = `1.0.0-rc1`; `editorial_questions[]` cleared (35 → 0); commentary on 41 lines; `glossaryRefs` on 65 lines.
**Overlay:** new `data-library/works-and-days-woh/_translation-glossary.json` v1.0.0 (25 entries).
**Not modified:** the central glossary (www copy, v2.93.0), the theogony-woh overlay (v1.3.0), `source-grc-1.json`, `_meta.json`, and every other book.

**Surface (`i18n.en`) changes, three, each governed by an entry:**

| Line | Draft | Now | Entry |
|---|---|---|---|
| 126 | and it received this kingly prerogative. | and this kingly prerogative they received. | `number-anomalies-in-c-rendered-by-sense-erga` |
| 165 | it led to Troie, … | it led to Troia, … | `place-name-greek-forms-block-c-theogony` (extension) |
| 173c | … […] thus […] | … […] so […] | `papyrus-only-fragments-preserved-words-only-erga` |

All other English is the Translator's draft, unchanged.

---

## Speculative entries requiring sign-off

**None.** No `claim_type=speculative` entry was created. The overlay has 24 `direct` entries and 1 `inferred` entry (`ethea-custom-abode-erga`, see below). So there is no speculative gate on the status. The founder decisions below still apply before the status moves past `editor-review`.

---

## Items needing a founder decision

### 1. `ERGA-137` — C's *καὶ ἤθεα* (entry `ethea-custom-abode-erga`, `inferred`)

**Issue:** C reads *ἣ θέμις ἀνθρώποισι καὶ ἤθεα* on a clear image. Rzach reports no variant, which implies *κατ' ἤθεα* in every manuscript, C included. The translation follows C ('which is right for humans, and customary'), with *ἤθεα* taken as a second predicate meaning 'custom'. That sense is Hesiodic (WD 67, 78; Th. 66). No edition prints *καί*.
**Options considered:** (A) C's *καί*, as translated; (B) *κατ' ἤθεα* 'in their dwellings' (Evelyn-White's sense); (C) *κατ' ἤθεα* 'according to their customs'.
**Why escalating:** this is the only construal in the chapter that no edition supports, and the reading conflicts with Rzach's report. *Καί* and *κατ'* can look alike in minuscule abbreviation. **Recommendation:** check the Gallica image for a compendium before sign-off. If C plainly has *καί*, ship (A) as `inferred`. If the stroke is ambiguous, switch to (B) and record C as a variant.

### 2. `ERGA-109 / 143 / 180` — *μερόπων ἀνθρώπων* (entry `meropes-anthropoi-mortal-men-erga`)

**Issue:** 'mortal men' is kept, following convention (Evelyn-White). But the same English stands for *θνητῶν ἀνθρώπων* at 123 and 201, so a reader of the English cannot tell the two formulas apart.
**Options considered:** 'mortal men' (kept); 'articulate-speaking men' / 'speech-endowed' (the ancient etymology); epithet left out; transliterated.
**Why escalating:** this is a choice of house style with no right answer in philology. **Recommendation:** keep 'mortal men' and leave the distinction to the commentary.

### 3. `ERGA-122` — *δαίμονες* 'spirits' vs 'daimones' (entry `daimones-spirits-golden-race-erga`)

**Issue:** 'spirits' matches Evelyn-White and the Theogony translation (THEO-991). But it can suggest disembodied souls, which the Greek does not say. The site is salient for Wheel of Heaven (beings who watch over humans).
**Options considered:** spirits (kept); daimones (transliterated); divinities; guardian spirits.
**Why escalating:** the choice will become the precedent for every later Greek text in the corpus. **Recommendation:** keep 'spirits' for consistency with the signed-off Theogony translation, and leave the note on its sense in the commentary.

### 4. `ERGA-134` — C's *ἐδύνατο* (entry `number-anomalies-in-c-rendered-by-sense-erga`)

**Issue:** the singular does not scan (the sixth foot needs *-ναν-*), so it is a scribal slip, and the English translates the plural. The form may also be a misread transcription, if a nasal suspension stroke was missed on the microfilm.
**Why escalating:** this needs an image check only, not a translation decision. **Recommendation:** recheck the image. Either way the English stands. If a stroke is visible, correct `source-grc-1.json` to *ἐδύναντο* and shorten the commentary.

### 5. `ERGA-126` — surface change to the plural (same entry)

**Issue:** C's *ἔσχεν* is an open check (it may be *ἔσχον*). The draft translated it literally as 'it received'. Every subject from 122 to 125 is plural, so the English now reads 'this kingly prerogative they received'.
**Recommendation:** ship, and keep the open check on the image list.

### 6. `ERGA-165` — 'Troia' (extension of `place-name-greek-forms-block-c-theogony`)

**Issue:** the Theogony convention normalizes Ionic and epic spellings to the standard Greek form (Hestia for *Ἱστίην*, Parnassos for *Παρνησ-*). So the Ionic *Τροίην* becomes 'Troia', not the draft's 'Troie' and not the exonym 'Troy'. Helen stays 'Helen' on the precedent of 'Achilles' in the Theogony translation.
**Recommendation:** ship 'Troia'. 'Troy' would breach the signed-off rule against exonyms (Krete, Neilos).

### 7. `ERGA-166` — surface marking of the line absent from P.Berol. 21107

**Issue:** the founder ruling of 2026-12-14 keeps the line. The open point is whether the reading surface should also mark it visually. It is now unmarked, with the omission stated in commentary, following the Theogony athetized-lines precedent.
**Recommendation:** leave it unmarked. A visual marker belongs to the reader UI, not to this file.

### 8. `ERGA-173c` — *ως* rendered 'so'

**Issue:** the DCLP text prints *ὣς* 'thus'. If the accent is editorial, the word could also be *ὡς* 'as, so that'. 'So' does not decide between them.
**Recommendation:** check on the papyrus image whether an accent is written. If *ὣς* is written, 'thus' may return.

### 9. Overlay mechanism — extension entries keep their home ids

**Issue:** the brief asked for the extensions of reused entries to go in this overlay. Five entries therefore keep their home ids, so that one decision keeps one id across the corpus: `theogony-name-and-title-conventions`, `place-name-greek-forms-block-c-theogony`, `dialectal-theonym-normalization-theogony`, `time-geras-moira-honor-vocabulary-theogony`, and the central `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus`. Each carries an `extends` pointer (file, version, id) and lists ERGA refIds only. `build_translation_datasets.py` reads only the book's own overlay, so the ERGA `glossaryRefs` now resolve. A tool that merges all overlays by id would see duplicate ids.
**Options considered:** (A) same ids with `extends` (done); (B) new `-erga` ids that adopt the decision by reference; (C) promote the ERGA refIds into the home files (not allowed this round).
**Recommendation:** keep (A). Later, promote the paradise-by-negation refIds (ERGA-112–116) into the central entry's `appliesTo`, and the four Hesiodic conventions into a shared Hesiod scope.

---

## Unresolved editorial questions

**None remain in the chapter file.** All 35 were resolved into entries (mapping below); the founder items above are the ones resolved with a recommendation that needs confirmation.

| # | refId | Resolution | Entry |
|---|---|---|---|
| 0 | 109 | New overlay opened; reused conventions extended by id | five extension entries |
| 1 | 109 | 'mortal men' kept; founder item 2 | `meropes-anthropoi-mortal-men-erga` |
| 2 | 109 | race / generation | `genos-genee-race-generation-erga` |
| 3 | 110 | 'made' | `poieo-made-races-erga` |
| 4 | 111 | 'in the time of Kronos, when he was king in heaven' | `kronos-golden-race-time-erga` |
| 5 | 119 | 'dwelt upon their lands'; 120 absent from C | `erga-works-fields-erga`, `copy-text-witness-apparatus-convention-erga` |
| 6 | 122 | 'spirits'; founder item 3 | `daimones-spirits-golden-race-erga` |
| 7 | 125 | 'clothed in mist' | `aer-mist-erga` |
| 8 | 126 | plural sense, surface change; founder item 5 | `number-anomalies-in-c-rendered-by-sense-erga` |
| 9 | 134 | 'outrage' throughout; *ἐδύνατο* = slip; founder item 4 | `hybris-outrage-erga`, `number-anomalies-in-c-rendered-by-sense-erga` |
| 10 | 136 | 'blessed' throughout; islands lower case | `makares-blessed-erga` |
| 11 | 137 | C's *καί* translated; founder item 1 | `ethea-custom-abode-erga` |
| 12 | 141 | C's *θνητοί* translated | `makares-blessed-erga`, apparatus convention |
| 13 | 145 | 'from ash-trees' | `ek-melian-ash-trees-erga` |
| 14 | 146 | papyrus *ὕβριος* | apparatus convention, `hybris-outrage-erga` |
| 15 | 148 | 'unapproachable'; fill noted | `aplatoi-unapproachable-erga`, apparatus convention |
| 16 | 150 | no English change | apparatus convention |
| 17 | 159 | 'divine … heroes … demigods' | `heroes-hemitheoi-erga` |
| 18 | 160 | C's dative 'in the former generation' | `genos-genee-race-generation-erga`, apparatus convention |
| 19 | 162 | Thebe, Kadmeian, Oidipous, Troia, Helen; founder item 6 | name and place-name extensions |
| 20 | 166 | unmarked; founder item 7 | apparatus convention |
| 21 | 168 | papyrus *ἐν πείρασι* | apparatus convention |
| 22–26 | 173a–e | preserved whole words only; 173c 'so'; founder item 8 | `papyrus-only-fragments-preserved-words-only-erga` |
| 27 | 174 | no English change | apparatus convention |
| 28 | 177 | C's future kept | `iron-race-prophetic-tenses-erga` |
| 29 | 181 | birth sense | `geinomenoi-grey-at-birth-erga` |
| 30 | 187 | 'watchful regard'; *οὔτε* noted | `opis-divine-regard-erga` |
| 31 | 192 | 'reverence' / 'Aidos and Nemesis' | `personified-abstractions-iron-race-erga` |
| 32 | 195 | 'Envy' | `personified-abstractions-iron-race-erga` |
| 33 | 199 | future 'will go' | `iron-race-prophetic-tenses-erga` |
| 34 | 135 | open checks, no English change | apparatus convention |

---

## Open image checks (no decision needed; do before sign-off where marked)

- **C (Gallica, higher resolution):** 134 (nasal stroke), 137 (*καί* vs *κατ'* compendium, **before sign-off**), 126 *ἔσχεν*, 121 final ν, 135 *ἀθανάτοις*, 142 *ὀπηδῆ*, 111 *ἐβασίλευεν*.
- **P.Genav. 94 (Geneva images):** 113, 160 *γενεή*, 177 *[π]αύονται*, and the accent at 173c.
- **P.Oxy. 3222:** one reader only (146, 148, 150).

---

## Glossary changes for review

### Central glossary

- No changes made. **Recommendation for the orchestrator:** add ERGA-112, 113, 114, 115 and 116 to `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus` `appliesTo` in the next central bump. This is a minor bump with no change to any semantic field.

### Theogony overlay

- No changes made.

### Per-translation overlay (`works-and-days-woh/_translation-glossary.json` v1.0.0, new)

Added, new decisions:
- `copy-text-witness-apparatus-convention-erga` (claim_type: `direct`)
- `papyrus-only-fragments-preserved-words-only-erga` (claim_type: `direct`)
- `number-anomalies-in-c-rendered-by-sense-erga` (claim_type: `direct`)
- `meropes-anthropoi-mortal-men-erga` (claim_type: `direct`)
- `genos-genee-race-generation-erga` (claim_type: `direct`)
- `poieo-made-races-erga` (claim_type: `direct`)
- `kronos-golden-race-time-erga` (claim_type: `direct`)
- `erga-works-fields-erga` (claim_type: `direct`)
- `daimones-spirits-golden-race-erga` (claim_type: `direct`)
- `aer-mist-erga` (claim_type: `direct`)
- `hybris-outrage-erga` (claim_type: `direct`)
- `makares-blessed-erga` (claim_type: `direct`)
- `ethea-custom-abode-erga` (claim_type: `inferred`)
- `ek-melian-ash-trees-erga` (claim_type: `direct`)
- `aplatoi-unapproachable-erga` (claim_type: `direct`)
- `heroes-hemitheoi-erga` (claim_type: `direct`)
- `iron-race-prophetic-tenses-erga` (claim_type: `direct`)
- `geinomenoi-grey-at-birth-erga` (claim_type: `direct`)
- `opis-divine-regard-erga` (claim_type: `direct`)
- `personified-abstractions-iron-race-erga` (claim_type: `direct`; applies the principle of `personified-abstractions-nyx-eris-brood-theogony` without extending it, so ERGA-200 no longer cites the Theogony entry)

Added, extensions of reused decisions (same id, `extends` pointer, ERGA refIds only):
- `theogony-name-and-title-conventions` (`direct`): 111, 138, 145, 158, 163, 165, 168, 171
- `place-name-greek-forms-block-c-theogony` (`direct`): 110, 128, 139, 162, 165, 197; new case Τροίη → Troia
- `dialectal-theonym-normalization-theogony` (`direct`): 153
- `time-geras-moira-honor-vocabulary-theogony` (`direct`): 126, 138, 142, 185, 192, 173c
- `paradise-by-negation-no-predation-no-illness-no-aging-cross-corpus` (central; `direct`): 112–116

---

## Revisions after review (2026-12-14)

Applied from the Reviewer's revisions. `translation.reviewerReport` is untouched and the status stays `awaiting-human`. The overlay goes from v1.0.0 to **v1.0.1**, as instructed; see the versioning note at the end.

**English changes (each governed by an entry):**

| Line | Before | Now | Entry |
|---|---|---|---|
| 145 | …who cared for the works of Ares, | …who cared for the groaning works of Ares, | `erga-works-fields-erga` (modified; 145 added) |
| 146 | full of groaning, and of outrage; nor any bread | and of outrage; nor any bread | same |
| 185 | …dishonor their parents as they grow old; | …dishonor their aging parents; | `geraskontas-tokeas-aging-parents-erga` (new) |
| 189 | men whose justice is in their fists; … | men whose justice is in their hands; … | `cheirodikai-justice-in-hands-erga` (new; also governs 192) |

**Commentary corrections:**
- **119:** Evelyn-White's wording for the missing line 120 is now quoted correctly: "rich in flocks and loved by the blessed gods".
- **122:** C's line is the form of every Hesiod manuscript (Rzach). The *ἁγνοί* forms occur only in later authors who quote the passage. Plato, *Cratylus* 398a, reads *ἁγνοὶ ὑποχθόνιοι καλέονται … ἀλεξίκακοι*. The commentary no longer says that Plato quotes the form behind Evelyn-White's "dwelling on the earth".
- **126:** the collective-*γένος* explanation is dropped, because *τοὶ μέν* is the subject. The English stays "they received".
- **137:** the reading is now confirmed on the image. C plainly writes *καὶ ἤθεα*, so Rzach's "libri κατ'" is wrong for C. A faint supralinear gloss in lighter ink, probably *ἔθιμα* 'customs', is recorded. The translation and the `inferred` entry are kept, and the request for an image check is removed.
- **141:** *θνητοί* is the reading of most manuscripts. *θνητοῖς* is a modern conjecture (after Pindar), printed by Rzach and Evelyn-White. C does not depart from the vulgate here.
- **177:** the text and English are unchanged (future), pending the founder's ruling at sign-off. The commentary adds that Rzach 1902 already reports ΠΑΥΟΝΤΑΙ for his papyrus B, which belongs to the same Geneva–Berlin codex, so the present tense rests on two independent reports.
- **187:** *οὔτε* is in all manuscripts; *οὐδέ* goes back to the Aldine edition. *οὐδὲ μέν* is the manuscript reading; *κεν* is Brunck's correction.
- New short notes at 145, 146, 185 and 189 explain the changes in wording.

**Overlay changes:**
- **`copy-text-witness-apparatus-convention-erga`:** 141 and 187 are removed from the places where C departs from the vulgate. They are now listed as manuscript readings that some editions replace. Only 137 remains as a real departure by C.
- **Entries corrected to match the above:** `daimones-spirits-golden-race-erga` (122), `makares-blessed-erga` (141), `number-anomalies-in-c-rendered-by-sense-erga` (126), `ethea-custom-abode-erga` (137 image confirmed; claim type still `inferred`), `iron-race-prophetic-tenses-erga` (177).
- **`erga-works-fields-erga`:** 145 added to `appliesTo`, and the word order for 145–146 is recorded.
- **Added:** `geraskontas-tokeas-aging-parents-erga` (`direct`; 185, 188) and `cheirodikai-justice-in-hands-erga` (`direct`; 189, 192).
- Still no speculative entries. The overlay now has 26 `direct` entries and 1 `inferred`.

**Founder items now closed or changed:** item 1 (137) is settled on the image. Item 5 (126) stands, with the reasoning simplified. Item 177 (tense) is added for the founder's ruling at sign-off.

**Versioning note:** this pass adds two entries and changes fields of existing entries. The editor charter would make that a minor bump for the additions and a major bump for the modifications. The overlay is set to 1.0.1 as instructed, since v1.0.0 has not shipped. Raise it to 2.0.0 if the charter's semver rule is to apply to unreleased overlays as well.

