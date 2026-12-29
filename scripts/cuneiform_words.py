#!/usr/bin/env python3
"""Cuneiform reading aid from a tablet transliteration, word for word.

Fills `cuneiform` and `cuneiform_confidence` in books whose lines follow one
tablet (Adapa, Etana, Atra-ḫasīs, the Flood Story, Enūma eliš). It uses the
OGSL sign list (scripts/data/osl.asl, CC0) like translit_to_cuneiform.py, and
also reads accented index numbers (ú, qí), {d} and (d) determinatives, half
brackets, and brackets that cut through a sign (ta-ši]m).

  […]      lost text                    [𒀀𒈾]  signs restored by the editor
  …        a sign drawn but not read    ▒      a reading the sign list lacks

A sign that is partly preserved stands outside the brackets. The number of
words always equals the transliteration's, so the reader can pair them.

Usage: python3 scripts/cuneiform_words.py [--dry-run] slug[:chapter,chapter] ...
"""
import collections, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from translit_to_cuneiform import parse_osl, OSL_PATH, LIB

READ, NAME, _ = parse_osl(OSL_PATH)
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
ACUTE = dict(zip("áéíúÁÉÍÚ", "aeiuAEIU"))
GRAVE = dict(zip("àèìùÀÈÌÙ", "aeiuAEIU"))
DETS = {"d", "m", "f", "ki", "giš", "ĝiš", "lú", "lu2", "lu₂", "uru", "kur", "meš", "mušen", "kam", "na4", "na₄",
        "túg", "id2", "íd", "id₂", "ḫi.a", "itu", "iti", "munus", "u2", "ú", "u₂", "kuš", "dug", "mul", "ku6", "ku₆"}
# Readings the list files under another name or lacks.
EXTRA = {"1/2": "𒈦", "dingir.dingir": "𒀭𒀭", "ištu": "𒋫"}
missing = collections.Counter()


def number(n):
    """60 and more in the scribes' units: 36000, 3600, 600, 60, 10, 1.
    28800 is written as eight signs for 3600. Numbers of 216000 and more
    use the same units, although a scribe had a larger one."""
    out = ""
    for unit, signs in ((36000, "𒐬𒐭𒐮𒐰𒐱"), (3600, "𒊹𒐣𒐤𒐦𒐧𒐨𒐩𒐪𒐫"), (600, "𒐞𒐟𒐠𒐡𒐢"), (60, "𒐕𒐖𒐗𒐘𒐙𒐚𒐛𒐜𒐝")):
        k, n = divmod(n, unit)
        while k > len(signs): out += signs[-1]; k -= len(signs)
        if k: out += signs[k - 1]
    return out + (lookup(str(n)) if n else "")


