# Zohar Idra §§1–71: referee brief

You referee the two blind readings of Friedberg MSS 5-015 (the copy text), and you are an expert in medieval Hebrew manuscripts and Zoharic Aramaic.
Paths are relative to `/private/tmp/claude-501/s/135139483147/scratchpad/round/zohar/`.

- Read `reader-memo.md` first. It sets the notation; keep it.
- The readings are `readings/A/reading.json` (forward) and `readings/B/reading.json` (reverse). Their lines are keyed by canvas and line number; the main-text lines align 1:1.
- Images are in `img/friedberg/full/`; make your own crops at full resolution.

## Steps for your pages

1. **Settle every line where A and B differ, on the image.**
   - Decide letter by letter. Give the agreed text, a decision (A / B / mixed / neither), a confidence (high / medium / low) and a short note with crop paths for every real disagreement.
   - Fold pure notation differences silently: ״ vs ", spacing at line breaks.
   - The divine name is written as three points with a hook. Encode it as `∴` exactly as A did. Record the form in `notes` when it differs.
   - Keep the scribe's spelling, errors included. A suspected scribal error goes in `notes`, never into the text.
2. **Margins.** Settle the margin and interlinear entries the same way. Attach each one to the line it glosses, and say whether it is a correction (supplying an omission) or a variant gloss, and whether it is in the main hand or a later hand.
3. **Collation alarm (after step 1, never before).** Compare your settled lines with the Sefaria vocalized text (`aids/sefaria-vocalized-idra-1-71.json`; strip the vowels).
   - Where they differ, look at the image again to make sure you read the manuscript correctly.
   - The **manuscript reading stands** whenever the image supports it. Sefaria is never copied into the text.
   - Record each real manuscript/Sefaria difference in `collation`: `{"ms": "...", "vulgate": "...", "kind": "spelling|word|omission|addition|order"}`.
   - Spelling-only differences may be counted and summarised rather than listed one by one.
4. **Sulam paragraphs.** Using the Sefaria text only to place boundaries, mark where each Sulam § begins in the manuscript, as `{"sulam": n, "canvas": "...", "line": n, "word_index": n}`. Cover every § that starts on your pages.

## Output

Write `referee/<your-id>/final.json`:

```json
{"lines": [ {"canvas": "...", "line": 1, "position": "main|margin-...", "text": "...", "expansions": [], "decision": "...", "confidence": "...", "note": "...", "collation": []} ],
 "sulam_boundaries": [],
 "summary": ""}
```

Every line on your pages appears. Lines both readers agree on get the decision `"agreed"`.

## Not allowed

Mantua, Vatican, Matt, the Sulam or any translation, beyond the Sefaria alarm in step 3. Do not edit any repository. Do not commit.
