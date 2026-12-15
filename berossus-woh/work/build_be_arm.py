"""Build berossus-woh source-lat-4.json: Polyhistor's ten kings (F 3b), known only from the Armenian Eusebius,
given in the Latin of Mai & Zohrab (1818) as printed by Müller (FHG II, 1848, p. 499). Translation-only chapter (ruling D3)."""
import json, sys

out = sys.argv[1]
W = ("Armenian version of Eusebius, Chronicle I (6th c.?), known from Matenadaran 1904 (E) and the Jerusalem codex (G); "
     "here through the Latin of A. Mai & J. Zohrab (Milan 1818), as printed by C. Müller, FHG II (Paris 1848), p. 499, fr. 5")
U = [
    ("1.1", "Haec quidem Berosus in primo libro narravit; secundo autem reges singillatim recensuit."),
    ("1.2", "Ut ipse ait, Nabonassarus erat eo tempore rex."),
    ("1.3", "Et regum quidem nomina diligenter acervat, nullum tamen eorum opus peculiariter recitat, fortasse quia nihil memorandum esse arbitratur."),
    ("1.4", "Ex eo igitur regum tantummodo seriem depromere licet."),
    ("2.1", "Hac vero ratione narrationem exorditur, ut Apollodorus ait: nempe primum extitisse regem Alorum ex urbe Babylone Chaldaeum: hunc saris decem regno potitum."),
    ("2.2", "Porro is sarum ex annis ter mille sexcentis conflat."),
    ("2.3", "Addit etiam nescio quem nerum et sossum: nerum ait sexcentis annis constare, sossum annis sexaginta."),
    ("2.4", "Sic ille de veterum more annos supputat."),
    ("3.1", "His dictis, pergit porro, regesque Assyriorum singillatim atque ex ordine enumerat, decem videlicet ab Aloro primo rege usque ad Xisuthrum, sub quo magnum illud primumque diluvium contigisse ait, quod Moses quoque commemorat."),
    ("3.2", "Jam summam temporum, quibus hi reges imperitaverunt, ait esse saros centum viginti, nempe quadraginta tres annorum myriades annosque bis mille."),
    ("4.1", "Tum et disertis verbis ita scribit: Defuncto, inquit, Aloro, regnavit ejus filius Alaparus saris tribus."),
    ("4.2", "Post Alaparum Almelon ex urbe Pantibiblis Chaldaeus saris tredecim."),
    ("4.3", "Almeloni successit Ammenon item ex Pantibiblis Chaldaeus saris duodecim."),
    ("4.4", "Hujus aetate bellua quaedam, cui nomen Idotioni, e Rubro mari emersit, forma ex homine et pisce mixta."),
    ("4.5", "Hinc Amegalarus Pantibiblicus octodecim saris regnavit."),
    ("4.6", "Deinde pastor Davonus Pantibiblicus, qui et ipse saris decem regno potitus est."),
    ("4.7", "Hoc imperante, rursus e Rubro mari emerserunt, eadem hominis itemque piscis figura, monstra quattuor."),
    ("4.8", "Postea regnavit Edoranchus Pantibiblicus saris octodecim."),
    ("4.9", "Eo tempore item apparuit e Rubro mari aliud quiddam simile piscis et hominis, cui nomen Odaconi."),
    ("4.10", "Hos inquit omnes ea, quae ab Oanne summatim dicta erant, accurate exposuisse."),
    ("4.11", "Exin imperavisse Amemphsinum e Lancharis Chaldaeum saris decem."),
    ("4.12", "Tum regnum tenuisse Otiartem e Lancharis Chaldaeum saris octo."),
    ("4.13", "Defuncto denique Otiarte, filium ejus Xisuthrum rexisse imperium saris octodecim: sub eoque evenisse magnum diluvium."),
    ("4.14", "Conflatur igitur summa decem regum et sarorum centum viginti."),
    ("5.1", "Haec est porro regum series: I. Alorus saris X. II. Alaparus saris III. III. Almelon saris XIII. IV. Ammenon saris XII. V. Amegalarus saris XVIII. VI. Davonus saris X. VII. Edoranchus saris XVIII. VIII. Amemphsinus saris X. IX. Otiartes saris VIII. X. Xisuthrus saris XVIII."),
    ("5.2", "Summa, reges decem, sari centum viginti."),
    ("5.3", "Jam ab his centum viginti saris confici aiunt quadraginta tres annorum myriades et bis mille insuper annos; siquidem sarus annis ter mille et sexcentis constat."),
    ("5.4", "Haec in Polyhistoris Alexandri libris narrantur."),
]
NOTES = {
    "2.1": ["Mai's note (1): it is unclear whether Apollodorus or Polyhistor is speaking; the Armenian is ambiguous here."],
    "1.2": ["Müller encloses this sentence in square brackets together with his own comment in upright type, 'Hæc sensu h. l. carent' (these words have no sense in this place); no lacuna is marked."],
    "4.2": ["Müller inserts '(græce Amelon)' after Almelon in upright type: his gloss, not part of the Latin version; omitted from the text.", "Mai's note (3): the Armenian codex writes the city both Pautibiblis and Pantibiblis."],
    "4.4": ["Müller adds in parentheses (his gloss, omitted from the text): Anidostus in Abydenus, Annedotus in Syncellus."],
    "5.1": ["Sum check: 10+3+13+12+18+10+18+10+8+18 = 120 sars, as stated."],
}
lines = []
for n, (r, t) in enumerate(U, 1):
    u = {"n": n, "refId": f"BER-ARM-{r}", "kind": "eusebius-armenian", "lat": t,
         "witness_primary": W, "attestation_line": "version-through-latin"}
    if r in NOTES:
        u["notes"] = NOTES[r]
    lines.append(u)
