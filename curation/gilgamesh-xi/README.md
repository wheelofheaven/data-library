# Gilgamesh XI, lines 19–24

This is a provisional sign index for one witness of the passage used in *The Flood Before Noah*.
The [JSON](bm-35380.json) records 73 sign positions in column i of [BM 35380, Sp II 960](https://www.ebl.lmu.de/library/BM.35380).
The six project reference IDs locate parallel passages in the library.
They do not imply that the composite project reading reflects this particular spelling.
The published chapter and source files remain unchanged.

## Basis and limits

The copy text is the single-fragment drawing in Paul Haupt, [Das babylonische Nimrodepos, no. 60, page 121](https://archive.org/details/dasbabylonische00haupgoog/page/n244/mode/1up), printed in 1891.
The digits 17–22 refer to physical rows on the obverse.
Editorial lines 24 and 25 share a row.
This extract stops at the boat sign in 22a.
The following MUŠ belongs to 22b.
The [Tablet XI score](https://eprints.soas.ac.uk/3349/1/SB_XI_Score.pdf) supplies a cross-check for the line correspondence under witness j.
The separate Nineveh fragments shown in the film have no entries in this index.
Their broken portions must remain visible and any parallel readings need their own witness labels.

The transliteration records proposed sign values.
Braces mark determinatives, and word spacing is editorial.
Each entry in `signs` is an explicit identifier from the [local Oracc Sign List](../../scripts/data/osl.asl), released under CC0.
Each adjacent pair of x coordinates locates one sign in the scan crop.
Positions are approximate where strokes join.
A Unicode glyph represents an abstract sign and varies with the font.
The proof uses Noto Sans Cuneiform for text and keeps the drawing above it for comparison.
The Esagil typeface by Sylvie Vanséveren was used privately for a separate Neo-Babylonian shape check.

## Review and rebuild

Run `python3 -B check.py > /tmp/bm-35380.csv` here to check the references, word divisions, sign names, readings, code points and coordinate counts.
The sign list can test internal consistency only.
A second reader should transcribe the surviving signs independently before seeing the proposal, then resolve disagreements against the original object or a suitable photograph.
Check the endings of lines 19–20 and the personal name on line 23 in particular.
No sign is marked verified.
This draft does not establish the priority of BM 35380 over other witnesses.

Run `bash proof.sh` here after building the [film study](../../../films/kit/studies/flood-documentary/README.md#original-script-study).
It uses the same scan, font cache and private output directory, with Poppler, fontTools, Brotli, Clang, Cairo and FreeType.
The two-page proof and sign index are written to `films/out/flood-witness/`.
The film reads its excerpt boundaries from the sign index and continues to show the hand copy itself.
