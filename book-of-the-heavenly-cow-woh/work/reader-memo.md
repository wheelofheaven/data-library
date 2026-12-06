# Book of the Heavenly Cow: reader memo (2026-12-05)

Goal: a diplomatic reading of each witness, column by column, from public-domain images. Every reading is done blind: you never see the other reader's work, the TLA, Piankoff, Hornung, Lichtheim or any modern edition or e-text.

Founder rule: the oldest witness comes first, gaps stay gaps, and every fill is labelled (`/Users/zara/Development/github.com/wheelofheaven/.claude/rules/library-sources.md`). Your reading is evidence. Report what the image shows, including damage and doubt. Never report what the text "should" say.

Paths are relative to `/private/tmp/claude-501/s/135139483147/scratchpad/round/cow/`.

## Witnesses and images

| Witness | Siglum | Images | Notes |
|---|---|---|---|
| Tutankhamun, outermost shrine (Carter 207), interior | TUT | `img/tut/S-col-01…37.jpg`, `S-scene-*.jpg`, `W-col-01…21.jpg`, `W-vignette*.jpg`; full photographs in `img/tut-src/`; map `tut-column-map.json` | Incised signs in gilded gesso, photographed by Burton (1932–33). The text faces left and reads left to right. The column ids are ours. There is damage from cracks, staining and an underexposed right edge on the west end. |
| Seti I, KV 17, as drawn in Lefébure 1886 | SETI-L | `img/seti/cols-NNN-MMM.jpg`, `img/seti/vignette-pl17.jpg`; full plates in `img/lef-src/pl{15..18}d-full.jpg`; map `seti-column-map.json` | Column numbers are printed under the columns and run right to left. **Cols 6, 36, 79 and 80 are lost in the binding gutter of this scan**, and cols 5, 35 and 37 are partial. Mark those columns `not-visible`; do not reconstruct them. On pl. XVII, cols 51–55 are right of the cow and 56–62 left of it. |
| Seti I, as drawn in Naville 1876 (TSBA 4), from his squeezes | SETI-N | `img/naville1876/cols-NNN-MMM.jpg`, `vignette-plC-n9.jpg`; full plates in `img/naville1876-src/`; map `naville1876-column-map.json` | An independent copy. Same column numbers as Lefébure. Naville filled cols 58–62 from Mills's squeezes. |

## Reading aids (allowed)

- **Readers of SETI-L only:** Budge 1912, *Legends of the Gods*, typeset hieroglyphs of the same Lefébure text (`img/aids/budge1912/`). It has no column numbers. Also Budge 1904, *Gods of the Egyptians* I, pp. 388–400 (`img/aids/budge1904/`), an interlinear transliteration in an obsolete system, covering the destruction episode only. Use them to identify signs and word division. **Every sign you write must be confirmed on the Lefébure plate.** Where Budge differs from the plate, the plate wins; list the difference in `aid_disagreements`.
- **Readers of SETI-N:** no Lefébure-derived sign aid, because that would break the blind read. You may use the English of Budge 1912 (`aids/gutenberg-9411.txt`) only to orient yourself in the story.
- **Readers of TUT:** the Seti plates (SETI-L/SETI-N) are a *parallel recension*, not the same text. Use them only to identify a sign you can partly see, and record every such case in `uncertain` as "identified with Seti parallel col. N". Never copy a word from Seti that the shrine does not show. Where the shrine's wording differs from Seti, that difference is the point. Report it.
- Standard sign lists and lexica: Gardiner's sign list, Faulkner's *Concise Dictionary* and similar. These are not editions of this text.
- Not allowed: the TLA (any page), Piankoff, Hornung, Maystre, Guilhou, Lichtheim, Wente, any e-text of the Cow, and the other reader's files.

## What to record per column

```json
{"col": "12",                     // SETI: Lefébure/Naville number; TUT: our id, e.g. "S-25"
 "witness": "SETI-L|SETI-N|TUT",
 "status": "read|partial|not-visible",
 "signs": "Gardiner codes in order, top to bottom; groups (quadrats) in parentheses, e.g. (M17 Q3) D21 Z1 ... ; [x] one lost sign, [...] lost stretch of uncertain length, ? after a code = uncertain identification",
 "translit": "Leiden Unified Transliteration (ꜣ ꞽ j ꜥ w b p f m n r h ḥ ḫ ẖ s š q k g t ṯ d ḏ), words separated by spaces, = for suffix pronouns, . for endings where conventional; [...] lost; ⸢ ⸣ damaged but readable; no restorations",
 "uncertain": ["sign-level doubts, each with the position and a crop path if you made one"],
 "aid_disagreements": ["where an allowed aid prints something the image does not support"],
 "notes": "layout notes (caption, rubric in red if visible, column ends mid-word, etc.)"}
```

- Read the signs first, then the transliteration. The `signs` field is what the second reader will be compared on.
- Keep the scribe's spelling. Do not normalise or emend in `translit`. Put a suspected error in `notes` ("probably for …").
- Hatched or broken areas count as lost. Count lost signs if you can (`[x] [x]`); otherwise write `[...]`.
- Crop uncertain spots with `magick <img> -crop WxH+X+Y -resize 300% <your-folder>/crops/<name>.png`, or Python with Pillow (run with `python3 -I`), and cite the crop path.
- Save your output file after every 5 columns. Work only in your own output folder.

## Output

Write a JSON file to the path given in your brief:

`{"reader": "...", "witness": "...", "order": "forward|reverse", "columns": [ ... ], "summary": "what was hard, what is uncertain"}`

Do not translate. Do not edit anything outside your output folder. Do not commit.
