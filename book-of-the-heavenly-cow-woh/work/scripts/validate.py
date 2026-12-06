#!/usr/bin/env python3
"""Validate source-egy-1..4.json against the referee readings, from the output files."""
import json, collections, re, sys
SP = "/private/tmp/claude-501/s/135139483147/scratchpad"
R = SP + "/round/cow/referee"
D = SP + "/dl/book-of-the-heavenly-cow-woh"
s1 = [c for c in json.load(open(R + "/S1/final.json"))["columns"] if int(c["col"]) <= 21]
seti = {c["col"]: c for c in s1 + json.load(open(R + "/S1b/final.json"))["columns"] + json.load(open(R + "/S2b/final.json"))}
tut = {c["col"]: c for c in json.load(open(R + "/T/final.json"))["columns"]}
# Correction map (Editor, 2026-12-05): authorized source corrections logged in each
# source file's `corrections` array (see work/source-corrections.md). The referee files
# keep the pre-correction readings, so apply the logged changes to them before comparing.
for _ch in (1, 2, 3, 4):
    for _c in json.load(open(f"{D}/source-egy-{_ch}.json")).get("corrections", []):
        if "setiCol" in _c:
            _rec, _fld = seti[str(_c["setiCol"])], "egy"
        else:
            _rec, _fld = tut[_c["tutCol"]], "translit"
        if _rec[_fld].count(_c["from"]) != _c["occurrences"]:
            sys.exit(f"correction map: {_c['refId']} {_c['from']!r} not found {_c['occurrences']}x in referee text")
        _rec[_fld] = _rec[_fld].replace(_c["from"], _c["to"])
errors, report = [], []
spieces = collections.defaultdict(list)   # col -> [(text, role, refId)]
tpieces = collections.defaultdict(list)
CONF = {"low": 1, "medium": 2, "high": 3}
counts = collections.Counter()

def ent(e):
    return (str(e), None) if not isinstance(e, dict) else (str(e["col"]), e["span"])

for ch in (1, 2, 3, 4):
    doc = json.load(open(f"{D}/source-egy-{ch}.json"))
    assert doc["source"]["type"] == "egyptian-transliteration-from-pd-facsimile"
    assert doc["source"]["fetchedAt"] == "2026-12-05"
    nums = [u["n"] for u in doc["units"] if isinstance(u["n"], int)]
    if nums != list(range(1, len(nums) + 1)):
        errors.append(f"ch{ch}: n not continuous {nums}")
    vs = [u["n"] for u in doc["units"] if not isinstance(u["n"], int)]
    if ch == 2 and vs != [f"V{i}" for i in range(1, 20)]:
        errors.append(f"ch2 captions {vs}")
    if ch != 2 and vs:
        errors.append(f"ch{ch} has captions")
    for u in doc["units"]:
        if u["refId"] != f"BHC-WOH-{ch}:{u['n']}":
            errors.append("refId " + u["refId"])
        counts[(ch, u["witness_primary"])] += 1
        counts[("conf", u["confidence"])] += 1
        fill_spans = {(str(e["col"]) if not isinstance(e["col"], str) else e["col"], json.dumps(e)) for f in u["fills"] for e in f["setiCol"]}
        fill_texts = [f["text"] for f in u["fills"]]
        if u["egy"].count("⟦F") != len(u["fills"]):
            errors.append(u["refId"] + " fill markers")
        par = [p["text"] for p in u["parallel"]]
        used_conf = []
        for e in u["setiCol"]:
            col, span = ent(e)
            text = span if span is not None else seti[col]["egy"].strip()
            if u["witness_primary"] == "TUT":
                role = "parallel"
                if text not in par: errors.append(f"{u['refId']} Seti {col} not in parallel")
            else:
                role = "fill" if text in fill_texts else "primary"
                if role == "primary" and text not in u["egy"]:
                    errors.append(f"{u['refId']} Seti {col} primary text not in egy")
                used_conf.append(seti[col]["confidence"])
            spieces[col].append((text, role, u["refId"]))
        tc = u["tutCol"]
        if u["witness_primary"] == "TUT":
            if u["alignment"] not in ("secure", "positional"):
                errors.append(u["refId"] + " alignment")
            for e in (tc if isinstance(tc, list) else [tc]):
                col, span = ent(e)
                text = span if span is not None else tut[col]["translit"]
                if text not in u["egy"]: errors.append(f"{u['refId']} TUT {col} text not in egy")
                tpieces[col].append((text, "primary", u["refId"]))
                used_conf.append(tut[col]["confidence"])
        else:
            if tc: errors.append(u["refId"] + " Seti unit with tutCol")
        exp = min(used_conf, key=CONF.get)
        if u["confidence"] != exp:
            errors.append(f"{u['refId']} confidence {u['confidence']} != {exp}")
    for f in doc["framing"]:
        col, span = ent(f["tutCol"])
        tpieces[col].append((span or tut[col]["translit"], "framing", f"ch{ch}-framing"))

# every Seti column exactly once (pieces partition the settled text)
for col in [str(i) for i in range(1, 96)] + [f"V{i}" for i in range(1, 20)]:
    ps = spieces.get(col, [])
    if not ps:
        errors.append(f"Seti {col} unused"); continue
    if " ".join(p[0] for p in ps) != seti[col]["egy"].strip():
        errors.append(f"Seti {col} pieces do not reproduce the column exactly once: {[p[2] for p in ps]}")
for col in seti:
    if col not in spieces: errors.append("unused " + col)
# every TUT column exactly once
for col, rec in tut.items():
    ps = tpieces.get(col, [])
    if not ps:
        errors.append(f"TUT {col} ({rec['kind']}) unused"); continue
    if " ".join(p[0] for p in ps) != rec["translit"]:
        errors.append(f"TUT {col} pieces do not reproduce the column exactly once: {[p[2] for p in ps]}")
    roles = {p[1] for p in ps}
    if rec["kind"] == "framing" and roles != {"framing"}:
        errors.append(f"TUT {col} framing used as text")
    if rec["kind"] != "framing" and "primary" not in roles:
        errors.append(f"TUT {col} cow text not primary")
    if col == "S-37" and roles != {"primary", "framing"}:
        errors.append("S-37 foot")

role_count = collections.Counter(p[1] for v in spieces.values() for p in v)
print("Seti columns checked:", len([c for c in spieces]), "pieces by role:", dict(role_count))
print("TUT columns checked:", len(tpieces), "of", len(tut),
      "roles:", dict(collections.Counter(p[1] for v in tpieces.values() for p in v)))
print("units by chapter/witness:", {f"{k[0]}:{k[1]}": v for k, v in sorted(counts.items(), key=str) if k[0] != "conf"})
print("confidence:", {k[1]: v for k, v in counts.items() if k[0] == "conf"})
print("ERRORS:", len(errors))
for e in errors: print("  ", e)
sys.exit(1 if errors else 0)
