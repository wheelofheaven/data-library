# Kalpa Sūtra, chapter 1 — sign-off package

**Status:** `stable` 1.0.0. Signed off by zarazinsfuss on 2026-11-29 ("all as recommended").
**Text:** the maṅgala and Jinacaritra sūtras 1–30 (Jacobi's numbering), 31 units, from Jacobi's 1879 Leipzig edition (PD).
**Glossary:** per-book overlay v1.1.0, 25 entries (20 direct, 5 inferred, 0 speculative). The central glossary is untouched.

## Summary

| Metric | Value |
|---|---|
| Units | 31; `text` byte-identical to `source-pka-1.json` |
| Reviewer verdicts | 26 approve / 5 revise / 0 flag (all 5 applied) |
| Glossary review | 23 approve / 2 revise (both applied) |
| Notes (`notes.official`) | 22 paragraphs |
| Lens leakage in lines | 0 (vimāna and deva kept) |
| Wheel of Heaven comparison notes | 2 (1:2 revised, 1:28), both inferred |

## Rulings applied (2026-11-29)
- **1:1:** the line reads "had five [events] under Hatthuttarā". The note:
  - credits the kalyāṇaka bahuvrīhi analysis to Jacobi (1879, p. 99);
  - states the dispute over the transfer (Kharatara Gaccha, from Jinavallabha: six; Tapā Gaccha: five);
  - gives the Ācārāṅga parallel as sūtras 1–2 and 3 as far as "mi tti jāṇai".
- **1:2 note:**
  - The vakkaṃtī argument is corrected: the apa+√kram derivation is etymological. The "departure" sense rests on SBE 22, and vyutkrānti is the live alternative.
  - The Wheel of Heaven note is fixed. The dictated canon has no pre-existent teacher who descends; its prophet is conceived by an Elohim father (TBWTT-4:3). The note points to 1:28.
- **1:17–23:** āyā- is rendered "come into" throughout, with 19 and 23 as proposed. `descent-womb-entry-and-transfer` is added to the `glossaryRefs` of 17, 18 and 22.
- **1:22 note:** SBE condenses edition sūtras 22–25 (its §§ 23–25), and from sūtra 21 its numbering runs one ahead.
- **Glossary:**
  - `nakkhatta-and-calendar`: back to the neutral "[events]", with the analysis credited to Jacobi.
  - `descent-womb-entry-and-transfer`: the vakkaṃtī argument is corrected and āyā- is now "come into".
  - `samana` and `mahana`: rationales updated (no longer "open editorial question").
- **Source metadata:** `source-pka-1.json` `source.sutraDivisionNote` now records the SBE numbering offset. Only the metadata changed; `verses[]` is untouched (founder ruling).
- `commentary` was moved to `notes.official`. `editorial_questions` is empty.

## Open checks carried forward
1. The Śvetāmbara commentaries (**Subodhikā**) on the vakkaṃtī triad (1:2).
2. Haribhadra's **Lalitavistarā** on namotthuṇaṃ *dīvo* (1:16).
3. Items the reviewer stated from standard scholarship without checking a PD source:
   - the Kharatara/Tapā dispute;
   - the Marīci story;
   - the Sthānāṅga 10 list.

## Files
- `chapter-1.json`: stable 1.0.0, with `humanRuling` added.
- `_translation-glossary.json`: v1.1.0.
- `_meta.json`: description no longer says "release candidate".
- `source-pka-1.json`: `sutraDivisionNote` only.
