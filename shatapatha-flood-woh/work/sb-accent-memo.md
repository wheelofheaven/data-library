# Editor's memo: encoding the accent marks in Weber's Śatapatha-Brāhmaṇa (1855)

**Edition:** A. Weber, *The Çatapatha-Brâhmaṇa in the Mâdhyandina-çâkhâ* (= *The White Yajurveda*, Part II), Berlin/London 1855. The scan is archive.org `india.history.resource.52798`.
**Pages examined:** pp. 75–76 (ŚB 1.7.4.19 to 1.8.1.13, the Manu flood). Copy A is 300 ppi (`img/sb-A-n90.jpg`, `n91`) and copy B is 600 ppi (`img/sb-B-n86.jpg`, `n87`).
**Purpose:** two transcribers who follow this memo should produce byte-identical Unicode. The rule is to encode the printed sign, not the accent it stands for.

All crop files named below are in `scratchpad/vedic/accent/`.

---

## 1. Inventory of marks on pp. 75–76

| # | Printed sign | Where it sits | Examples (page, line) | Crops |
|---|---|---|---|---|
| M1 | **Single short horizontal stroke** below | Under one akṣara | म॒नवे, वै॒, प्रातः॒ (75/15); स॒र्वम् (75/10); पाणि॒भ्याम् (75/15) | `sheet-A90-L15.png`, `A90-L15-avanegya-yathedam.png`, `A90-L15-panibhyam-evam.png` |
| M2 | **Double stroke** below (=) | Under one akṣara | मी- at the start of p. 75 (75/1); ऽए-वैतत् (75/8); तन्मनसै-वैतत् (75/10); सर्वे-णै-वैतत् (75/12); मध्य-ꣳ (76/16) | `A90-L10-manasaivaitat-double.png`, `sheet75-1.png`, `sheet75-3.png`, `A91-L15-madhyam-gum-zoom.png` |
| M3 | **Three dots** below in a row (…) | Under the last akṣara before `॥n॥` | (प्रयाजानुया)जान् ॥९॥ (76/17) | `A91-L16-jaan-threedots.png` |
| M4 | **Six dots** below, two rows of three (⁝⁝⁝) | Under the last akṣara before `॥n॥` | समार्ध्यत ॥१०॥ सैषा (76/18) | `A91-L17-samardhyata-sixdots.png`, `p76-L19-sixdots-samardhyata.png` (copy B) |
| M5 | **"७ं"-shaped nasal sign**: a hooked candra-like curve with a dot at the right shoulder and no headline | After a vowel, before ś/ṣ/s/r/h | वाऽइदꣳ सर्वम्, यज्ञꣳ समिमम् (75/10, after short *a*); यतिथीꣳ समाम् (75/21; 76/1, after long *ī*); एताꣳ ह्येव (76/19); ताꣳ ह (76/10) | `p75-L10-idam-gum.png`, `p75-L10-yajnam-gum.png`, `p75-L21-tithim-gum.png`, `sheet-gum.png` |
| M6 | **Short single stroke under ꣳ** (shorter than M1) | Under the M5 sign | मध्य͇ꣳ॒ ह्येतद् (76/16, after a double stroke); एता॒ꣳ॒ ह्येव (76/19) | `A91-L15-madhyam-gum-zoom.png`, `A91-L17-etam-gum-strokes.png` |
| — | Avagraha ऽ, used for hiatus as well as elision | In the line | वाऽएते, ब्रह्मणऽइति, पाणीऽआपेदे | (not an accent; listed for completeness) |

**Not found:** a stroke-plus-dot combination or any mark above the line. Weber prints no udātta or svarita sign above the line.

**False positives to reject:**

- A **speck** between lines 4 and 5 of p. 75 in copy B, below पुनरारभते (`p75-dot-L4.png`). It is absent in copy A (`A90-L4-straydot-check.png`). Treat any isolated dot as dirt unless it shows in both copies.
- **ढं, which looks like M5.** In यद्विवृढं (75/11, *vívṛḍhaṃ*), ढ is joined to the headline and its anusvāra dot sits above. ꣳ has no headline, and its dot sits at the right shoulder (`p75-L11-vivrdham.png`, `sheet-A90-L10.png`).

