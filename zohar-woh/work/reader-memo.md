# Zohar, Idra Rabba §§1–71: reader memo (2026-12-05)

Goal: a diplomatic transcription of the copy-text manuscript, line by line, read from its page images. Two readers work blind. A referee later settles every disagreement on the image and aligns the text to the Sulam paragraphs.

Founder rule: the oldest reachable witness is the copy text (`/Users/zara/Development/github.com/wheelofheaven/.claude/rules/library-sources.md`). Here that is **Toronto, Fisher Library, Friedberg MSS 5-015** (early 15th c.; scribe Shabtai Balbo of Candia), fols. 263v–266v. Your transcription is evidence. Report what the scribe wrote, including errors and doubts. Never report what the Zohar "should" say.

Paths are relative to `/private/tmp/claude-501/s/135139483147/scratchpad/round/zohar/`.

## Images

- Full pages: `img/friedberg/full/F4131_0534.jpg` … `F4131_0540.jpg` (2910×4418). Band crops: `img/friedberg/crops/F4131_05NN_band{1,2,3}.jpg`. Map: `friedberg-map.json`.
- Folios: 0534 = 263v (the Idra heading and §1 begin at the foot of the page) … 0540 = 266v (stop at the end of the line where §72 begins with פתח ר' שמעון ואמר ווי מאן דאושיט ידוי בדיקנא. Transcribe that line and mark where §72 begins).
- Make your own enlarged crops for anything doubtful, with Pillow (`python3 -I`) or `magick`, saved in your own folder.

## Aids

- **Allowed:** dictionaries and grammars of Jewish Babylonian / Zoharic Aramaic (Jastrow, Sokoloff and the like), general palaeography knowledge, and abbreviation lists (Ashkenazi's *Otzar Rashei Teivot* and the like).
- **Not allowed while you read:** any edition or e-text of the Zohar (Sefaria, Wikisource, Mantua, Cremona, Vilna, Matt, the Sulam), any translation, the other witnesses' images (`img/mantua`, `img/vat186`), everything in `aids/`, and the other readers' folders. You read this manuscript cold. If you recognise a familiar phrase, still write exactly what this scribe wrote.

## Notation

- **One output line per manuscript line,** keyed by canvas and line number: `{"canvas": "F4131_0535", "line": 12, "text": "…"}`. Count lines from the top of the text block. Lines in the margin or between the lines are separate entries with `"position": "margin-right|margin-left|interlinear-above-line-N"`.
- **Letters as written, unpointed.** Use Unicode Hebrew letters, keep final forms as the scribe wrote them, and do not normalise spelling (fuller or defective spellings, ו/י matres, as written).
- **Abbreviations as written,** with the scribe's mark: ר' , אר"ש, קב"ה, וגו', דכתי'. Expand them only in a separate field: `"expansions": [{"abbr": "אר\"ש", "expansion": "אמר רבי שמעון"}]`.
- **Ligatures:** write the letters, e.g. the אל ligature as אל, and note the ligature in `notes` the first time.
- **Line fillers** (dashes, partial or dilated letters at line end): omit them, and record `"filler": true`.
- **Punctuation:** keep the scribe's ׃ sense dividers and any other marks.
- **Corrections:** a deletion is `{del}…{/del}`, an insertion `{ins}…{/ins}`, with its position in `notes`.
- **Damage and doubt:** `[…]` for lost text; `⸢א⸣` for a damaged but readable letter; `?` after a letter whose identity you doubt (e.g. `ר?`). Remember the confusable pairs in semi-cursive: ד/ר, ה/ח, ו/ז/י, ס/ם, כ/ב, ט/ש. Mark doubt rather than guess.
- **Enlarged words, headings and the catchword** at the page foot: transcribe them and flag them (`"kind": "heading|catchword|enlarged"`).

## Output

One JSON file, at the path in your brief:

```json
{"reader": "...", "order": "forward|reverse", "pages": ["F4131_0534", ...],
 "lines": [ {"canvas": "...", "line": 1, "text": "...", "expansions": [], "uncertain": ["letter-level doubts with crop paths"], "notes": ""} ],
 "summary": "what was hard, how many letters are doubtful, scribal habits noticed"}
```

Save after every 10 lines. Do not translate. Do not edit anything outside your folder. Do not commit.
