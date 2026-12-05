# zohar-woh pass 1: source acquisition and survey, Idra Rabba Sulam §§1–71

Date: 2026-12-05. Work folder: `/private/tmp/claude-501/s/135139483147/scratchpad/round/zohar/`.
Scope: acquisition and survey only. Nothing was transcribed for publication or translated. No repository was edited and nothing was committed.
All paths below are relative to the work folder.

## 1. Summary of findings

| Check | Result |
|---|---|
| **O9** Friedberg 5-015 Idra opening | **Canvas F4131_0534 (fol. 263v), at the foot of the page.** The heading reads `בשם בוחר בנגידא דאקרי מקשה אכתוב אידרא דא / קדישא`, as in Matt's ט1 variant. §1 starts directly below it. This is **not** in the expected window 515–525. |
| Friedberg extent of §§1–71 | **F4131_0534–F4131_0540 (fols. 263v–266v), 7 pages.** §71 ends about two-thirds down 266v. §72 (`פתח ר' שמעון ואמר ווי מאן דאושיט ידוי בדיקנא`) follows on the same page. The 13 *tiqqunim* begin at the top of F4131_0541 (267r). |
| **O3** Mantua vol. III folio map | **Confirmed for 127a–131a:** a-side N = 2f+2, b-side N = 2f+3. Folio numerals are printed only on the a-sides (n256 קכז, n258 קכח, n260 קכט, n262 קל, n264 קלא). §71 ends on 130b (n263). |
| Vatican ebr. 186 | §§1–71 run from **fol. 122r** (first column, about line 20; no heading) to **fol. 123r** (second column, about two-thirds down). The Idra is copied **under the running head קדושים**. |
| **O8** Paris BnF héb. 839 | It is online. BnF record `ark:/12148/cc96162s`: "Recueil de traités cabalistiques", 14th c., Idra Rabba at fols. 152r–189r, digitised with NLI/Ktiv. **It is not complete for §§1–71** according to Matt's apparatus: it has a substitute opening for §§1–9 and then jumps to about §38, with further gaps (§5.1 below). **I could not view or download the images**: Gallica blocked the request (§5.1). |
| **O8** Escorial G-I-15 | **Not online** in RBME Digital, the Escorial's own digital library: a search for "Zohar" returns 0 hits, and only two Hebrew items are digitised. Matt cites it densely, so its text is probably complete. The only likely route is an NLI/IMHM microfilm on Ktiv, which I could not reach from here. |

## 2. Downloads

### 2.1 Toronto, Fisher Library, Friedberg MSS 5-015 (copy text)

- **Manifest:** `https://iiif.library.utoronto.ca/presentation/v2/fisher2:115/manifest`, saved as `aids/manifests/friedberg.json`. It has 621 canvases at 2910×4418.
- **Full-size images:** `img/friedberg/full/F4131_0533.jpg` … `F4131_0544.jpg` (12 pages).
  - 0533 and 0541 are the "one either side" pages.
  - 0542–0544 are extra context. 0543 is the plan's sample page.
  - URL pattern: `{service}/full/full/0/default.jpg`. Image service ids are listed in the map.
- **Band crops:** `img/friedberg/crops/{label}_band1..3.jpg`. Each crop is 2810×1500 px at native resolution, taken from y = 300, 1650 and 3000, so the bands overlap. They include the margins with their glosses.
- **Survey thumbnails:** `img/friedberg/thumbs/` holds 45 thumbnails at 700 px (0502–0546), used only for the survey.
- **Map:** `friedberg-map.json`.
- **Image terms, quoted from the manifest:**
  - attribution: "For rights and reproduction information please contact digitalinitiatives@library.utoronto.ca"
  - metadata "Rights": "For rights and reproduction information please contact fisher.library@utoronto.ca"
  - No licence is stated. The project publishes no images.

Page map (approximate at the page edges):

| Canvas | Folio | Sulam § | Incipit evidence |
|---|---|---|---|
| F4131_0533 | 263r | (before) | non-Idra material |
| F4131_0534 | 263v | heading + §1 (2 lines) | heading; `תניא אר"ש לחברייא עד אימתי בקיימא דסמכא חד / דכתי' עת לעשות …` |
| F4131_0535 | 264r | §1 cont. – §11 | `… כמה דיאות` (end of §1), `איתכנשו חברייא` (§2), `יתיב ר' שמעון ובכא` (§3), enlarged `פתח`, `פתח ר' שמעון … עת לעשות` (§5) |
| F4131_0536 | 264v | §11 – §23 | `טמירא דטמירין עד לא זמין תיקוני מלכא` |
| F4131_0537 | 265r | §23 end – §36 | `כחמר טב על בורייה`, then `תאנא בגלגלתא דרישא` (§24) |
| F4131_0538 | 265v | §36 end – §50 | `… משתככין קמיה`, then `מהאי מצחא נהירין ארבע מאה בתי דינין` (§37) |
| F4131_0539 | 266r | §50 end – §64 | `טוב ומיניה מתברך כלא`, then `ותאנא לית נהירו לעינא תתאה` (§51) |
| F4131_0540 | 266v | §64 end – **§71**, then §72–73 | `ונחה עליו רוח יי …`, `קם ר' יוסי ואמר ביומוי דמלכא משיחא` (§65); §72 starts at y ≈ 2780 |
| F4131_0541 | 267r | §74 ff. | `תיקונא כד מתתקנן שערא מעילא … עד רישא דפומא` (first tiqqun) |

