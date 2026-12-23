"""Parse one column of a TLHdig AOxml manuscript file into house-notation lines.

Usage: python3 -I parse_col.py <AOxml file> <column label e.g. "Vs. I"> <out.json>

Mechanical conversion only. TLHdig markup -> house notation:
  del_in / del_fin   -> [ ]      (lost)
  laes_in / laes_fin -> ⸢ ⸣      (damaged)
  corr c="!"         -> !        (corrected sign)
  corr c="?"         -> (?)      (uncertain)
  <d>D</d>           -> {d}; other determinatives {X} (incl. {MEŠ}, {ḪI.A}, {KAM})
  <sGr>, <aGr>       -> upper case as given; recorded per line in `logograms`
  … (TLHdig lost-word placeholder) kept as …
  an empty break region (nothing between [ and ]) -> [...]
"""
import html
import json
import re
import sys
import xml.etree.ElementTree as ET

src, col, out = sys.argv[1], sys.argv[2], sys.argv[3]
raw = open(src, encoding="utf-8").read()
# A word element that only opens a bracket and carries a footnote (KUB 17.10 i 16′) is the bracket of the next word: no lost text.
import re as _re
raw = _re.sub(r'<w[^>]*>\s*<del_in/>\s*(<note[^>]*/>)\s*</w>\s*(<w[^>]*>)(?=(?:(?!</w>).)*<del_fin/>)', r'\2\1<del_in/>', raw, flags=_re.S)
# Bo 5019 14′: a paragraph rule written inside an empty word element; it is the rule itself
raw = _re.sub(r"<w>\s*(<parsep(?:_dbl)?/>)\s*</w>", r"\1", raw)
body = raw[raw.index("<AO:Manuscripts>"):raw.rindex("</text>")]
# namespace prefixes are not declared in the fragment; neutralise them
body = body.replace("AO:", "AO_")
root = ET.fromstring("<root>" + body + "</root>")

MARK = {"del_in": "[", "del_fin": "]", "laes_in": "⸢", "laes_fin": "⸣", "ras_in": "*", "ras_fin": "*"}  # *x* = TLH Rasur brackets (written over an erasure)


def strip_note(c):
    c = html.unescape(c)
    c = c.replace("<del_in/>", "[").replace("<del_fin/>", "]")
    c = re.sub(r"[\u2329\u3008][^\u232a\u3009]*[\u232a\u3009]", "", c)
    c = re.sub(r"<[^>]*>", "", c)
    return re.sub(r"\s+", " ", c).strip()


def render_inner(el, logos, notes, s=""):
    """Render children of el (recursively) into s."""
    for ch in el:
        t = ch.tag
        if t in MARK:
            s += MARK[t]
        elif t == "d":
            inner = render_inner(ch, logos, notes, ch.text or "")
            s += "{d}" if inner == "D" else "{" + inner + "}"
        elif t in ("sGr", "aGr"):
            start = len(s)
            s = render_inner(ch, logos, notes, s + (ch.text or ""))
            logos.append({"form": s[start:].strip("-"), "type": "sumerogram" if t == "sGr" else "akkadogram"})
        elif t == "num":
            s = render_inner(ch, logos, notes, s + (ch.text or ""))
        elif t == "corr":
            c = ch.get("c")
            s += "!" if c == "!" else "(?)" if c in ("?", "(?)") else "(" + c + ")"
        elif t == "space":
            s += "(space)"
        elif t == "c":  # <c type="sign">X</c>: a sign named inside TLHdig's angle brackets
            s = render_inner(ch, logos, notes, s + (ch.text or ""))
        elif t == "AO_AkkGLOS":  # KBo 52.12: a script tag around signs, no sign of its own
            s = render_inner(ch, logos, notes, s + (ch.text or ""))
        elif t == "surpl":  # superfluous sign, given in c
            s += "<<" + (ch.get("c") or "") + ">>"
        elif t == "gap":  # "(Rasur)" inside a word (KUB 17.10): an erasure on the tablet, nothing lost
            notes.append({"after": s, "n": None, "text": "TLHdig: " + (ch.get("c") or "")})
        elif t == "clb":  # KBo 26.74 i 2′: a clause break written inside a word element; no signs
            pass
        elif t == "note":
            notes.append({"after": s, "n": ch.get("n"), "text": strip_note(ch.get("c", ""))})
        else:
            raise SystemExit("unhandled tag in w: " + t)
        s += ch.tail or ""
    return s


def render_w(w, logos, notes, wordpos):
    k = len(notes)
    s = render_inner(w, logos, notes, w.text or "")
    for nt in notes[k:]:
        nt["word_index"] = wordpos
    return s