---

## 2. What the marks mean

### Verified at source

**Weber, Preface pp. XII–XIII** (leaves n13–n14; crops in `dl-weber/pages/prefXII-accent-top.jpg`, `prefXII-accent.jpg`, `prefXIII-a.jpg`, `prefXIII-c.jpg`).

- The manuscripts use one sign only, "an horizontal stroke beneath the line, for denoting the udâtta as well as the svarita." The udātta carries the stroke under itself (नृषद॒म्). The svarita carries it under the *preceding* syllable (वी॒र्यम्).
- "To avoid this ambiguity I have denoted the svarita in this edition by **two** horizontal strokes beneath the preceding syllable." **M2 is therefore Weber's own editorial sign.** It means "the next syllable is svarita." It does not belong to the manuscripts.
- An udātta loses its stroke before another accented syllable, whether udātta or svarita. A stroke for the svarita is kept before a following accented syllable.
- In crasis with a following unaccented vowel, an udātta becomes svarita (एवैतत्, सैषैतम्). The prepositions आ and प्र are exceptions. This is why the M2 examples above all stand before contracted vowels: mánasaivaitát, sárveṇaivaitát, saíṣā.
- Footnote: the accent marking is not interrupted by the kaṇḍikā numbers. The one exception is that "the underlineal stroke is changed into three dots in the manuscripts … and in this edition respectively also into six of them, if the following svarita is denoted" (तत् ॥१॥ स; तत् ॥१॥ सोऽभि°). **M3 is therefore the single stroke (M1) printed across a kaṇḍikā boundary, and M4 is the double stroke (M2) printed across one.** Both examples on p. 76 fit: समार्ध्यत⁝⁝⁝ ॥१०॥ सैषा marks the svarita of *saíṣā* across ॥१०॥.

**Whitney, *Sanskrit Grammar*, 2nd ed. 1891, §88c** (archive.org `cu31924011326513`, OCR checked). The Śatapatha "uses only a single accent-sign, the horizontal stroke beneath the syllable … put under an acute, or, if two or more acutes immediately follow one another, only under the last of them. To mark an independent circumflex, it is put under the preceding syllable." This describes the manuscript system. Whitney does not mention Weber's double stroke.

**Macdonell, *Vedic Grammar for Students*, 1916, App. III §5** (archive.org `vedicgrammarfor00macduoft`, OCR checked). Macdonell gives the same rule and adds that a svarita "produced by change to a semivowel, by contraction, or the elision of initial a is similarly treated," with *evaitad* as his example.

**Sanity check against the known accent.** Reading 75/15 with these rules gives *mánave ha vái prātár … avanégyam … ā́ jahrur yáthedám pāṇíbhyām avanéjanāyāháranty evam*. This matches the standard accent. The final *evám* is unmarked because the next word, *tásya*, begins with an udātta.

### Not verified (not reached in this pass)

- Leumann, Kiparsky and Cardona on the Śatapatha accent. Nothing in this memo depends on them.
- **M6 (short stroke under ꣳ).** Weber's preface does not explain it. Its two occurrences (76/16, 76/19) both stand before ह्ये, where *hí* + vowel produces a svarita. It may be part of the svarita marking spread over the nasal, but this is unconfirmed. Encode it as printed and list it as an open query.

### Not an accent

- **M5** is the Yajurvedic anusvāra before sibilants, *r* and *h* (recited "gum"). Weber uses the same sign after short and after long vowels (इदꣳ, यज्ञꣳ; यतिथीꣳ, एताꣳ).

---

## 3. Encoding

### 3.1 Code points

