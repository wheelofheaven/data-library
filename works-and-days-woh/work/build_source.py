"""Build works-and-days-woh/source-grc-1.json from the adjudicated readings.

Inputs (same folder): C-final.json (C's text after two blind reads, image
adjudication and the Rzach collation), papyri-layer.json, poxy-second-read.json.
"""
import json
import unicodedata as u

N = lambda s: u.normalize("NFC", s)
C = json.load(open("C-final.json"))
PAP = {l["n"]: l["witnesses"] for l in json.load(open("papyri-layer.json"))["lines"]}

C_ID = "Paris, BnF, grec 2771 (C), 10th c. — Gallica ark:/12148/btv1b100772413"
WIT = {
    "P.Berol.21107": "P.Berol. 21107 (2nd c. AD; DCLP 60068 text, CC BY 3.0)",
    "P.Oxy.3223": "P.Oxy. XLV 3223 (2nd c. AD; read from the Oxford image, two readers)",
    "P.Oxy.3222": "P.Oxy. XLV 3222 (3rd c. AD; read from the Oxford image, one reader)",
    "P.Oxy.3224": "P.Oxy. XLV 3224 (2nd c. AD; read from the Oxford image)",
    "P.Genav.94+P.Berol.7784": "P.Genav. inv. 94 + P.Berol. 7784 (4th–5th c. AD; DCLP 60155 text, CC BY 3.0)",
}

# Papyrus readings that go into the text (founder ruling 2026-12-14: a
# legibly preserved papyrus reading overrides C; C goes to variants).
OVERRIDE = {
    "146": ("ὕβριες", "ὕβριος", "P.Berol.21107", "ὑβριο is preserved; the ο rules out C's ὕβριες. P.Oxy. 3222 does not preserve the word."),
    "150": ("χάλκεοι δ' οἶκοι", "χάλκεοι δέ τε οἶκοι", "P.Berol.21107", "δέ τε οἶκοι preserved in P.Berol. 21107; P.Oxy. 3222 (one reader) has ]λκεοι δε τ̣[."),
    "159": ("ἡρώων γένος", "ἡρώων θεῖον γένος", "P.Genav.94+P.Berol.7784", "P.Genav. has θ]εῖον in the line; C writes θεῖον above the line in the first hand."),
    "168": ("ἐς πείρατα", "ἐν πείρασι", "P.Berol.21107", "ἐν πείρασ[ι] preserved; the final ι is the editor's completion."),
    "174": ("ὤφειλον", "ὤφελλον", "P.Oxy.3223", "ωφελλον read by two readers on P.Oxy. 3223; P.Genav. agrees."),
}
# Lines where C's first hand is lost to a later correction: fill from the tradition.
FILL = {
    "148": ("μεγάλοι τὲ", "μεγάλη δὲ", "the rest of the tradition as reported by Rzach 1902",
            "C now reads μεγάλοι τὲ, written by a later hand over an erasure (Rzach). The first hand is not legible; μεγάλη δὲ is the reading of the other manuscripts."),
}
NOTES = {
    "111": "ἐβασίλευεν (not ἐμβασίλευεν) rests on Rzach's report for C; the microfilm image does not settle it.",
    "120": None,
    "121": "Final ν of κάλυψεν per Rzach (ΩΨΦ); doubtful on the image.",
    "126": "ἔσχεν read on the image (the final vowel is open, like ε); Rzach is silent, which would imply ἔσχον. Open check.",
    "135": "ἀθανάτοις read on the image (-τοισ); Rzach is silent, which would imply ἀθανάτους. Open check.",
    "137": "C reads καί ἤθεα; Rzach's apparatus implies κατ' for all manuscripts. The image is clear.",
    "139": "ἐδίδων is C's first hand (Rzach: C m¹); a later correction is implied.",
    "141": "ὑπο- written by a later hand over an erasure (Rzach).",
    "142": "ὀπηδῆ read on the image (last letter with a descender); Rzach is silent (ὀπηδεῖ). Open check.",
    "159": "θεῖον is written above the line in C by the first hand (Rzach: m. eadem superscr.).",
    "166": "Omitted by P.Berol. 21107 (2nd c.), which runs 165 → 167. Kept from C (founder ruling 2026-12-14).",
    "173": "P.Oxy. 3223 (2nd c.) and C go straight on to 174; P.Berol. 21107 (2nd c.) and P.Genav. 94 add the five lines printed here as 173a–e (founder ruling 2026-12-14: keep them, note the split).",
    "177": "P.Genav. 94 reads [π]αύονται (C παύσονται); the Geneva images were not reachable, so it stays a variant.",
    "181": "C's first hand writes γινόμενοι; ε added above by another hand (Rzach).",
    "186": "P.Oxy. 3223 χ[α]λεποις βαζοντ[ — probably χαλεποῖς (C χαλεποῖσι); kept as a variant.",
}
SEGMENTS = [
    ("gold", "The golden race", "109", "126"),
    ("silver", "The silver race", "127", "142"),
    ("bronze", "The bronze race", "143", "155"),
    ("heroes", "The race of heroes", "156", "173e"),
    ("iron", "The iron race", "174", "201"),
]
KRONOS = [
    ("173a", {"rzach": "169", "evelynWhite": "169"}, "[…]νος ἐν[…]", ["P.Berol.21107"]),
    ("173b", {"rzach": "169b", "evelynWhite": "169a"}, "[…]ιν ἔλυσε πατ[…] … […]ν τε θε[…]", ["P.Genav.94+P.Berol.7784", "P.Berol.21107"]),
    ("173c", {"rzach": "169c", "evelynWhite": "169b"}, "[…] ̣ετα τοισι τιμὴ […] … […]χ̣ει ὣς ἐ̣[…]", ["P.Genav.94+P.Berol.7784", "P.Berol.21107"]),
    ("173d", {"rzach": "169d", "evelynWhite": "169c"}, "[…]λλο γένος θηκ[…]", ["P.Genav.94+P.Berol.7784"]),
    ("173e", {"rzach": "169e", "evelynWhite": "169d"}, "[…] ̣ γεγάασιν ἐπὶ […]", ["P.Genav.94+P.Berol.7784"]),
]