**Foliation.** The modern pencil foliation sits top left on each recto. For these leaves: an odd label N is fol. (N−7)/2 recto, and an even label N is fol. (N−8)/2 verso. There are also small pencil numbers at the foot of some pages ("33", "32", "34 1"), probably a quire or older count. There is an ink number beside "267" (it looks like רמה); it may be an older Hebrew foliation, unverified.

### 2.2 Mantua 1558–60, vol. III (collation)

- **Images:** archive.org `seferhazoharalha358800`, full size (2514×3767), `img/mantua/full/mantua3_n256.jpg` … `n264.jpg`. URL pattern: `https://archive.org/download/seferhazoharalha358800/page/n{N}.jpg`.
- **Crops:** `img/mantua/crops/*_band1..3.jpg`.
- **Map:** `mantua-map.json`.
- **Rights:** the archive.org item states none. The 1558–60 print is public domain.

| N | Folio | Sulam § |
|---|---|---|
| n256 | 127a | before |
| n257 | 127b | editor's note (אמר אברהם) + heading + §§1–4 |
| n258 | 128a | §4 end – §14 start |
| n259 | 128b | §14 – §25 |
| n260 | 129a | §25 end – §37 (מצחא at §34 mid-page) |
| n261 | 129b | §37 end – §50 |
| n262 | 130a | §50 – §63 |
| n263 | 130b | §63 – §73 (§71 ends here) |
| n264 | 131a | §73 ff. |

### 2.3 Vatican, BAV, Vat. ebr. 186 (collation)

- **Manifest:** `https://digi.vatlib.it/iiif/MSS_Vat.ebr.186/manifest.json`, saved as `aids/manifests/vat186.json`. It has 332 canvases; its label is "Extracts from Zohar"; its date is "Early 15th century".
- **Full-size images:** canvases 244–253 (fols. 120r–124v), `img/vat186/full/vat186_c{index}_{folio}.jpg`.
  - The passage is on c248–c250 (122r–123r).
  - c247 and c251 are the pages either side; the rest are context.
- **Crops:** for c247–c251, `img/vat186/crops/`.
- **Map:** `vat186-map.json`.
- **BAV image terms, quoted:**
  - manifest attribution: "Images Copyright Biblioteca Apostolica Vaticana"
  - every image carries the footer "Copyright © Biblioteca Apostolica Vaticana" and an elliptical watermark "Biblioteca Apostolica Vaticana ALL RIGHTS RESERVED" across the text block.
- **Layout:**
  - Two columns in a small, dense semi-cursive. The whole of §§1–71 fits on about 3 pages.
  - Running head קדושים on fols. 121–128. The Idra text sits inside the Qedoshim block of these extracts.
  - No Idra heading, which matches Matt's "לית'" for ו22.
  - A second pencil foliation stands under the main one (122/81, 123/82).
  - Leaves 129–146 are badly torn, but they lie outside our range.

### 2.4 Collation aids (never copy text, never shipped)

- **`aids/sefaria-vocalized-idra-1-71.json`:** Sefaria "Vocalized Zohar, Israel 2013", Zohar, Idra Rabba chapters 1–9, 71 segments.
  - Sefaria `license` = **unknown**; versionSource is NLI `NNL_ALEPH990035741170205171`.
  - The file carries a note saying it is used only to locate Sulam paragraph boundaries.
  - The segment numbers are the Sulam §§ (chapter offsets from `index_offsets_by_depth`).
  - Chapter → § ranges: 1 הקדמת האדרא 1–9; 2 ואלה המלכים 10–13; 3 עתיקא דעתיקין 14–15; 4 גלגלתא 16–20; 5 קרומא 21–23; 6 עמר נקי 24–33; 7 רעוא דמצחא 34–39; 8 פקיחו דעיינין 40–61; 9 חוטמא 62–71.
  - Its "Vilna Pages" markers give the Mantua amud breaks.
  - **Note:** its §1 begins with the Mantua editor's note (אמר אברהם המגיה …). That note is in no manuscript, so the manuscript §1 begins at תניא/תאנא אר"ש.
