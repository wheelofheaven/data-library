"""Mark letters restored from the editions where A's image shows them lost (Leiden [ ] with supplied letters)."""
import json, sys

p = sys.argv[1]
d = json.load(open(p))
S = {s['refId']: s for s in d['segments'] if s['refId']}
syn = [s for s in d['segments'] if not s['refId'] and 'συμφωνηθέντι' in s['greek']]
FIX = [
    (S['BER-POL-8.1'], "βασι(λέως) ἀρδάτου", "βασι(λέως) ἀ[ρ]δάτου", "A 19,28 ἀ[.]δάτου"),
    (S['BER-ABY-2.1'], "δαισίου", "δ[αι]σίου", "A 25,22 δ[.]σίου"),
    (syn[0], "συμφωνηθέντι", "συμφων[ηθέν]τι", "A 25,31 συμφων[...]τι"),
    (S['BER-APO-1.9'], "εἶτα ἄρξαι ὠτιάρτην", "εἶτα [ἄρ]ξαι ὠτιάρτην", "A 26,5 [..]ξαι"),
]
for s, old, new, why in FIX:
    assert s['greek'].count(old) == 1, (old, s['greek'])
    s['greek'] = s['greek'].replace(old, new)
    s.setdefault('adjudication2', []).append({'item': why, 'from': old, 'to': new,
        'basis': 'letters lost in A, restored after Dindorf; now marked'})
    print(why, '->', new)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