lines = []
cur = None
in_col = False
last_clause = None
last_id = None
events = list(root)
for el in events:
    t = el.tag
    if t == "lb" and el.get("lnr") is None:  # bare <lb/> (KBo 26.61+ after iii 28): no line, ignore
        continue
    if t == "lb":
        lnr = el.get("lnr").strip()
        m = re.match(r"(?:\{€([\d+]+)\}\s+)?(.*)$", lnr)
        frag, lab = m.group(1) or "", m.group(2).strip()
        own = lab
        if "/" in lab:  # "1′/Rs. III 63″": fragment's own line / column line
            own, lab = lab.split("/", 1)
            if not re.match(r"\D", lab.strip()) and re.match(r"\D", own.strip()):
                # "Vs. II 12/1′" (KBo 26.61+): column line / fragment's own line
                own, lab = lab, own
        mm = re.match(r"(.*?)\s*(\d+[a-z]?[′″]*)$", lab)
        unnumbered = mm is None  # e.g. "{€4} lk. Rd." (KBo 26.64+): a one-line edge with no number
        colname, ln = (lab.strip(), "1") if unnumbered else (mm.group(1).strip(), mm.group(2))
        in_col = colname == col
        if in_col:
            cur = {"lnr": lnr, "frag": ("€" + frag) if frag else "", "line": ln, "ownLine": own.strip(), "cu": el.get("cu"),
                   "words": [], "logograms": [], "notes": [], "clauses": [],
                   "continues_clause": last_clause, "unnumbered": unnumbered, "continues_clause_id": last_id, "clause_ids": [], "ruling_after": None, "gap_after": None, "gaps_after": []}
            lines.append(cur)
        else:
            cur = None
    elif not in_col or cur is None:
        continue
    elif t == "clb":
        if el.get("id") is None:  # KBo 3.7 Rs. III: a clause break without an id; the clause runs on
            cur.setdefault("clb_without_id", []).append(len(cur["words"]))
            continue
        cid = int(el.get("id"))
        cur["clause_ids"].append([cid, len(cur["words"])])
        last_id = cid
        if not cur["words"]:
            cur["continues_clause_id"] = None
        if el.get("nr") is None:  # KUB 36.1 has clause ids only: no edition line number
            continue
        cn = int(el.get("nr"))
        cur["clauses"].append([cn, len(cur["words"])])
        last_clause = cn
        if not cur["words"]:
            cur["continues_clause"] = None
    elif t == "w":
        cur["words"].append(render_w(el, cur["logograms"], cur["notes"], len(cur["words"])))
    elif t in ("parsep", "parsep_dbl"):
        cur["ruling_after"] = "double" if t == "parsep_dbl" else "single"
    elif t == "gap":
        cur["gap_after"] = {"t": el.get("t"), "c": el.get("c")}
        cur["gaps_after"].append({"t": el.get("t"), "c": el.get("c"), "at_head": not cur["words"], "after_word": len(cur["words"])})
    elif t == "note":
        cur["notes"].append({"after": " ".join(cur["words"]), "n": el.get("n"), "text": strip_note(el.get("c", ""))})
    elif t in ("join", "format", "annotation"):
        continue
    elif t == "AO_ParagrNr":  # e.g. c="Kolophon": the edition's paragraph label
        if cur is not None:
            cur.setdefault("paragraph_labels", []).append(el.get("c"))
        continue
    elif t in ("space",):
        cur["words"].append("(space)")
    else:
        raise SystemExit("unhandled top-level tag: " + t)

for L in lines:
    # a clause break with no word after it on this line opens a clause on the next line
    L["trailing_clause_break"] = [c for c, k in L["clauses"] if k >= len(L["words"])]
    L["clauses"] = [c for c, k in L["clauses"] if k < len(L["words"])]
    L["clause_ids"] = [c for c, k in L["clause_ids"] if k < len(L["words"])]
    s = " ".join(w for w in L["words"])
    # TLHdig angle brackets -> house ASCII: 〈〈x〉〉 superfluous/erased, 〈x〉 omitted
    s = re.sub("[\u2329\u3008]{2}", "<<", s)
    s = re.sub("[\u232a\u3009]{2}", ">>", s)
    s = re.sub("[\u2329\u3008\u2039]", "<", s)
    s = re.sub("[\u232a\u3009\u203a]", ">", s)
    # an empty break region -> [...]; tidy spaces inside brackets
    # "[]" inside one word is different: a damaged edge where the edition marks no text as lost (its page prints "[]") -> [ ]
    s = s.replace("[]", "\x00")
    s = re.sub(r"\[\s*\]", "[...]", s)
    # A bracket edge standing apart from its word (<w>aš-š<del_in/>a</w> <w><del_fin/></w>) is TLHdig's mark for
    # further lost text; the edition's pages print "..." there. Earlier versions of this script dropped it.
    # "[ (_) ]" and "[ …? ]" are one mark each in the edition, not a loss beside a possible word.
    s = re.sub(r"\[\s+(?=…|\(_\)|_|\[)", "[", s)
    s = re.sub(r"(?:(?<=…)|(?<=…\(\?\))|(?<=\(_\))|(?<=_)|(?<=_\(\?\)))\s+\]", "]", s)
    s = re.sub(r"\[\s+", "[... ", s)
    s = re.sub(r"\s+\]", " ...]", s)
    s = re.sub(r"(?<=\w-) (?=-\w)", " ... ", s)
    # a word left open by its hyphen ("UR.S[AG- ḫal-z]e-", "{U[ZU} -ma-m]u") has lost signs next to it
    s = re.sub(r"(?<=[^\W\d_]-) (?=[^\W\d_{])", lambda m: " ... " if m.string.rfind("[", 0, m.start()) > m.string.rfind("]", 0, m.start()) else " ", s)
    s = re.sub(r"(?<=[\w}]) (?=-[^\W\d_])", " ... ", s)
    # a break still open at the line's end: nothing closes it, the rest of the line is lost
    if s.rfind("[") > s.rfind("]"):
        s = s + "...]" if s.endswith("[") else s if s.endswith("…") else s + " ...]"
    s = re.sub(r"\s+", " ", s.replace("\x00", "[ ]")).strip()
    L["translit"] = s
    # restorations: text inside [ ] other than ..., …, x, spaces, damage marks
    rest = []
    for seg in re.findall(r"\[([^\[\]]*)\]?", s):
        core = re.sub(r"[\s.…x⸢⸣\-{}!?()_]", "", seg)
        if core:
            rest.append(seg)
    L["restorations"] = rest
    L["has_break"] = "[" in s or "]" in s
    L["has_damage"] = "⸢" in s or "⸣" in s

json.dump(lines, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for L in lines:
    print(L["line"], L["clauses"], L["continues_clause"], L["ruling_after"] or "", "|", L["translit"], "| R:", L["restorations"])