| Printed | Encode as | Unicode name | Basis |
|---|---|---|---|
| M1 single stroke below | **U+0952** | DEVANAGARI STRESS SIGN ANUDATTA | The standard "horizontal line below" svara. The Unicode core spec, ch. 12, recommends U+0952 for a horizontal line below. It is supported by all Devanagari fonts tested. The name "anudatta" describes the glyph only; here it marks udātta/svarita. |
| M2 double stroke below | **U+0347** | COMBINING EQUALS SIGN BELOW | Unicode has no Vedic double stroke below: U+1CDA/1CDB are strokes above, U+1CDC is a vertical stroke, U+0333 is a connecting underline. Unicode ch. 12 allows Vedic text to use general combining marks. One code point per printed sign keeps the search pattern `͇` unambiguous. |
| M3 three dots below | **U+1CDF** | VEDIC TONE THREE DOTS BELOW | NamesList places this mark under the heading **"Tone marks for the Satapathabrahmana"** together with U+1CDE TWO DOTS BELOW. This matches Weber's footnote exactly. |
| M4 six dots below | **U+1CDF U+1CDF** | (twice) | No single character exists. Six dots are "three dots, doubled," just as M2 is the doubled M1. Do **not** use U+1CDE (two dots), which is a different sign. |
| M5 ७ं nasal sign | **U+A8F3** | DEVANAGARI SIGN CANDRABINDU VIRAMA ("vaidika anusvāra candrabindu tiryak") | The Unicode character for the Yajurvedic "gum" anusvāra. Unicode says chart glyph shapes are not prescriptive, so Weber's hooked form is a glyph variant. Do not use U+A8F2 (spacing candrabindu, no tiryak) or ं + ्. |
| M6 short stroke under ꣳ | **U+0952 after U+A8F3** | | The same sign as M1 on a narrow base. Record each occurrence in the query list (§3.4). |
| ऽ | U+093D | DEVANAGARI SIGN AVAGRAHA | Keep it wherever printed, including for hiatus (वा॒ऽएते). |

**Rejected alternative for M2:** U+0952 U+0952. It is plain Devanagari, but every font tested overprints the two marks at the same offset (see §4). The result looks like M1 on screen, and proofreaders cannot see the difference.

### 3.2 Placement and ordering

1. **Assign each mark to an akṣara by what is printed.** A stroke belongs to the akṣara under whose right-hand vertical stem its midpoint falls. That akṣara includes any whole conjunct, so put the mark after म in न्म॒ and after य in ध्य͇. Weber sets the stroke under the ā-stem of a syllable with ā, so it can drift right, as in मा॒ज-.
   - If a stroke straddles two akṣaras, pick by the stem rule.
   - If the stem rule is still ambiguous, write the encoding the same way and add an apparatus note. Never move a mark to where the accent "ought" to be.
2. **Order inside the akṣara** follows Unicode ch. 12 R10, "svaras come last": consonant(s) + virama(s) + vowel sign + (ं / ँ / ः) + **mark**. So write प्रातः॒, not प्राता॒ः, and थेदं॒, not थेद॒ं.
   - This is not optional. HarfBuzz inserts a dotted circle (◌) when U+0952 comes before ः or ं (tested in Noto Sans, Noto Serif and Shobhika).
3. **ꣳ is a spacing letter.** A mark printed under the vowel goes before it: ता॒ꣳ. A mark printed under the ꣳ goes after it: ꣳ॒.
4. **Two marks on one akṣara:** write M1 (U+0952) before M2 (U+0347). Both have combining class 220, so normalisation will not reorder them, and the convention fixes the order.
5. **Dots M3/M4** go on the akṣara they are printed under, before the space and ॥. For (प्रयाजानुया)जान् ॥९॥, the dots stand under जा, so write जा᳟न् ॥९॥. Weber's ज can resemble ज्ञ, so read it from context. If the dots fall under a final consonant with virama, put them after the virama.
6. **Unmarked means unmarked.** Do not add marks that Weber suppresses under his rules.

### 3.3 Sample encoded lines

**p. 75, line 15 (ŚB 1.8.1.1):**

```
म॒नवे ह वै॒ प्रातः॒ । अवने॒ग्यमुदकमा॒जह्रुर्य॒थेदं॒ पाणि॒भ्यामवने॒जनायाह॒रन्त्येवं
```

Code points: `092E 0952 0928 0935 0947 0020 0939 0020 0935 0948 0952 0020 092A 094D 0930 093E 0924 0903 0952 0020 0964 0020 0905 0935 0928 0947 0952 0917 094D 092F 092E 0941 0926 0915 092E 093E 0952 091C 0939 094D 0930 0941 0930 094D 092F 0952 0925 0947 0926 0902 0952 0020 092A 093E 0923 093F 0952 092D 094D 092F 093E 092E 0935 0928 0947 0952 091C 0928 093E 092F 093E 0939 0952 0930 0928 094D 0924 094D 092F 0947 0935 0902`

