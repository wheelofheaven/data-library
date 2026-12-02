# Enūma eliš pilot — reader memo (2026-12-02)

Goal: a diplomatic sign-level transliteration of the **copy-text tablet** for each pilot line, read from its public-domain hand copy, plus labelled fills from the next PD witness. Founder rule: oldest witness first; gaps stay gaps; fills are always labelled.

## Copy text per line (fixed — do not change)

| Lines | Copy text (primary) | Hand copy (image) | Fill witnesses, in order |
|---|---|---|---|
| IV:93–95, 107, 116 | K.5420c (Nineveh, NA), rev. | CT 13 pl. 21 (`img/ct13-pl21.jpg`) | K.3437+Rm.641; 79-7-8,251 (pl. 20) |
| IV:96–106, 108–115, 117–129 | K.3437+Rm.641 (Nineveh, NA), rev. 10–46 | CT 13 pls. 16–19 (`img/ct13-pl16..19.jpg`; reverse is pls. 18–19) | K.5420c (pl. 21); 79-7-8,251 (pl. 20); BM 93016 (pls. 14–15) |
| IV:130–146 | BM 93016 (Borsippa, NB), rev. | CT 13 pls. 14–15 (`img/ct13-pl14..15.jpg`) | none PD older; leave gaps |
| V:1–26 | K.3567+K.8588 (Nineveh, NA), obv. 1–26 | CT 13 pl. 22 | K.8526 (pl. 23); K.5661 and K.13774 (King 1902 vol. I, App. II, pp. 190–192: `img/aids/king1-L315..321.jpg`); K.3445 (pls. 24–25) |
| VI:1–44 | VAT 9676 = KAR 164 (Aššur, NA), obv. 1a–31b (two verses per physical line) | KAR I pp. 285–289 (`img/kar164-L291..295.jpg`) | KAR 356 (VAT 11263 as printed; eBL VAT 11363) (`img/kar356-L312.jpg`, lower fragment), VI:1–8; K.12000b (CT 13 pl. 24), VI:21–44; BM 92629 (King 1902 vol. II pls. XXXV–XXXVII = `img/king2-L88,90,92.jpg`), VI:1–21 |

If you find the copy text has the line in a different place than the table says, record it — don't silently switch witness.

Line numbers are the modern standard numbering (= King 1902 for IV and V; Langdon numbers VI by KAR 164's physical lines with "b" half-lines — map to modern VI:1–44 by counting verses: obv. 1a = VI:1, 1b = VI:2, 2a = VI:3 …). Record the physical position as printed (e.g. `rev. 18`, `obv. 12b`).

## Reading aids (allowed)

- King 1902 vol. I transliteration (left pages) for IV and V: `img/aids/king1-L189..208.jpg`; App. II pp. 190–192 (`king1-L315..321`).
- Langdon 1923 for VI: `img/aids/langdon-L168..186.jpg`.
- These are composites of several tablets. Use them to identify signs, but **every sign you write must be confirmed on the copy-text hand copy**. Where King/Langdon print a sign that the copy-text tablet does not have, it is either a gap (`[...]`) or a fill from a named witness — never copy text.
- Not allowed: eBL, ORACC, CDLI, Lambert, Talon, any modern edition or e-text, the other reader's work.

## Notation (translit)

- Signs joined by `-` within a word, words separated by one space. Sign values: standard modern values with numeric subscripts (u₂, ša₂, i₃, ŠE₃), lower case for syllabic readings, logograms in UPPER CASE with their sign name or reading as you'd write in a standard edition (e.g. `DINGIR`, `AN-e`, `{d}AMAR.UTU` — determinatives in curly braces: `{d}`, `{giš}`, `{mul}`, `{meš}`, plural markers `{meš}` / `MEŠ` as written).
- `[...]` broken signs (one `[x]` per sign if countable; `[...]` if uncertain count). Restorations of broken signs are **not** written in `translit`: brackets hold only `x` or `...`.
- `⸢sign⸣` damaged but readable on the copy.
- `x` an unreadable sign.
- `(sign)` — not used; `<sign>` scribal omission you supply (rare; note it).
- Keep the tablet's spelling exactly; no normalisation.

## Fills

For each line also give `fills`: signs **from a named fill witness** that close a gap in the copy text, in witness order from the table. Each fill: `{"witness": "K.5420c rev. 12 (CT 13 pl. 21)", "translit": "the signs as read on that witness's copy", "closes": "which gap (e.g. 'start of line', 'after ša₂')"}`. Only fill from the listed witnesses; if none preserves the gap, leave it.

## Output

JSON file (path given in your brief):
```
{"reader": "A|B", "block": "...", "lines": [
  {"line": "IV:93", "witness_primary": "K.5420c rev. 1 (CT 13 pl. 21)", "translit": "...", "fills": [...],
   "attestation_line": "primary|primary-with-fills|fill-only|lacuna",
   "uncertain": ["sign-level doubts with crop paths"], "aid_disagreements": ["where King/Langdon print something the copy doesn't support"]}
]}
```
Make crops for every uncertain sign (`magick img -crop WxH+X+Y -resize 300% …`) in your own work folder. Work line by line; save after every 10 lines.
