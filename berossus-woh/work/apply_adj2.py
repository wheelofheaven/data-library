"""Apply adjudication round 2 (blind forced-choice on high-resolution crops) to the segment text."""
import json, sys

src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
S = d['segments']

# (segment index, old, new, item, basis)
EDITS = [
    (5, "φέρειν δ' αὐτὴν", "φύειν δ' αὐτὴν", "r00 18,14",
     "blind forced choice (medium): υ after φ, no ε-ρ; = Dindorf's φύειν"),
    (5, "τὰς ῥίζας ταύτας κριθ(αῖς)", "τὰς ῥίζας ταῖς κριθ(αῖς)", "t02 18,16",
     "blind forced choice (medium): only τ-α-ι before κριθ-; reverses the third look (ταύτας)"),
    (37, "πάλιν ἐληλυθέναι", "πάλιν ἐλθεῖν", "r15 19,40",
     "blind forced choice (medium): short word ε-λ-θ-ειν; = Schoene/Müller ἐλθεῖν"),
    (45, "κ(αὶ) πέριξ πορευθῆ(ναι)", "κ(αὶ) πεζῆι πορευθῆ(ναι)", "t15 20,14",
     "blind forced choice (medium): π-ε-ζ-ι, no ρ or ξ; reverses the third look (πέριξ, Schoene's 'Cod.')"),
    (61, "μετὰ εὐεδώρεσχον", "μετὰ ἀεδώρεσχον", "t22 25,21",
     "two image readings (reader A and blind reader) give initial α-ε; σ before χ per third look and blind reader; εὐ- was a collation fill"),
    (63, "μὴν κατελάμβανε", "μιν κατελάμβανε", "t24 25,24",
     "reader A and blind reader (medium): tall ι after μ; Dindorf reports μὴν for A - left as an open check"),
    (81, "ἐκ τ(ῶν) χαλδαϊκῶν", "ἐκ τ(ῶν) χαλδαϊκὰ", "r26 26,8",
     "blind reader (low) and adjudicator: ending -κὰ with grave; whether a separate τὰ is written stays open"),
]

OPEN = [
    ("r01 18,15-16", "ἐκ[..] σεθον vs ῥίζας ἐσθίεσθαι/ἐσθίεσθον", "blind reader low; unresolved"),
    ("r02 18,30", "ὑποδεικνύ(ειν) vs -ναι", "blind reader low (reads the suspension as αι); kept the suspension, expansion open"),
    ("r05 19,1", "[.]διφυεῖς vs εἰδιφυεῖς", "undecidable"),
    ("r10 19,21", "ἀφελόντα vs ἀφελόντι", "undecidable"),
    ("r14 19,40", "καθίσῃ vs καθίσαι", "blind reader low (αι-sign); kept καθίσῃ"),
    ("r16 20,11", "εἰπεῖν τε vs εἶπέ τε", "blind reader sees neither (εἶπον τε?); kept εἰπεῖν τε"),
    ("r18 25,10", "λέγ(ει) vs λέγεται", "undecidable; suspension kept"),
    ("t03 18,21", "κ(α)τ(ὰ) τ(ὸν) ὁμορροῦντ(α)", "undecidable; ending at the gutter"),
    ("t08 19,27", "αὖθις παρακατιὼν", "blind reader low: does not see it; kept the third-look reading, flagged"),
    ("t13 19,36-37", "ναυπηγησάμενον/ναυπηγήσαντα", "undecidable; faded"),
    ("t23 25,21", "ᾧ δὴ vs τῷ δὴ", "not in crop"),
    ("t27 25,27", "τισὶ vs τῇσι", "not in crop"),
    ("t32 25,30", "κεχρηματικέ(ναι)", "undecidable"),
    ("t36 25,32", "γενομέν(ου)", "undecidable; ending faded"),
    ("t24 25,24", "μιν vs μὴν", "Dindorf reports μὴν A; two image readings give μιν"),
    ("r26 26,8", "ἐκ τ(ῶν) [τὰ?] χαλδαϊκὰ", "presence of τὰ open"),
]

log = []
for i, old, new, item, basis in EDITS:
    g = S[i]['greek']
    if g.count(old) != 1:
        sys.exit(f"edit {item}: '{old}' found {g.count(old)} times in segment {i}")
    S[i]['greek'] = g.replace(old, new)
    S[i].setdefault('adjudication2', []).append({'item': item, 'from': old, 'to': new, 'basis': basis})
    log.append((item, old, new, basis))

d['adjudication2'] = {'edits': [dict(zip(['item', 'from', 'to', 'basis'], x)) for x in log],
                      'open': [dict(zip(['item', 'reading', 'status'], x)) for x in OPEN]}
json.dump(d, open(out, 'w'), ensure_ascii=False, indent=1)
for x in log:
    print(*x, sep=' | ')