- **`aids/sefaria-community-en.json`:** the Sefaria Community Translation (CC0) has **only §§54–56** in these chapters.
- **`aids/matt-variants/sel313–317.html/.txt` + `Sigla.pdf`:** Matt's variant lists for 127b–131a, kept as reference evidence for O8. © Zohar Education Project, "educational use only". Do not ship them.
- **`aids/manifests/`:** raw API and search responses (Sefaria index, the Escorial catalogue PDF by Llamas, RBME search pages).

### 2.5 Public-domain reference translations

- **Mathers, *The Kabbalah Unveiled* (1887)**
  - Source: archive.org `b24884443` (Wellcome); rights "Creative Commons, Public Domain Mark".
  - Files: full OCR `aids/mathers/b24884443_djvu.txt`; excerpt of "The Greater Holy Assembly" ch. I–X `aids/mathers/mathers-gha-ch1-10-ocr.txt`; page images pp. 108–136 at full size `aids/mathers/pages/` (archive index n = page + 27).
  - **Sulam §§1–71 = Mathers ¶1–208, chapters I–X** (Ingress … Nose). Ch. XI, "the Beard in general", begins at ¶209, which is §72.
- **De Pauly, *Sepher ha-Zohar* vol. V (1909)**
  - Source: archive.org `SepherHaZoharLeLivre5` (a Google scan of a Wisconsin copy); licenseurl "Creative Commons Public Domain Mark 1.0".
  - Files: OCR `aids/depauly/…_djvu.txt`; pages 328–345 `aids/depauly/pages/` (n = page + 15).
  - The Idra half-title is on p. 329. The text opens on **p. 331** at 127b. §71 ends on **p. 344** (130b–131a). De Pauly omits the Mantua editor's note.
- **Concordance:** `aids/reference-concordance.json` (Mathers chapters and ¶ ↔ §; de Pauly pages ↔ Mantua folio ↔ approximate §).

## 3. Legibility notes for the readers

**Friedberg 5-015**
- Script and condition:
  - The script is a clear Sephardic semi-cursive, consistent from page to page.
  - The vellum has damp stains in the upper margins, but nothing touches the text block on 263v–266v.
  - Show-through from the other side is slight.
- Abbreviations: ר' (with stroke), אר"ש, דכתי' / כתי', הה"ד, קב"ה, וגו'. The scribe uses the אל ligature (for example in ישראל).
- Layout marks:
  - Line-end fillers (dashes and partial letters) fill out the lines.
  - Double-dot (׃) dividers mark sense units.
  - The word פתח is enlarged at the start of a section on 264r.
- Margins:
  - Marginal notes appear in the scribe's hand and in other hands, for example `הא` on 264r and numeral-like notes on 264v.
  - Supralinear corrections occur.
  - The catalogue warns of "supplements, corrections, notes and comments in the hand of the scribe and in other hands". Readers should mark the hand of each marginal note.
- Text and order:
  - The text is close to Mantua but shorter in places.
  - The sequence matches Sulam order on every page top I checked. The catalogue says "in many places the order differs", so the second reader should still check order paragraph by paragraph.
- I saw no catchwords at the page feet I inspected.

**Mantua 1560**
- Rabbinic semi-cursive type, clean.
- Glosses in parentheses: `(ס"א …)` and `(כלומר …)`.
- The editor's note on 127b is not part of the Idra text.

**Vatican 186**
- The script is small but legible at full resolution (2585 px wide; a column is about 900 px).
- The watermark crosses the centre of each page.
- Abbreviations are dense.
- Expect omissions: Matt lists many `לית'` entries for ו22.

## 4. Open checks

- **O9: resolved.** The Idra starts at F4131_0534 (263v) and pass 1 ends on F4131_0540 (266v). The plan's window of 515–525 was too early by about 10 leaves.
  - The plan's file name "canvas541" means the 0-based canvas index 541, which is label F4131_0543 (fol. 268r).
  - The plan's §89 estimate for that page fits: the 13 tiqqunim (§74 ff.) already start on 0541.