Apparatus: the stroke under मा॒ज- sits between मा and ज; it is assigned to मा by the stem rule.

**p. 75, line 10 (double stroke and ꣳ):**

```
वा॒ऽइदꣳ स॒र्वमाप्तं तन्म॒नसै͇वैतत्स॒र्वमाप्नोति
```

Key sequences:
- `0935 093E 0952 093D 0907 0926 A8F3` (वा॒ऽइदꣳ)
- `0924 0928 094D 092E 0952` (तन्म॒)
- `0938 0948 0347` (सै͇)

**p. 76 (dots and marks on ꣳ):**
- `समार्ध्यत᳟᳟ ॥१०॥ सैषा` (… 0924 1CDF 1CDF 0020 0965 …)
- `यन्म॒ध्य͇ꣳ॒ ह्येतद्` (… 092F 0347 A8F3 0952 …)

All samples are unchanged by NFC and NFD.

### 3.4 Transcriber checklist

- Compare doubtful marks in both copies (A at 300 ppi, B at 600 ppi). A mark printed in only one copy is dirt.
- Keep an open-query list. It starts with:
  - every M6 (stroke under ꣳ);
  - every stroke whose akṣara is decided by the stem rule rather than being obvious;
  - every M3/M4.

---

## 4. Fonts and rendering

The tests below were run with `fc-list` and `hb-shape` (HarfBuzz) on this Mac.

| Code point | macOS system fonts | Noto Sans Devanagari | Noto Serif Devanagari | Shobhika 1.05 |
|---|---|---|---|---|
| U+0952 | SF Devanagari, Kohinoor, ITF, Devanagari MT/Sangam: yes | yes | yes | yes |
| U+1CDF / U+1CDE | **none** (LastResort tofu) | yes | yes | yes |
| U+A8F3 | **none** (tofu) | yes | yes | yes, including a ligature ꣳ+॒ (`CBViramaAnudatta`) |
| U+0347 | Latin fonts only (Arial, Helvetica, Lucida Grande …) | **no** (.notdef) | **no** | **no** |

**What this means:**

- **The reader must ship a webfont.** Use Noto Serif Devanagari or Shobhika. With system fonts on Apple platforms, the dots and ꣳ show as tofu.
- **U+0347 always falls back to a Latin font.** The browser draws it from another font, so it is visible and distinct, but its position under Devanagari is approximate. To fix this, add a small supplementary font or a render-time substitution. A further option is a CSS-scoped span that draws ॒ with a second ॒ offset below it. Storage stays U+0347; only display changes.
- **Doubled identical marks overprint.** In all three Devanagari fonts, U+0952 U+0952 and U+1CDF U+1CDF are placed at the same offset with no mark-to-mark stacking. This is why M2 must not be stored as two U+0952. It also means M4 (U+1CDF ×2) displays as three dots until the reader adds a display rule. The stored data is unaffected.
- **Wrong order produces dotted circles.** A mark before visarga or anusvāra makes HarfBuzz insert ◌. Rule §3.2.2 prevents this.
- **Noto Serif lifts ॒ after ꣳ.** It positions U+0952 after U+A8F3 at a raised offset (y +57), so ꣳ॒ may look odd there. Shobhika's ligature renders it best.

---

## 5. Sources consulted

- **Weber 1855**, Preface pp. XII–XIII: archive.org `india.history.resource.52798`, leaves n13–n14, plus the OCR text `52798_djvu.txt`.
- **Whitney**, *Sanskrit Grammar*, 2nd ed. 1891, §§87–88: archive.org `cu31924011326513`.
- **Macdonell**, *Vedic Grammar for Students*, 1916, Appendix III §5: archive.org `vedicgrammarfor00macduoft`.
- **Unicode 18.0**: NamesList.txt (Vedic Extensions; Devanagari Extended; 0951/0952 annotations); code charts U1CD0 and UA8E0; core spec ch. 12 (§12.1 R10; Devanagari Extended; Vedic Extensions: "Vedic texts may use other nonspacing marks from the General Diacritics block").