def order():
    seq = [str(n) for n in range(109, 202) if n not in (120, 169)]
    i = seq.index("173") + 1
    return seq[:i] + [k[0] for k in KRONOS] + seq[i:]


def line(n):
    if n.startswith("173") and n != "173":
        k = next(k for k in KRONOS if k[0] == n)
        return {
            "n": n, "refId": f"ERGA-{n}", "grc": N(k[2]),
            "witness_primary": WIT[k[3][0]],
            "witnesses_other": [WIT[w] for w in k[3][1:]],
            "attestation_line": "papyrus-only-fragment",
            "altNumbers": k[1],
            **({"aliases": ["ERGA-169"]} if n == "173a" else {}),
            "notes": "Preserved letters only; modern supplements are not printed. Absent from C and P.Oxy. 3223.",
        }
    text, primary, variants, att = C[n], C_ID, [], "manuscript"
    if n in FILL:
        old, new, src, why = FILL[n]
        text = text.replace(N(old), N(new))
        variants.append({"witness": "C (later hand, over an erasure)", "reading": N(old)})
        att, fill = "manuscript-with-fill", {"witness": src, "grc": N(new), "note": why}
    if n in OVERRIDE:
        old, new, w, why = OVERRIDE[n]
        assert N(old) in text, (n, old, text)
        text = text.replace(N(old), N(new))
        variants.append({"witness": "C", "reading": N(old)})
        primary, att = WIT[w] + f" for «{N(new)}»; rest of the line from " + C_ID, "papyrus-reading-over-manuscript"
    obj = {"n": int(n), "refId": f"ERGA-{n}", "grc": text, "witness_primary": primary, "attestation_line": att}
    if n in FILL:
        obj["fills"] = [fill]
    if variants:
        obj["variants"] = variants
    pw = [{"witness": WIT.get(w["id"], w["id"]), "preserved": w["preserved"], "differs_from_C": w["differs_from_C"]}
          for w in PAP.get(n, [])]
    if pw:
        obj["papyri"] = pw
    if NOTES.get(n):
        obj["notes"] = NOTES[n]
    return obj


