# Chapter 1 Editor Report (covers chapters 1 and 2)

**Book:** Kojiki (古事記, 712), Wheel of Heaven Translation (KOJ-WOH), Book 1
**Chapters:** 1 = Chamberlain sect. I, "The Beginning of Heaven and Earth" (KOJ-1:1–8); 2 = Chamberlain sect. II, "The Seven Divine Generations" (KOJ-2:1–9)
**Source:** 國史大系 vol. 7 (1898), NDL pid 991097, p. 9–10 (PD; second-read transcription)
**Editor pass:** 2026-11-29 (claude-opus-5-5)
**Status at end of pass:** both chapters `editor-review`, version `0.1.0` → `1.0.0-rc1`; overlay `0.1.0` → `1.0.0`

---

## Summary

- **26 of 26 editorial questions resolved** (16 in chapter 1, 10 in chapter 2); `editorial_questions[]` cleared in both files.
- **Overlay:** 28 Translator entries ratified (rationales expanded to at least three sentences each, with references). One entry renamed, and 6 entries added. Total **34 entries: 25 `inferred`, 8 `direct`, 1 `speculative`.**
- **One speculative entry**, `woh-reading-drifting-land-and-high-heaven-kojiki-woh`, applies to the apparatus only and **needs human sign-off** (see below).
- **Commentary:** 15 of 17 units now have commentary. KOJ-1:3 and KOJ-2:3 have none, because they raise no issue beyond the neighbouring units.
- **English changes, each backed by a glossary change:**
  - 妹 'his younger sister' → 'his sister' (KOJ-2:4–8).
  - Ōtonoji / Ōtonobe glosses → "Great Elder of the Place" / "Great Lady of the Place" (KOJ-2:6).
  - The construal of the KOJ-2:9 note is reworded.

  All other English is the Translator's, unchanged.
- **Lens check:** neither chapter has Wheel of Heaven vocabulary in any English line. 神 is "kami" throughout. 高天原 is rendered literally. The single Wheel of Heaven paragraph sits at the end of the KOJ-1:5 commentary and is labelled "Wheel of Heaven reading (interpretive; not part of the translation)".

---

## Speculative entries requiring sign-off

### `woh-reading-drifting-land-and-high-heaven-kojiki-woh`

**Source:** KOJ-1:1 (於高天原成神) and KOJ-1:5 (國稚如浮脂而久羅下那洲多陀用幣琉之時)

**WoH choice:** the English is unaffected. One labelled commentary paragraph at KOJ-1:5 does three things, in this order:
1. It gives the mainstream reading first: a cosmogony that starts from an unformed, watery state.
2. It notes the order of events: beings are already present in the Plain of High Heaven while the land below drifts, and the land is later made firm on the heavenly kami's orders.
3. It reads this alongside the canon's account of an Earth "entirely covered with water and thick mists", on which the Elohim raised matter from the sea floor to form a single continent (TBWTT 2:7, 2:14; 2:12 is cited in the entry).