- **O3: resolved for 127a–131a.** The formula holds.
- **O8 Paris héb. 839: reachable in principle, not complete, images not viewed.**
  - BnF Archives et manuscrits, `https://archivesetmanuscrits.bnf.fr/ark:/12148/cc96162s`, consulted 2026-12-05:
    - "Recueil de traités cabalistiques", XIVe siècle, paper and parchment, 228 ff., Italian script.
    - Item 10: "דף 152א-189א: זהר (אדרא רבא)".
    - "Numérisé en coopération avec la Bibliothèque nationale d'Israël et la Friedberg Jewish Manuscript Society dans le cadre du projet Ktiv."
    - Gallica arks: `https://gallica.bnf.fr/ark:/12148/btv1b105463404` and `https://gallica.bnf.fr/ark:/12148/btv1b107205094` (one from the original, one from microfilm; which is which is unconfirmed).
  - The record lists 12 items, including Shem Tov ibn Gaon's *Keter Shem Tov*, *Mivḥar ha-Peninim*, Ibn Tibbon, Ibn Ezra and Isaac ben Todros.
  - Image terms: Gallica's usual terms (free non-commercial reuse) apply but were not read on the item page.
  - **Completeness, from Matt's apparatus** (`aids/matt-variants/`):
    - **Opening:** for 127b–128a, פ17 replaces the whole opening (§§1–9) with `תנא רזין דרזין כד פתח ר' שמעון אזדעזעו … גלי ברזא ופתח ואמ' אלה המלכים`.
    - **Density:** it is cited only 16 / 16 / 11 times on the 127b–129b pages, against 80–140 times for ט1.
    - **Restart:** Matt's footnote on the 128b–129b list says "כתב יד פ17 מתחיל בדף קכט ע"ב (שורה 4) במילים 'עדן עלאה'", that is, about §38.
    - **Further omissions:** `לית' פ17` at 130a lines 11–13, 16–17 and 39–1, and at 130b lines 7–27 (`רוח חכמה ובינה….לחוטמא`, about §§64–68).
    - **Conclusion:** Paris 839 is an abridged or divergent recension for this passage. It lacks roughly §§1–9 and §§14–37, with more gaps after that. Under the rule's stated condition ("if it has §§1–71 complete") **it does not outrank Friedberg**. The ruling is the founder's. It is worth keeping as a 14th-century check witness for §§38–71.
  - **Blocker:** gallica.bnf.fr and the BnF hosts do not resolve from the agent shell (DNS failure, also through WebFetch). In the browser, Gallica returned a Cloudflare "Sorry, you have been blocked" page, so I **stopped and did not retry**. The archivesetmanuscrits record itself loaded normally. The images still need a human browser download or the Ktiv copy.
  - **Contradiction:** an article in *Tsafon* 56 lists "Hébreu 839, Ibn Ezra, Ibn Gabirol, Maïmonide et al., italien du XVe siècle". The BnF record says 14th century and lists the Idra. Treat the BnF record as authoritative.
- **O8 Escorial G-I-15: not online.**
  - Matt's sigla list: "Escorial … G-I-15, 14-15th c" (אס3). It is densely cited for 127b–131a, so it is probably complete.
  - RBME Digital (`https://rbme.patrimonionacional.es/s/rbme`), searched 2026-12-05: "Zohar" gives 0 results; "hebreo" gives only 2 items (a Bible and Kimhi in Castilian).
  - A web search found no digitised copy.
  - The Llamas catalogue PDF (`aids/manifests/escorial-hebreos_2.pdf`, 117 pp.) has OCR too poor to grep. A human could look up G-I-15 there.
  - The NLI Ktiv / IMHM microfilm is the likely route; Ktiv was unreachable from the shell (DNS).
  - Open: obtain the Ktiv film number and check its access terms.

## 5. Things that contradict or refine the plan

1. **Friedberg opening.** It is at canvas 0534 (263v), not 515–525. Pass 1 covers 7 pages, 263v–266v.
2. **Friedberg rights contact.** The manifest attribution gives digitalinitiatives@library.utoronto.ca; the metadata "Rights" field gives fisher.library@utoronto.ca. Use both for the courtesy notice. The manifest's "Place: Germany" conflicts with its own note "Shabtai Balbo of Candia, Crete".
3. **Paris 839 is digitised.** The plan says "not found on Gallica"; that is now wrong. It is incomplete for this passage (see O8). The plan's note "16 citations, different opening, lacunae" is confirmed and made specific.
4. **Vatican 186 placement.** It holds the Idra under the Qedoshim running head, not under Naso. This is worth an apparatus note.
5. **Sefaria Community Translation.** It has 3 segments (§§54–56) in §§1–71. The plan's "about 21" refers to the whole Idra.
6. **Sefaria §1 includes the Mantua editor's note.** §1 boundaries in the manuscripts start at תניא/תאנא אר"ש.
7. **Mathers.** The span is ¶1–208, ch. I–X. The Wellcome rights statement is a PDM, as the plan says.

## 6. Not done (out of scope or blocked)

- No Cremona check: no images were located in this pass, and the plan's §2.2 rejected it as copy text anyway.
- No transcription, translation, repository edits or commits.