seq = order()
segs = []
for sid, label, a, b in SEGMENTS:
    part = seq[seq.index(a): seq.index(b) + 1]
    segs.append({"id": sid, "label": label, "preceding_lacuna": None, "lines": [line(n) for n in part]})

source = {
    "type": "greek-manuscript-transcription",
    "composition": "Hesiod, Works and Days 109–201 (the five races)",
    "copyTextRule": "Founder rule 2026-12-01 (oldest witness) and rulings of 2026-12-14: C (Paris gr. 2771, 10th c.), the oldest manuscript with the whole passage, is the running text; where a 2nd–5th-c. papyrus legibly preserves a different reading, the papyrus reading is printed and C's goes to variants; letters that survive only as modern supplements do not count. The papyrus-only lines after 173 are printed as 173a–e, preserved letters only.",
    "method": "C transcribed from the Gallica microfilm images by two blind readers (AI); every disagreement settled on enlarged crops of the image; then collated against Rzach 1902's apparatus for C, which corrected 17 places where both readers had slipped into the vulgate. Papyri: DCLP EpiDoc texts (P.Berol. 21107; P.Genav. 94 + P.Berol. 7784), preserved letters only; P.Oxy. 3223 and 3224 read from the Oxford images by two readers, P.Oxy. 3222 by one.",
    "witnesses": [
        {"id": "C", "description": C_ID, "images": "https://gallica.bnf.fr/ark:/12148/btv1b100772413 (views f9–f13); black-and-white microfilm", "reuse": "We publish our transcription only, never the images."},
        *[{"id": k, "description": v} for k, v in WIT.items()],
    ],
    "collationAids": [
        "A. Rzach, Hesiodi Carmina (Leipzig: Teubner, 1902), editio maior — archive.org hesiodicarmina00hesigoog (public domain); apparatus reports C",
        "H. G. Evelyn-White, Hesiod (Loeb, 1914) — public domain; Perseus TEI (CC BY-SA) read only, not copied",
    ],
    "numbering": "Standard (Rzach/West) line numbers. C lacks 120 and 169. Lines 173a–e follow West's numbering; Rzach 169, 169b–e = Evelyn-White 169, 169a–d (see altNumbers). ERGA-169 is an alias of ERGA-173a.",
    "notation": "Diplomatic for C: spelling, iota adscript and the manuscript's punctuation kept; accents as read; proper names in lower case as written. [ ] lost; underdot = uncertain letter; […] gap.",
    "license": "The ancient text is public domain. This transcription and apparatus: CC0 1.0. Papyrus texts from DCLP (P.Berol. 21107; P.Genav. 94 + P.Berol. 7784): CC BY 3.0, © Digital Corpus of Literary Papyri and LDAB (Trismegistos), credited here.",
    "verificationStatus": "two-reader-transcription-collated; open checks: 111, 121, 122, 126, 135, 138, 142 and some light points in C (need a higher-resolution image); P.Oxy. 3222 has one reader; P.Genav. readings at 113, 160, 177 await the Geneva images; P.Berol. 21107 readings rest on the DCLP text (the image is abraded).",
    "fetchedAt": "2026-12-14",
}
out = {"schemaVersion": 2, "bookSlug": "works-and-days-woh", "chapter": 1,
       "composition": "Hesiod, Works and Days 109–201", "source": source, "segments": segs}
json.dump(out, open("source-grc-1.json", "w"), ensure_ascii=False, indent=1)
print(sum(len(s["lines"]) for s in segs), "line objects")