**Why speculative:**
- The canon (TBWTT plus Yahweh's paragraphs in ETTMTTP ch. 2, per ADR 0018) never mentions the Kojiki.
- The Kojiki says nothing about where the heavenly kami come from.
- Only the cited TBWTT statements are canon. The link between the two texts is an interpretive synthesis.

The entry follows the Thomas `woh-reading-*` model: one auditable place that one decision can remove. To remove it, delete the last paragraph of the KOJ-1:5 commentary and drop the id from that unit's glossaryRefs.

**Recommendation:** ship as apparatus only. It is the one point where the lens touches these sections. The mainstream reading comes first, and the paragraph states its own limits.

### Reclassification for review: 7 name glosses moved from `speculative` to `inferred`

The Translator marked seven glosses `speculative`:
- `toyokumonu`
- `uhijini`
- `suhijini`
- `tsunuguhi`
- `ikuguhi`
- `otonoji`
- `otonobe`

The reason given was that each etymology is disputed. I reclassified all seven as `inferred`. In this program `speculative` means a synthesis that goes beyond any source. Each of these glosses has a philological basis:
- **Toyokumonu, Tsunuguhi, Ikuguhi:** the Kojiki writes these names semantically (no 以音 note), and the glosses follow its characters.
- **Uhijini, Suhijini:** the glosses follow the Nihon shoki's semantic spellings.
- **Ōtonoji, Ōtonobe:** the glosses follow Chamberlain's and Motoori's analyses.

Every rationale and commentary note states the uncertainty and names the alternatives.

This removes the sign-off gate the Translator's labels would have imposed, so I am surfacing it here openly. **The Reviewer or founder may restore `speculative` on any of them.** The alternative would be to leave these names unglossed, but the brief requires glosses.

---

## Unresolved editorial questions

None of the 26 questions is left open. The following items need a decision from the founder or the coordinator. None of them blocks review.

### KOJ-2:1: Library headword for 國之常立神 / 国常立尊 (founder or coordinator)

**Issue:** oomoto-shinyu-woh (reviewer-approved) writes Kunitokotachi-no-Mikoto. This book writes Kuni-no-Tokotachi.

**Decision taken:**
- The Library headword is **Kuni-no-Tokotachi**.
- The Kojiki writes the genitive 之 explicitly.
- The traditional reading of 國常立尊 includes *no*: the Nihon shoki form is read Kuni-no-tokotachi-no-mikoto.

The cross-reference is recorded only in this overlay, in the `kuni-no-tokotachi-theonym-kojiki-woh` notes and in the top-level `crossReferences`.

**Change needed in oomoto-shinyu-woh.** I did not make it. It is listed for the coordinator:
1. OSHIN-1:52: in `translit` and `i18n.en`, change Kunitokotachi-no-Mikoto → Kuni-no-Tokotachi-no-Mikoto.
2. In the OSHIN-1:1 and OSHIN-1:52 commentary (`notes.official`), change the same name. There are 5 occurrences of "Kunitokotachi" in that chapter file.
3. `ushitora-no-konjin-theonym-oomoto-shinyu-woh`: update the `source`, `translit`, `lemma` and `wohChoice` strings, and add a cross-reference to `kuni-no-tokotachi-theonym-kojiki-woh`.
4. Update the overlay `description` string, which mentions "国常立尊 (Kunitokotachi) identification".
5. Bump that overlay's version, because an existing entry is modified (1.0.0 → 2.0.0 under the house rule).
6. Update the editor report wording if the coordinator keeps it in sync.

**Caveat:** "Kunitokotachi-no-Mikoto" is a common spelling in English-language publications of the new religions. If the Ōmoto edition of record glosses 国常立尊 in kana without の, the coordinator may keep "Kunitokotachi" in that text as Ōmoto's own reading, and rely on the cross-reference instead.

### KOJ-1:1: 高天原 in oomoto-shinyu-woh (coordinator, optional)

- The Kojiki keeps Takama-no-hara, a reading fixed by Yasumaro's own note. Ōmoto's Takamagahara is a legitimate later reading and should stay.
- Optional: align Ōmoto's English gloss "High Plain of Heaven" to "Plain of High Heaven". The note treats 高天 as one word.

### KOJ-2:8: Izanagi / Izanami in ofudesaki-woh (coordinator)

- ofudesaki-woh Part 6 writes いざなぎ / いざなみ (OFUDE-6:31, 6:52). The romanization Izanagi / Izanami matches.
- If the ofudesaki overlay glosses the names, it should use "He Who Invites" / "She Who Invites".
- ofudesaki Part 6 does not name Kuni-no-Tokotachi.

---

## Resolution of the 26 editorial questions

| # | refId | Question | Resolution | Entry |
|---|---|---|---|---|
| 1 | KOJ-1:1 | Takama-no-hara vs Takamagahara | Keep "the Plain of High Heaven (Takama-no-hara)". The reading is fixed by Yasumaro's note and by KT/Motoori; Takamagahara is recorded as the later reading. | `takama-no-hara-…` (direct) |
| 2 | KOJ-1:1 | 天地初發之時 | Keep "When heaven and earth first began". The alternative "first opened" is in the commentary. | new `ametsuchi-no-hajime-kojiki-woh` (inferred) |
| 3 | KOJ-1:1 | 成 "came into being" vs "born" | Keep "came into being". The *naru* / *umu* contrast is textual. | `naru-…` (inferred → **direct**) |
| 4 | KOJ-1:1 | 神 as kami; dropping -no-Kami | Keep "kami", lower case, matching Ōmoto. | `kami-neutral-…` (inferred) |
| 5 | KOJ-1:1 | Ame-no-Minakanushi gloss, 御 | Keep "Lord of the August Center of Heaven". "August" renders 御. | theonym (direct) |
| 6 | KOJ-1:1 | Note format; internal 。 (source openQuery) | Keep bracketed in-line notes and omit the internal 。. They are 1898 editorial punctuation. | `warichu-…` (inferred) |
| 7 | KOJ-1:2 | musubi / musuhi; gloss of *hi* | Keep musubi (Motoori, Chamberlain, NS 毗). musuhi is recorded. The gloss is the interpretive analysis. | `takamimusubi-…`, `kamimusubi-…` (inferred) |
| 8 | KOJ-1:4 | 隱身 | Keep "hid their bodies". The commentary leaves the interpretation open. | `mi-wo-kakusu-…` (inferred → **direct**) |
| 9 | KOJ-1:4 | 獨神 | Keep "came into being as single kami". | `hitorigami-…` (inferred) |
| 10 | KOJ-1:5 | 國 "land" vs "earth" | Keep "land". | new `kuni-land-kojiki-woh` (inferred) |
| 11 | KOJ-1:5 | 浮脂 / 浮胎 | Keep 浮脂, "like floating oil" (edition of record). The variant is in the commentary. | new `ukiabura-floating-oil-variant-kojiki-woh` (direct) |
| 12 | KOJ-1:5 | jellyfish; 萌騰; 因 | Keep the draft wording. | new `kurage-nasu-…`, `ashikabi-reed-shoot-…` (direct) |
| 13 | KOJ-1:5 | Umashi-Ashikabi-Hikoji gloss | Keep "Fine Reed-Shoot Prince Elder". *ji* = "elder" is now used consistently with KOJ-2:6. | theonym (inferred) |
| 14 | KOJ-1:6 | toko "eternal" vs "floor" | Keep "Eternal Standing". The compiler's 常 supports it; "floor" is recorded. | theonym (inferred) |
| 15 | KOJ-1:7 | 並 variant | Keep KT (no 並). The sense is unchanged; noted in the commentary. | — |
| 16 | KOJ-1:8 | 別天神 | Keep "the Separate Heavenly Kami". | `kotoamatsukami-…` (inferred) |
| 17 | KOJ-2:1 | Kuni-no-Tokotachi form and gloss | Use the Kuni-no-Tokotachi headword with the gloss "Eternal Standing of the Land". The Ōmoto change is listed above. | theonym (inferred) + notes |
| 18 | KOJ-2:2 | Toyokumonu reading and gloss | Keep Toyokumonu, "Abundant Cloud-Moor". The name is written semantically; Toyokumono is recorded. | theonym (speculative → **inferred**) |
| 19 | KOJ-2:2 | Tone marks | Keep "rising tone" / "departing tone", placed after the name. | `warichu-…` |
| 20 | KOJ-2:4 | 妹 imo | **Changed to "his sister".** OJ *imo* does not mark relative age; the spouse sense is explained in the commentary. | renamed `imo-sister-kojiki-woh` (inferred) |
| 21 | KOJ-2:4 | Uhijini / Suhijini glosses | Keep "Mud-Earth" / "Sand-Earth", from the NS spellings 埿土煮 / 沙土煮. | theonyms (speculative → **inferred**) |
| 22 | KOJ-2:5 | Tsunuguhi / Ikuguhi; 〔二柱〕 | Keep the readings and the glosses taken from the characters. The note is translated without guessing at its function; the commentary discusses it. | theonyms (→ **inferred**), `hashira-counter-…` |
| 23 | KOJ-2:6 | Ō romanization; glosses; 斗 glyph | Keep Ō. **Glosses changed** to "Great Elder / Great Lady of the Place". The 斗 type variant needs no note. | theonyms (→ **inferred**) |
| 24 | KOJ-2:7 | Omodaru / Ayakashikone; 皆以音 | Keep the glosses and "written wholly by sound". | theonyms (inferred) |
| 25 | KOJ-2:9 | 神世七代 | Keep "the Seven Generations of the Age of the Kami". | `kamiyo-nanayo-…` (inferred) |
| 26 | KOJ-2:9 | Construal of the note | **Reworded:** "of the ten paired kami that follow, each two kami together are called one generation". | `kamiyo-nanayo-…` |

---

## Citations for the Reviewer to verify

The Editor added these from reference knowledge and did not check them against a page image in this pass:

1. **Nihon shoki reading note to 皇産靈:** the voiced 毗 *bi* (此云美武須毗). This is cited as support for *musubi* (KOJ-1:2 commentary; `takamimusubi-…`).
2. **Nihon shoki spellings:**
   - 大戸之道 / 大苫邊 (Ōtonoji / Ōtonobe)
   - 面足 / 惶根 (Omodaru / Kashikone)
   - 埿土煮 / 沙土煮 (Uhijini / Suhijini)
   - 伊弉諾 / 伊弉冉 (Izanagi / Izanami)
3. **Later Kojiki narrative:**
   - Takamimusubi is also called Takagi and gives orders in the heavenly councils.
   - Kamimusubi sends help to revive Ōnamuji.
   - The 修理固成是多陀用幣流之國 command opens Chamberlain sect. III.
   - *umu* "give birth" begins with Izanagi and Izanami.
4. **Reception history** (KOJ-1:1, 2:1):
   - Hirata Atsutane's elevation of Ame-no-Minakanushi.
   - Watarai (Ise) and Yoshida Shintō's elevation of Kuni-no-Tokotachi.
   - Kuni-no-Tokotachi as the first kami of the Nihon shoki main text.
5. **Taken from the Translator without independent collation:**
   - the Kokushi taikei head-notes (浮胎 in the Urabe / Kan'ei texts and the 元々集; 並 in Shinpukuji; 以上 in the Ise text; 並 in the Enkei text)
   - the KT kana readings (ムスヒ, *mimi o kakushitamaiki*, *moeagaru*, *hajime no toki*)

---

## Glossary changes for review

### Central glossary

No edits this round (central glossary v6.0.0 has no Japanese lemmata).

**Proposed for promotion** once ofudesaki-woh is settled. These are cross-corpus Japanese terms now used in 3 books:
- a Japanese-source **Hepburn romanization convention**, merged from the oomoto and kojiki entries
- **kami (neutral)**
- the theonym **Kuni-no-Tokotachi**, with its Ōmoto identification recorded as a note
- **Izanagi / Izanami**
- **Takama-no-hara / Takamagahara**, with the reading split documented

### Per-translation overlay (`kojiki-woh/_translation-glossary.json`, 0.1.0 → 1.0.0)

**Modifications** (major bump):
- All 28 Translator entries ratified (`status: ratified-by-editor 2026-11-29`), with rationales rewritten to at least three sentences and named references.
- Renamed: `imo-younger-sister-kojiki-woh` → `imo-sister-kojiki-woh` (was "his younger sister", now "his sister"; reason: OJ *imo* does not mark relative age).
- Modified: `otonoji-theonym-kojiki-woh` (was "Great Male of the Place", now "Great Elder of the Place"; reason: *ji* is glossed "elder" consistently with Hikoji).
- Modified: `otonobe-theonym-kojiki-woh` (was "Great Female of the Place", now "Great Lady of the Place"; reason: kept parallel with Ōtonoji).
- Modified: `kamiyo-nanayo-seven-generations-kojiki-woh` (the construal of the KOJ-2:9 note is reworded).
- claim_type changed:
  - `naru-came-into-being-…` inferred → direct
  - `mi-wo-kakusu-…` inferred → direct
  - 7 name glosses speculative → inferred (see above)
- Notes and cross-references added to:
  - `kuni-no-tokotachi-theonym-…` (headword decision, Ōmoto change request)
  - `takama-no-hara-…`
  - `izanagi-…` and `izanami-…` (ofudesaki)
  - `takamimusubi-…`
- Top-level `crossReferences[]` and `changelog[]` added.

**Added:**
- `ametsuchi-no-hajime-kojiki-woh` (claim_type: `inferred`)
- `kuni-land-kojiki-woh` (claim_type: `inferred`)
- `ukiabura-floating-oil-variant-kojiki-woh` (claim_type: `direct`)
- `kurage-nasu-tadayou-drifting-like-jellyfish-kojiki-woh` (claim_type: `direct`)
- `ashikabi-reed-shoot-kojiki-woh` (claim_type: `direct`)
- `woh-reading-drifting-land-and-high-heaven-kojiki-woh` (claim_type: `speculative`; status: proposed, awaiting human sign-off)

---

## Founder items (summary)

1. Sign off on, or decline, `woh-reading-drifting-land-and-high-heaven-kojiki-woh` (the apparatus paragraph at KOJ-1:5).
2. Confirm the reclassification of 7 name glosses from speculative to inferred, or restore any of them.
3. Ratify Kuni-no-Tokotachi as the Library headword, and decide whether oomoto-shinyu-woh changes to Kuni-no-Tokotachi-no-Mikoto or keeps Kunitokotachi with a cross-reference.