def lookup(r):
    """One reading or sign name -> signs, or None."""
    r = r.translate(SUB)
    idx = ""
    out = []
    for c in r:
        if c in ACUTE: out.append(ACUTE[c]); idx = "2"
        elif c in GRAVE: out.append(GRAVE[c]); idx = "3"
        else: out.append(c)
    r = "".join(out)
    r = r.translate(str.maketrans("āēīūâêîûĀĒĪŪÂÊÎÛ", "aeiuaeiuAEIUAEIU"))
    if idx and not r[-1:].isdigit(): r += idx
    r = r.replace("ĝ", "ŋ").replace("Ĝ", "Ŋ")
    # The list writes ḫ as h.
    r = r.replace("ḫ", "h").replace("Ḫ", "H").replace("'", "ʾ")
    low = r.lower()
    if low.isdigit() and 0 < int(low) < 60:
        tens, one = divmod(int(low), 10)
        return "𒌋" * tens + ("", *"𒁹𒈫𒐈𒐉𒐊𒐋𒐌𒐍𒐎")[one]
    if low.isdigit() and int(low) >= 60: return number(int(low))
    hit = READ.get(low) or EXTRA.get(low)
    if hit: return hit
    return NAME.get(r.upper()) or NAME.get(r.upper().translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")))


def reading(r):
    hit = lookup(r)
    if hit: return hit
    # Oxford-style spelling: the determinative is written on without a mark.
    for p in ("d", "ĝiš", "giš"):
        if r.lower().startswith(p) and len(r) > len(p) + 1 and lookup(r[len(p):]):
            return lookup(p if p != "d" else "d") + lookup(r[len(p):])
    if r.lower().endswith("ki") and len(r) > 4 and lookup(r[:-2]):
        return lookup(r[:-2]) + lookup("ki")
    m = re.fullmatch(r"(\d)(\D.*)", r)
    if m and lookup(m[1]) and lookup(m[2]): return lookup(m[1]) + lookup(m[2])
    return None


TOKEN = re.compile(r"\.\.\.|…|[\[\]]|[^\s\-.\[\]…]+|[\-.]")


def morph(piece, st):
    """A sign value without brackets -> signs."""
    piece = piece.strip("()")
    if not piece: return ""
    if piece in ("x", "X") or "/" in piece and piece not in EXTRA: st["gap"] += 1; return "…"
    hit = reading(piece)
    if hit: st["ok"] += 1; return hit
    st["miss"] += 1; missing[piece] += 1
    return "▒"


def word(w, st):
    if re.search(r"[\[\]⸢⸣?!…]|\.\.\.|(?<![^\W\d_])x(?![^\W\d_])", w): st["noted"] += 1
    w = w.translate(str.maketrans("", "", "⸢⸣<>*")).replace("(?)", "").replace("(!)", "").replace("?", "")
    # kul!(MU): the scribe wrote MU.
    w = re.sub(r"[^\s\-.\[\](){}]+!\(([^)]+)\)", r"\1", w).replace("!", "")
    if w == "/": return w
    if "$" in w: w = re.sub(r"^\(?\$.*", "", w).rstrip("$)")  # an editor's remark, e.g. ($Text: DIR$)
    if re.fullmatch(r"[\d\[\]…+x]+", w): w = w.replace("+", "-")  # 10+[20
    # Determinatives become separate signs, joined like any other.
    w = re.sub(r"\{([^}]*)\}", lambda m: "-" + m[1] + "-", w)
    w = re.sub(r"\(([^()\[\]]*)\)", lambda m: "-" + m[1] + "-" if m[1].lower() in DETS else m[1], w)
    out = []
    for piece in re.split(r"[-]", w):
        if not piece: continue
        whole = piece.replace("[", "").replace("]", "")
        # A name with dots that the list knows as one sign group.
        parts = [piece] if whole.lower() in EXTRA else re.split(r"(?<!\.)\.(?!\.)", piece)
        for p in parts:
            p = p.replace("...", "…")
            for seg in re.findall(r"…|[^…]+", p):
                if seg == "…": out.append("…"); st["gap"] += 1; continue
                body = seg.replace("[", "").replace("]", "").strip("()")
                if not body: out.append(re.sub(r"[()]", "", seg)); continue
                first = next(i for i, c in enumerate(seg) if c not in "[]()")
                last = max(i for i, c in enumerate(seg) if c not in "[]()")
                pre = "".join(c for c in seg[:first] if c in "[]")
                mid = [c for c in seg[first:last] if c in "[]"]
                post = "".join(c for c in seg[last + 1:] if c in "[]")
                # A bracket inside the value: part of the sign is there.
                if mid == ["]"]: pre += "]"
                elif mid == ["["]: post = "[" + post
                elif mid[:1] == ["]"] and mid[-1:] == ["["]: pre += "]"; post = "[" + post
                out.append(pre + morph(body, st) + post)
    s = "".join(out)
    while "[]" in s or "][" in s: s = s.replace("[]", "").replace("][", "")
    return s


def line(t):
    st = collections.Counter()
    cun = " ".join(word(w, st) for w in t.split(" "))
    n = st["ok"] + st["miss"]
    if not st["ok"]: return (cun if "…" in cun else ""), "low"
    share = st["ok"] / (n + st["gap"])
    conf = "full" if not st["miss"] and not st["noted"] else "partial" if share >= .6 else "low"
    return cun, conf


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    for a in args:
        slug, _, chs = a.partition(":")
        meta = json.loads((LIB / slug / "_meta.json").read_text(encoding="utf-8"))
        tally = collections.Counter()
        for cf in meta["chapterFiles"]:
            if chs and str(cf["n"]) not in chs.split(","): continue
            p = LIB / slug / cf["file"]
            text = p.read_text(encoding="utf-8")
            d = json.loads(text)
            for part in [d] + (d.get("segments") or []):
                for v in part.get("lines") or []:
                    if not (v.get("translit") or "").strip(): continue
                    c, conf = line(v["translit"])
                    assert len(c.split(" ")) == len(v["translit"].split(" ")) or not c, v["refId"]
                    v["cuneiform"] = c or None
                    v["cuneiform_confidence"] = conf if c else None
                    tally[conf] += 1
                    if dry and tally[conf] < 5: print("  ", v["refId"], v["translit"], "\n     ", c, conf)
            if not dry:
                p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(slug, dict(tally))
    if missing: print("not in the sign list:", dict(missing.most_common(80)))


if __name__ == "__main__":
    main()