doc = {
    "schemaVersion": 2, "bookSlug": "berossus-woh", "chapter": 4,
    "composition": "Polyhistor's list of the ten kings before the flood (Berossus F 3b), from the Armenian Eusebius",
    "title": "The ten kings before the flood (Armenian Eusebius)",
    "source": {
        "type": "latin-version-of-armenian",
        "translationOnly": True,
        "composition": "Eusebius, Chronicle I (Armenian version), quoting Alexander Polyhistor's excerpt of Berossus, book 2",
        "copyTextRule": ("Ruling D3: this list survives in no Greek manuscript; it is given as a labelled translation-only "
                         "section. The Armenian is not transcribed here; the English is made from the Latin of Mai & Zohrab "
                         "(1818), checked against Aucher (1818) and Petermann (in Schoene 1875) for names and figures. "
                         "Matenadaran 2679 (dated 981), an abridged Armenian compilation that opens with the ten kings, "
                         "would be the oldest witness to the list; it is not edited or online (open check O4)."),
        "method": "Latin transcribed from the page image of Müller FHG II p. 499 (archive.org fragmentahistori02mueluoft, leaf n550), checked against the OCR.",
        "witnesses": [{"id": "Arm", "description": W}],
        "collationAids": [
            "J. B. Aucher, Eusebii Pamphili Chronicon bipartitum (Venice 1818), Armenian with Latin — public domain (to collate)",
            "H. Petermann's Latin in A. Schoene, Eusebi Chronicorum libri duo I (Berlin 1875) — public domain (to collate from the images)",
            "J. Karst, Die Chronik aus dem Armenischen übersetzt (GCS 20, 1911) — consulted only, not reproduced",
        ],
        "numbering": "BER-ARM-{§}.{s}, provisional (O5).",
        "license": "The ancient text and the 1818 Latin are public domain. This transcription: CC0 1.0.",
        "verificationStatus": "one reader from a clear printed page; collation with Aucher and Petermann open; O4 open.",
        "fetchedAt": "2026-12-15",
    },
    "segments": [{"id": "ch4", "label": "The ten kings before the flood (Armenian Eusebius)", "preceding_lacuna": None, "lines": lines}],
}
json.dump(doc, open(out, "w"), ensure_ascii=False, indent=1)
print(out, len(lines))
