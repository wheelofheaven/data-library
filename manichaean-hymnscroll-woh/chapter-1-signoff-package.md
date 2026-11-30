# The Manichaean Hymnscroll, chapter 1 — sign-off package

**Status:** `stable` 1.0.0. Signed off by zarazinsfuss on 2026-11-29 ("all as recommended").
**Text:** 歎諸護法明使文 *Hymn in Praise of the Light Envoys Who Protect the Law* (Taishō T54 no. 2140, pp. 1274b24–1275b10; British Library S.2659). 70 couplets, a title/attribution heading and two part headings.
**Glossary:** per-book overlay v1.1.0, 29 entries (18 direct, 8 inferred, 3 speculative, all three signed off). The central glossary is untouched.

## Summary

| Metric | Value |
|---|---|
| Couplets | 70; `text` byte-identical to `source-lzh-1.json` |
| Reviewer verdicts | 66 approve / 4 revise / 0 flag (all 4 revisions applied) |
| Glossary review | 24 approve / 4 revise / 1 flag (all applied or ruled) |
| Notes (`notes.official`) | 27 paragraphs |
| Lens leakage in lines | 0 |
| Wheel of Heaven comparison notes | 0 (the v. 47 note was deleted) |

## Rulings applied (2026-11-29)
- **v. 53:** 𮂶 read as 科 (禾 + 升; CBETA gaiji CB02123). New line: "Diligently prune and cut down the thorns in the field of the Law, so that all the seedlings and grain may flourish and ripen." The note says the manuscript is still to be checked.
- **v. 1 note:** the scroll writes 鳥 and 烏 for the same transcription, so the incipit may start with 烏 *wū-*. 忙儞 is the scroll's own spelling of Mani (1274a11–12; 1273b23, 1273c29, 1276a19).
- **v. 16 note:** adds the Buddhist sense of 善信, "devout lay believers", and explains why the courier sense is preferred.
- **v. 59 note + `jiufu-save-the-father`:** cite the scroll's 先意父 (1273b02). Lower-case "the father" is kept.
- **v. 47:** the speculative Wheel of Heaven comparison note is **deleted** by founder ruling. No glossary entry carried it.
- **Glossary:**
  - `kuantai`: the compound occurs six times; v. 24 (安泰寬) is marked as related, not identical.
  - `textual-readings`: the v. 53 reading is now 科.
  - `incipit`: the 鳥/烏 point is added.
  - `attribution`: 忙儞 = Mani.
  - `liaojian`: the 1275b22 parallel is added.
- **Speculative name identifications signed off** as commentary only: the incipit (āfur-), 劫傷怒思 = Kaftīnus, and the attribution. Each entry carries `signedOffBy`/`signedOffAt`.
- 法門 stays "the gate of the Law".
- `commentary` was moved to `notes.official`. `editorial_questions` is empty.

## Open checks carried forward
1. The manuscript **S.2659** (IDP images) at vv. 1 (鳥/烏), 11, 15, 18, 32, 33, 41 and 53.
   - 2026-11-30: attempted. The IDP record [Or.8210/S.2659](https://idp.bl.uk/collection/007FA6BD11B34762943ABB5649900B6E/) is online (paper scroll, 700–799, 28.5 × 1021 cm), but it shows no images and its IIIF manifest does not load. The check stays open until the images are back.
2. **Tsui Chi 1943** (BSOAS 11) with **Henning's** notes: 耶俱孚, 劫傷怒思, the incipit and the attribution.
3. **Mikkelsen 2006** (*Dictionary of Manichaean Texts* III.4): the same items.
4. Citation shelf: add the Classical Chinese and Manichaean references the reviewer listed.

## Files
- `chapter-1.json`: stable 1.0.0, with `humanRuling` added. `reviewerReport` is kept.
- `_translation-glossary.json`: v1.1.0.
- `_meta.json`: chapter list filled in (1 chapter, 70 paragraphs); the description is no longer "Planned".
