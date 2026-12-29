#!/usr/bin/env python3
"""Hieroglyphs for the Egyptian books, from the recorded sign codes.

Fills `hieroglyphs` in memphite-theology-woh (codes in `signs`) and
book-of-the-heavenly-cow-woh (codes in source-egy-N.json). Nothing is derived
from the transliteration: every sign was read on the published drawing or
photograph and recorded as a Gardiner code, and is only converted here.

  […]  lost text        …  one lost sign        ▒  a sign that was drawn but
  not identified, or that has no code      ?  an uncertain identification

A space separates sign groups. Unicode text runs in one line, so the scribe's
stacking inside a group is not reproduced.

Usage: python3 scripts/hieroglyphs.py [--dry-run]
"""
import json, re, sys, unicodedata
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent
OPEN, CLOSE = "\U00013379", "\U0001337A"  # cartouche ends


def code(c):
    m = re.fullmatch(r"(Aa|NL|NU|[A-Z])(\d+)([A-Za-z]?)", c)
    if not m: return None
    try: return unicodedata.lookup(f"EGYPTIAN HIEROGLYPH {m[1].upper()}{int(m[2]):03d}{m[3].upper()}")
    except KeyError: return None


def note(m):
    """A bracketed remark in the sign record -> what the reader should see."""
    t = m[1].strip()
    if t == "...": return " LOST "
    if re.fullmatch(r"\d+|[SVW]-?(scene-|vig-)?\d+|blank", t): return " "           # column labels
    if t.startswith("O6 frame:"): return " " + t[9:] + " " if "(" in t else " O6 UNID "
    if t == "plain rectangle enclosing V28 Q3 X1": return " (V28 Q3 X1) "
    if "erased cartouche" in t: return " <LOST> "
    if t.startswith("hatched") : return " LOST "
    if re.match(r"box \d|then:|Breasted's", t) or t == "Breasted 'sic'": return " "
    if re.fullmatch(r"x( x)*", t): return " " + "GAP " * len(t.split())
    if re.match(r"x\b", t): return " GAP "
    return " UNID "


def signs(s):
    s = re.sub(r"\{(?:left|right) file:([^{}]*)\}", lambda m: re.sub(r"\|\s*(left|right) file:", " ", m[1]), s)
    s = re.sub(r"\{[^{}]*\}", " ", s)
    s = re.sub(r"(?<=[?\w])\[[^\]]*\]", " ", s)      # G?[small bird]: the remark describes the sign before it
    s = re.sub(r"\[([^\]]*)\]", note, s)
    s = s.replace("⸢", "").replace("⸣", "").replace("(inverted)?", "").replace("‖", " ").replace("|", " ")
    s = s.replace("<", " ( < ").replace(">", " > ) ")
    out, group, depth = [], [], 0
    for t in re.findall(r"[()]|[^\s()]+", s):
        if t == "(": depth += 1; continue
        if t == ")":
            depth -= 1
            if depth <= 0: depth = 0; out.append("".join(group)); group = []
            continue
        if t == "LOST": u = "[…]"
        elif t == "GAP": u = "…"
        elif t == "<": u = OPEN
        elif t == ">": u = CLOSE
        elif "+" in t and all(code(x) for x in t.split("+")): u = "".join(code(x) for x in t.split("+"))
        else:
            u = code(t.rstrip("?"))
            u = "▒" if not u else u + ("?" if t.endswith("?") else "")
        if depth: group.append(u)
        else: out.append(u)
    if group: out.append("".join(group))
    r = " ".join(x for x in out if x)
    return re.sub(r"\[…\]( \[…\])+", "[…]", r)


# Seti I columns that hold the end of one unit and the start of the next: the
# number of signs before each new unit. The source files keep whole columns.
CUTS = {1: [42], 2: [53], 3: [10], 5: [41], 6: [23], 7: [49], 8: [13], 10: [7], 11: [23], 12: [3], 13: [6, 37],
        14: [41], 15: [61], 17: [6], 18: [12], 19: [32], 21: [44], 22: [30, 66], 24: [9, 58], 26: [18], 27: [6],
        28: [11, 55], 29: [49], 30: [21], 31: [7], 32: [29], 34: [31], 35: [30], 36: [23], 37: [27], 38: [7],
        39: [7], 40: [6, 38], 41: [9, 45], 43: [16], 44: [2, 16], 45: [11], 47: [3], 51: [31], 52: [27],
        53: [19], 54: [7], 55: [17]}


def cut(s, a, b):
    """Signs a..b of a column, keeping the group brackets balanced."""
    out, i, depth = [], 0, 0
    for t in re.findall(r"\[[^\]]*\]|[()]|[^\s()\[]+(?:\[[^\]]*\])?", s):
        if t == "(": depth = 1; out.append("(")
        elif t == ")": depth = 0; out.append(")")
        else:
            if a <= i < b: out.append(t)
            i += 1
    return re.sub(r"\(\s*\)", " ", " ".join(out))


def cow():
    order = {}
    units = []
    for n in range(1, 5):
        for u in json.loads((LIB / f"book-of-the-heavenly-cow-woh/source-egy-{n}.json").read_text(encoding="utf-8"))["units"]:
            units.append((n, u))
            if u["signsScope"] == "whole-columns":
                for c in u["setiCol"]:
                    order.setdefault(c["col"] if isinstance(c, dict) else c, []).append((n, u["n"]))
    res = {}
    for n, u in units:
        if u["signsScope"] != "whole-columns":
            res[n, u["n"]] = signs(u["signs"]); continue
        parts = []
        for part in u["signs"].split("‖"):
            m = re.match(r"\s*\[(\d+)\]\s*(.*)", part, re.S)
            col, body = int(m[1]), m[2]
            who = order[col]
            edges = [0] + CUTS.get(col, []) + [10 ** 6]
            assert len(edges) == len(who) + 1, (col, who, edges)
            k = who.index((n, u["n"]))
            parts.append(cut(body, edges[k], edges[k + 1]))
        res[n, u["n"]] = signs(" ".join(parts))
    return res


def halves(s):
    """Line 1 of the Shabaka Stone runs outward from the centre in both directions."""
    left, _, right = s.split("||")
    left = left.split(":", 1)[1]; right = right.split(":", 1)[1]
    groups = re.findall(r"\([^()]*\)|<[^<>]*>|\[[^\]]*\]|[^\s()<>\[\]]+", left)[::-1]
    groups = ["<" + " ".join(g[1:-1].split()[::-1]) + ">" if g[0] == "<" else g for g in groups]
    return signs("S34 " + " ".join(groups)) + " / " + signs("S34 " + right)


def main():
    dry = "--dry-run" in sys.argv
    c = cow(); done = 0
    for n in range(1, 5):
        p = LIB / f"book-of-the-heavenly-cow-woh/chapter-{n}.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        for v in d["paragraphs"]:
            v["hieroglyphs"] = c[n, v["n"]]
            v["translit"] = v["text"]
            done += 1
            if dry: print(v["refId"], v["text"], "\n    ", v["hieroglyphs"])
        if not dry: p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    assert done == len(c), (done, len(c))
    p = LIB / "memphite-theology-woh/chapter-1.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for seg in d["segments"]:
        for v in seg["lines"]:
            s = v.get("signs") or ""
            v["hieroglyphs"] = (halves(s) if "||" in s else signs(s)) or None
            if dry: print(v["refId"], v["translit"], "\n    ", v["hieroglyphs"])
    if not dry: p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
