#!/usr/bin/env python3
"""Package the CC0 Wheel of Heaven Translation Program books as HuggingFace datasets.

A book whose source text is openly licensed but not public domain (SBLGNT,
CC BY 4.0; OGL/Perseus, CC BY-SA 4.0) is labelled with that licence, with the
edition credited in the card and an `original_license` column.

For each `-woh` book, emits a HuggingFace-ready folder under scripts/dist-hf/<slug>/:
  <slug>.jsonl  — one row per verse: the aligned parallel corpus
  glossary.json — the per-book translation glossary
  README.md     — the dataset card (methodology, provenance, sign-off, CC0)

The parallel row joins the translation side (chapter-N.json: original `text`,
English `i18n.en`, `notes`, `glossaryRefs`) with the source apparatus
(source-*-N.json: transliteration, manuscript witnesses) by `refId`.

Stdlib only. Run from the data-library repo root:
    python scripts/build_translation_datasets.py
Then upload (see docs), e.g.:
    hf upload wheelofheaven/<slug> scripts/dist-hf/<slug> --repo-type=dataset
"""
import argparse
import glob
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = Path(__file__).resolve().parent / "dist-hf"
DIST_KG = Path(__file__).resolve().parent / "dist-kaggle"
WWW = "https://www.wheelofheaven.world"

# CC0 -woh books HELD from publication pending a rights/sensitivity review —
# these translate the scriptures of living religious movements. Do not publish
# without an explicit rights decision. (The Raëlian canon is already excluded by
# the versionLicense != CC0-1.0 gate.)
# thanh-ngon-hiep-tuyen-woh released 2026-11-30 (founder ruling): its source
# text now rests on the public-domain 1928 Tây Ninh print (BnF 8-INDOCH-808).
HELD = {"hidden-words-woh", "oomoto-shinyu-woh"}

# Books once held for a rights decision on their reconstructed source layer
# (Atrahasis, Adapa, Baal Cycle, Gilgamesh). Founder ruling 2026-11-25:
# publish under CC0 — the transliterations are the project's own
# best-effort reconstructions, with the critical editions cited as
# references. Add a slug here to hold a book again.
RIGHTS_REVIEW = set()

# Books in the repository but not yet released: the founder requires a
# specialist review before they go stable and ship a dataset.
PENDING_REVIEW = set()  # song-of-emergence-woh released Provisional 2026-12-14


def has_cc0_part(meta):
    """True for a CC0 book, and for one that is CC0 except its `heldChapters`,
    which rows_for() leaves out of every bundle."""
    lic = meta.get("versionLicense") or ""
    return lic == "CC0-1.0" or (lic.startswith("CC0-1.0 AND ") and bool(meta.get("heldChapters")))


def discover_books():
    """Every *-woh book with versionLicense == CC0-1.0, minus HELD, sorted."""
    out = []
    for d in sorted(ROOT.glob("*-woh")):
        if not d.is_dir() or d.name in HELD or d.name in RIGHTS_REVIEW or d.name in PENDING_REVIEW:
            continue
        m = d / "_meta.json"
        try:
            if m.exists() and has_cc0_part(json.load(open(m, encoding="utf-8"))):
                out.append(d.name)
        except Exception:
            continue
    return out

# ISO-639 code -> human name (for the card).
# Books whose original column holds two languages: the name used on the cards.
MIXED_ORIG_NAME = {"book-of-enoch-woh": "Ancient Greek and Ge'ez"}
LANG_NAME = {"he": "Hebrew", "arc": "Aramaic", "grc": "Ancient Greek",
             "akk": "Akkadian", "hit": "Hittite", "sux": "Sumerian", "ar": "Arabic", "arb": "Arabic",
             "fa": "Persian", "gez": "Geʿez", "cop": "Coptic", "uga": "Ugaritic",
             "ave": "Avestan", "ja": "Japanese", "vi": "Vietnamese",
             "lzh": "Classical Chinese", "lat": "Latin", "pka": "Ardhamāgadhī Prakrit", "pli": "Pāli", "sa": "Vedic Sanskrit",
             "egy": "Egyptian"}

# Catalog tradition per book: the card's subject tag says "biblical-studies"
# only for biblical and related traditions, "religious-studies" otherwise.
BIBLICAL_TRADITIONS = {"hebrew-bible", "christian", "gnostic", "apocrypha", "judaic"}
try:
    TRADITION = {b["slug"]: b.get("tradition") for b in
                 json.load(open(ROOT / "catalog.json", encoding="utf-8"))["books"]}
except (OSError, ValueError, KeyError):
    TRADITION = {}


def ascii_tag(name):
    import unicodedata
    folded = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return folded.lower().replace(" ", "-")


def subject_tag(slug):
    return "biblical-studies" if TRADITION.get(slug) in BIBLICAL_TRADITIONS else "religious-studies"


# Source editions that are openly licensed but NOT public domain. When a book's
# source text comes from one, the `original` column carries that licence, so the
# bundle as a whole cannot be CC0: the dataset is labelled with the source
# licence and the card credits the edition. Detected from the source/chapter
# files' licence strings; the first matching entry wins.
#
# `withhold` marks an edition with no open licence at all (ETCSL: (c) Oxford,
# academic-use terms). Relabelling cannot help, so its text stays out of the
# bundle: `original` and `transliteration` are blank and the rest stays CC0.
SOURCE_LICENSES = [
    {"match": ("ETCSL",), "withhold": True, "spdx": "cc0-1.0", "kaggle": "CC0-1.0",
     "name": "ETCSL terms", "url": "https://etcsl.orinst.ox.ac.uk/",
     "credit": "The Electronic Text Corpus of Sumerian Literature (ETCSL), "
               "© The ETCSL Project, University of Oxford, https://etcsl.orinst.ox.ac.uk/"},
    {"match": ("SBLGNT", "CC BY 4.0"), "spdx": "cc-by-4.0",
     # Kaggle rejects its own documented id "CC-BY-4.0" on metadata update;
     # the display name is what it stores and accepts.
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "SBL Greek New Testament (SBLGNT), ed. Michael W. Holmes. "
               "© 2010 Society of Biblical Literature and Logos Bible Software. "
               "Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). "
               "Source: https://github.com/LogosBible/SBLGNT"},
    {"match": ("Coptic Scriptorium", "CC BY 4.0"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Gospel of Thomas, Sahidic Coptic text of Nag Hammadi Codex II,2, ed. Paul C. Dilley, "
               "in the Coptic Scriptorium corpus (thomas-gospel). Licensed under CC BY 4.0 "
               "(https://creativecommons.org/licenses/by/4.0/). Source: https://copticscriptorium.org/"},
    # The Sun-god, the Cow and the Fisherman (CTH 363): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 363"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 363.1–363.2). "
               "Changes made: markup converted to the house notation."},
    # Appu and His Two Sons (CTH 360): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 360"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 360.1–360.4). "
               "Changes made: markup converted to the house notation."},
    # Elkunirsha and Ashertu (CTH 342): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 342"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 342.1.1–342.2.5). "
               "Changes made: markup converted to the house notation."},
    # Song of Silver (CTH 364): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 364"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 364.1–.6). "
               "Changes made: markup converted to the house notation."},
    # Song of Hedammu (CTH 348.I): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 348.I"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 348.I). "
               "Changes made: markup converted to the house notation."},
    # Telipinu (CTH 324.1-.4, .7, .8): same source, its own composition numbers in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 324.1"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 324.1–.4, .7, .8). "
               "Changes made: markup converted to the house notation."},
    # Illuyanka (CTH 321): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 321"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 321). "
               "Changes made: markup converted to the house notation."},
    # Song of Ullikummi (CTH 345): same source, its own composition number in the credit.
    {"match": ("TLHdig", "CC BY 4.0", "CTH 345"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 345). "
               "Changes made: markup converted to the house notation."},
    {"match": ("TLHdig", "CC BY 4.0"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "credit": "Transliteration and cuneiform reading aid from TLHdig Beta 0.4: G. Müller, D. Prechel, "
               "E. Rieken, D. Schwemer (2026), Thesaurus Linguarum Hethaeorum digitalis, Zenodo, "
               "doi:10.5281/zenodo.24373727, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); "
               "text from E. Rieken et al., Mythen der Hethiter (hethiter.net, CTH 344). "
               "Changes made: markup converted to the house notation."},
    # DCLP papyrus texts are CC BY 3.0; the bundle carries them under CC BY 4.0
    # (BY 3.0 allows that with the attribution kept), so one known licence id
    # serves both hubs.
    {"match": ("Digital Corpus of Literary Papyri", "CC BY 3.0"), "spdx": "cc-by-4.0",
     "kaggle": "Attribution 4.0 International (CC BY 4.0)",
     "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/",
     "terms": "this attribution",
     "why": "the `original` column includes papyrus readings taken from DCLP texts (CC BY 3.0)",
     "provenance": "the project's own transcription of Paris, BnF grec 2771 (10th c.) from the Gallica images (CC0), with papyrus readings from the Digital Corpus of Literary Papyri (CC BY 3.0) and the Oxford P.Oxy. images",
     "credit": "Papyrus readings from the Digital Corpus of Literary Papyri (DCLP), "
               "© Digital Corpus of Literary Papyri and LDAB (Trismegistos), licensed under "
               "CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/): P.Berol. 21107 "
               "(DCLP 60068) and P.Genav. inv. 94 + P.Berol. 7784 (DCLP 60155). "
               "Source: https://github.com/papyri/idp.data"},
    {"match": ("CC BY-SA 4.0",), "spdx": "cc-by-sa-4.0", "kaggle": "CC-BY-SA-4.0",
     "name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/",
     "terms": "this attribution, and adaptations of it must be shared under the same licence",
     "credit": None},  # credit taken from the source file's own edition/licence text
]


# A book whose original-language layer was withdrawn (`originalWithdrawn` in
# _meta.json): the text, transliteration and witness columns stay blank and the
# card says why, from `sourceIntegrityNote`.
WITHDRAWN = {"withhold": True, "withdrawn": True, "spdx": "cc0-1.0", "kaggle": "CC0-1.0",
             "name": "layer withdrawn", "url": "", "credit": ""}


def source_text_license(book_dir, meta=None):
    """The licence of the source text in the `original` column, or None when it
    is public domain / CC0. Returns a SOURCE_LICENSES entry with `credit` filled."""
    if (meta or {}).get("originalWithdrawn"):
        return dict(WITHDRAWN)
    texts = []
    for f in glob.glob(str(book_dir / "source-*.json")):
        try:
            src = json.load(open(f, encoding="utf-8")).get("source")
        except Exception:
            continue
        if isinstance(src, dict):
            texts.append((src.get("license") or "", src.get("edition") or ""))
    for f in glob.glob(str(book_dir / "chapter-*.json")):
        try:
            t = json.load(open(f, encoding="utf-8")).get("translation") or {}
        except Exception:
            continue
        texts.append((t.get("sourceLicense") or "", ""))
    for lic in SOURCE_LICENSES:
        for text, edition in texts:
            if all(m in text for m in lic["match"]):
                out = dict(lic)
                if not out["credit"]:
                    out["credit"] = ((meta or {}).get("sourceCitation")
                                     or "; ".join(x for x in (edition, text) if x))
                return out
    return None


def load_source_map(book_dir):
    """refId -> {transliteration, text_lang, witness_primary, witness_secondary}
    built from every source-*.json in the book (naming varies: source-N.json,
    source-he-N.json, source-grc-N.json)."""
    m = {}
    for f in glob.glob(str(book_dir / "source-*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        units = list(d.get("verses") or d.get("paragraphs") or d.get("ayahs") or [])
        # Mesopotamian source files nest their lines under segments / tablets.
        for grp in (d.get("segments") or []) + (d.get("tablets") or []):
            units.extend(grp.get("lines") or [])
        for seg in units:
            rid = seg.get("refId")
            if not rid:
                continue
            m[rid] = {
                "transliteration": seg.get("translit") or "",
                "source_lang": seg.get("text_lang") or "",
                "witness_primary": seg.get("witness_primary") or "",
                "witness_secondary": seg.get("witness_secondary") or "",
            }
    return m


def load_reference(book_slug):
    """The aligned public-domain reference translation that sits beside a `-woh`
    book (the bare sibling directory, e.g. `genesis` next to `genesis-woh`).

    Returns (ref_map, version, license, status) where ref_map maps
    (chapter, verse) -> reference English, and status is one of:
      "ok"                 — a public-domain English reference was loaded
      "none"               — no sibling reference directory / metadata
      "unverified-license" — a reference exists but its licence isn't PD/CC0
      "non-english"        — a reference exists but carries no English text
                             (e.g. an Arabic-only source edition like the Quran)
    ref_map is non-empty only when status == "ok". We never attach a reference
    whose licence we can't vouch for — the corpus stays honestly licensed.
    """
    if not book_slug.endswith("-woh"):
        return {}, "", "", "none"
    ref_dir = ROOT / book_slug[:-4]
    mp = ref_dir / "_meta.json"
    if not ref_dir.is_dir() or not mp.exists():
        return {}, "", "", "none"
    try:
        rm = json.load(open(mp, encoding="utf-8"))
    except Exception:
        return {}, "", "", "none"
    ver = (rm.get("versionTitles") or {}).get("en") or ""
    lic = rm.get("versionLicense") or ""
    prim = rm.get("primaryLang") or ""
    ref_map = {}
    for cf in sorted(glob.glob(str(ref_dir / "chapter-*.json"))
                     + glob.glob(str(ref_dir / "tablet-*.json")),
                     key=lambda p: int(re.search(r"-(\d+)\.json", p).group(1))):
        try:
            ch = json.load(open(cf, encoding="utf-8"))
        except Exception:
            continue
        cn = ch.get("n")
        for p in ch.get("paragraphs") or ch.get("lines") or []:
            # English lives in `text` for an English edition, else in i18n.en.
            eng = (p.get("text") or "") if prim == "en" else ((p.get("i18n") or {}).get("en") or "")
            if eng.strip():
                ref_map[(cn, p.get("n"))] = eng.strip()
    # Accuracy of the status matters: report "no English available" before a
    # licence complaint, so an Arabic-only source edition (the Quran) isn't
    # mislabelled as merely needing a licence tag.
    if not ref_map:
        return {}, ver, lic, "non-english"
    if lic.strip().lower() not in ("public domain", "cc0-1.0", "cc0"):
        # An English reference exists but we can't vouch for its licence — never assert it.
        return {}, ver, lic, "unverified-license"
    return ref_map, ver, lic, "ok"


COMPOSITE_BOOKS = {"atrahasis-woh", "gilgamesh-woh", "baal-cycle-woh", "enuma-elish-woh"}
FRAGMENT_BOOKS = set()
# One damaged tablet per chapter, never merged; restorations stand in brackets.
DAMAGED_TABLET_BOOKS = {"adapa-woh"}
# Source layer failed verification against the edition it cites (2026-11-26);
# every original line counts as reconstruction until re-sourced. See the
# book's _meta.sourceIntegrityNote. Empty since 1 Enoch was re-sourced (2026-12-25).
UNVERIFIED_BOOKS = set()


def attestation(slug, lang, witness, original):
    """How the `original` of a row is attested (documented on the card)."""
    if not original:
        return ""
    if slug in COMPOSITE_BOOKS:
        return "composite-reconstruction"
    if slug in UNVERIFIED_BOOKS:
        return "reconstruction"
    if slug in DAMAGED_TABLET_BOOKS:
        return "fragment-with-reconstruction"
    if slug in FRAGMENT_BOOKS and lang in ("he", "arc"):
        w = (witness or "").lower()
        if re.search(r"not preserved|reconstruct|retrovers", w):
            return "reconstruction"
        return "fragment-with-reconstruction"
    if re.search(r"latin of|armenian version", (witness or "").lower()):
        return "version-in-translation"
    return "complete-witness"


def rows_for(book_dir, meta, ref=None, orig_lic="", withhold=False):
    src = load_source_map(book_dir)
    ref_map, ref_ver, ref_lic = ref or ({}, "", "")
    orig_lang = meta.get("originalLang") or meta.get("primaryLang") or ""
    if meta.get("originalWithdrawn"):
        src, orig_lang = {}, ""
    rows = []
    chapters = sorted(glob.glob(str(book_dir / "chapter-*.json"))
                      + glob.glob(str(book_dir / "tablet-*.json")),
                      key=lambda p: int(re.search(r"-(\d+)\.json", p).group(1)))
    for cf in chapters:
        ch = json.load(open(cf, encoding="utf-8"))
        cn = ch.get("n")
        if cn in (meta.get("heldChapters") or []):
            continue
        # verse books use `paragraphs`; line-based poems (e.g. theogony-woh)
        # use `lines`; fragmentary tablets nest their lines under `segments`
        # (Atrahasis, Baal Cycle, Adapa, Flood Story) or `tablets` (Gilgamesh).
        units = list(ch.get("paragraphs") or ch.get("lines") or [])
        for grp in (ch.get("segments") or []) + (ch.get("tablets") or []):
            units.extend(grp.get("lines") or [])
        for p in units:
            rid = p.get("refId")
            s = src.get(rid, {})
            notes = p.get("notes") or {}
            commentary = notes.get("official") if isinstance(notes, dict) else ""
            ref_text = ref_map.get((cn, p.get("n")), "")
            rows.append({
                "ref": rid,
                "chapter": cn,
                "verse": str(p.get("n")) if p.get("n") is not None else "",
                "original": "" if withhold else (p.get("text") or p.get("he") or ""),
                "original_license": orig_lic,
                "original_lang": p.get("text_lang") or s.get("source_lang") or orig_lang,
                "original_attestation": "" if withhold else attestation(
                    book_dir.name, p.get("text_lang") or s.get("source_lang") or orig_lang,
                    s.get("witness_primary", ""),
                    p.get("text") or p.get("he") or p.get("translit") or p.get("cuneiform") or ""),
                "transliteration": "" if withhold else (p.get("translit") or s.get("transliteration") or ""),
                # Unicode cuneiform back-rendered from the transliteration
                # (OGSL sign list), not an attested tablet reading.
                "cuneiform": "" if withhold else (p.get("cuneiform") or ""),
                "cuneiform_confidence": "" if withhold else (p.get("cuneiform_confidence") or ""),
                # Unicode hieroglyphs from the recorded Gardiner codes; dropped
                # below for books that have none.
                "hieroglyphs": "" if withhold else (p.get("hieroglyphs") or ""),
                "english": (p.get("i18n") or {}).get("en") or "",
                "reference_english": ref_text,
                "reference_version": ref_ver if ref_text else "",
                "reference_license": ref_lic if ref_text else "",
                "commentary": commentary or "",
                "glossary_refs": p.get("glossaryRefs") or [],
                "witness_primary": p.get("witness_label") or s.get("witness_primary", ""),
                "witness_secondary": s.get("witness_secondary", ""),
                # Oldest-witness books (quran-woh): the manuscript text as written,
                # beside the vocalised reading in `original`.
                "manuscript_rasm": "" if withhold else (p.get("rasm") or ""),
            })
    if not any(r["hieroglyphs"] for r in rows):
        for r in rows:
            del r["hieroglyphs"]
    return rows


def has_hieroglyphs(book_dir):
    return any('"hieroglyphs"' in f.read_text(encoding="utf-8") for f in book_dir.glob("chapter-*.json"))


def clean_desc(d):
    """Strip internal batch codenames ('Ship A/B') from a public description."""
    reps = [
        (r"OUTSIDE Ship [A-Z] scope", "outside the scope of this edition"),
        (r"Ship [A-Z] scope:\s*", "Scope: "),
        (r"Ship [A-Z] covers", "This edition covers"),
        (r"follows as a separate ship", "is a separate edition"),
        (r"as a separate ship", "as a separate edition"),
        (r"\bShip [A-Z]\b", "this edition"),
    ]
    for pat, rep in reps:
        d = re.sub(pat, rep, d)
    return d


def glossary_terms(gloss):
    if isinstance(gloss, dict):
        return gloss.get("terms") or gloss.get("entries") or []
    return gloss or []


def review_status(book_dir, meta):
    """An honest one-line review status for the card (never overclaims sign-off)."""
    # Per-chapter sign-off outranks a book-level status that predates it.
    if meta.get("reviewStatusNote"):
        return meta["reviewStatusNote"]
    chs = []
    for f in glob.glob(str(book_dir / "chapter-*.json")):
        try:
            chs.append(json.load(open(f, encoding="utf-8")).get("translation") or {})
        except Exception:
            continue
    if chs and all(t.get("status") == "stable" and t.get("reviewer") for t in chs):
        last = max((t.get("reviewedAt") or "")[:10] for t in chs)
        n = len(chs)
        return (f"{'all ' + str(n) + ' chapters' if n > 1 else 'the chapter'} approved by editor and "
                f"reviewer and human-signed-off (latest sign-off {last})"
                + (f"; verification tier: **{meta['verificationTier']}**"
                   + (f" ({meta['verificationNote']})" if meta.get("verificationNote") else "")
                   if meta.get("verificationTier") else ""))
    vs = meta.get("verificationStatus") or ""
    if vs.startswith("human-signed-off"):
        return f"editor + reviewer approved, human-signed-off ({vs.split('human-signed-off-')[-1]})"
    if "pending-verification" in vs:
        return ("best-effort manuscript reconstruction, **pending verification** — "
                "not yet through editor/reviewer sign-off")
    if list(book_dir.glob("*signoff-package*")) or list(book_dir.glob("*editor-report*")):
        return "editor + reviewer reviewed per chapter (sign-off packages on file)"
    return "**draft** — machine translation + glossary applied, not yet editor/reviewer signed off"


def card(slug, meta, n_rows, n_gloss, review, ref_ver="", ref_lic="", ref_status="none", n_ref=0,
         src_lic=None, row_langs=()):
    titles = meta.get("titles") or {}
    en_title = titles.get("en") or slug
    orig_lang = meta.get("originalLang") or meta.get("primaryLang") or ""
    orig_name = MIXED_ORIG_NAME.get(slug) or LANG_NAME.get(orig_lang, orig_lang or "the source language")
    desc = clean_desc((meta.get("descriptions") or {}).get("en") or "")
    provenance = meta.get("sourceCitation") or meta.get("versionSource") or ""
    withheld = bool(src_lic and src_lic.get("withhold"))
    if src_lic and not withheld:
        provenance = src_lic.get("provenance") or f"{orig_name} text: {src_lic['credit']}"
    langs = "\n".join(f"- {c}" for c in dict.fromkeys(["en"] + ([] if withheld else [orig_lang, *row_langs])) if c)
    pretty = f"{en_title} — Wheel of Heaven Translation"
    has_ref = ref_status == "ok" and n_ref
    front = (
        "---\n"
        f"license: {src_lic['spdx'] if src_lic else 'cc0-1.0'}\n"
        f"pretty_name: \"{pretty}\"\n"
        "language:\n" + langs + "\n"
        "task_categories:\n- translation\n"
        "tags:\n- translation\n" + ("" if withheld else "- parallel-corpus\n") + "- religious-text\n"
        f"- {ascii_tag(LANG_NAME.get(orig_lang, orig_name))}\n- {subject_tag(slug)}\n- digital-humanities\n"
        + ("- public-domain\n" if has_ref and (not src_lic or withheld) else "")
        + "---\n\n"
    )
    if has_ref:
        cov = (f"all {n_rows} verses" if n_ref >= n_rows
               else f"{n_ref} of {n_rows} verses ({round(100 * n_ref / n_rows)}%); "
                    "the remaining verses differ in versification between the editions and are left blank")
        ref_section = (
            "## Reference translation\n\n"
            f"This edition bundles an aligned **reference translation** — *{ref_ver}* "
            f"({ref_lic}) — in the `reference_english` column, joined to the source verse-by-verse "
            f"and covering {cov}. It is the neutral control the Wheel of Heaven rendering can be read "
            "against: where `english` and `reference_english` diverge, the glossary and commentary "
            "explain why (e.g. *Elohim* kept as a plural, *taninim* as great dragons, *ruach* as "
            "breath rather than Spirit).\n\n"
        )
    else:
        ref_section = (
            "## Reference translation\n\n"
            "**No aligned public-domain English reference translation is bundled for this text.** "
            "The `reference_english` column is present but empty, so the schema is identical across the "
            "whole collection; a public-domain reference may be added in a later revision.\n\n"
        )
    intro = (
        f"The Wheel of Heaven English translation of **{en_title}**, verse by verse, with "
        f"per-verse translator commentary and a translation glossary. The {orig_name} text is "
        f"not included; see "
        + ("the source-layer note" if (src_lic or {}).get("withdrawn") else "the licence section")
        + f" below. {desc}\n\n"
        if withheld else
        f"A verse-aligned parallel corpus of **{en_title}** — the {orig_name} source text "
        f"alongside the Wheel of Heaven English translation, with transliteration, "
        f"manuscript-witness attribution, per-verse translator commentary, an aligned "
        f"public-domain reference translation, and a translation glossary. {desc}\n\n"
    )
    body = (
        f"# {pretty}\n\n"
        + intro + (f"**Not included:** {meta['heldChaptersNote']}\n\n" if meta.get("heldChapters") else "") +
        "## Files\n\n"
        f"- **`{slug}.jsonl`** — {n_rows} rows, one per verse.\n"
        f"- **`glossary.json`** — the {n_gloss}-entry translation glossary (the lexical "
        "decisions that make this a *Wheel of Heaven* translation rather than a generic one).\n\n"
        "## Columns\n\n"
        + ("`original`, `transliteration` and `cuneiform` are empty in this dataset. " if withheld else "")
        + "`ref`, `chapter`, `verse`, `original` (source script), `original_license` (licence of "
        "the source text; empty where it is public domain), `original_lang`, "
        "`original_attestation` (`complete-witness`: a full manuscript tradition; "
        "`fragment-with-reconstruction`: a damaged tablet or scroll fragment whose gaps the editor filled; "
        "`reconstruction`: not preserved in this language, reconstructed; "
        "`composite-reconstruction`: a composite text assembled from several tablets with restorations; "
        "`version-in-translation`: the original is lost and the row gives an early translation of it, "
        "e.g. the Latin of the Armenian Eusebius), "
        "`transliteration`, `cuneiform` (Unicode cuneiform back-rendered from the transliteration "
        "with the OGSL sign list — a reading aid, not an attested tablet; cuneiform books only), "
        "`cuneiform_confidence` (`full` / `partial` / `low`), "
        + ("`hieroglyphs` (Unicode hieroglyphs from the recorded sign codes, without the scribe's stacking), "
           if has_hieroglyphs(ROOT / slug) else "")
        + "`english` (WoH translation), `reference_english` (aligned "
        "public-domain translation; empty where none is available), `reference_version`, "
        "`reference_license`, `commentary` (translator's note; populated only for verses the "
        "editor annotated), `glossary_refs`, `witness_primary`, `witness_secondary`, `manuscript_rasm` (oldest-witness books: the manuscript text as written; `original` is then the vocalised received reading).\n\n"
        + ref_section
        + "## Method & provenance\n\n"
        f"Produced under the Wheel of Heaven Translation Program (translator → editor → "
        f"reviewer → human sign-off).\n- **Review status:** {review}.\n\n"
        + (f"**Source:** {provenance}\n\n" if provenance else "")
        + (f"**Script and transliteration:** {meta['interlinearNote']}\n\n" if meta.get("interlinearNote") else "")
        + (f"**Source-layer warning:** {meta['sourceIntegrityNote']}\n\n" if meta.get("sourceIntegrityNote") else "")
        + "## License & citation\n\n"
        + ("" if (src_lic or {}).get("withdrawn") else
           f"**The {orig_name} text is not included.** It comes from {src_lic['credit']}, which is "
           "not openly licensed; read it there.\n\n" if withheld else "")
        + (f"**This dataset is licensed {src_lic['name']}** because "
           + (src_lic.get("why") or f"the `original` column reproduces a {src_lic['name']} edition") + f". Reuse of that column requires {src_lic['terms']}:\n\n"
           f"> {src_lic['credit']}\n\n"
           "The other columns carry no such condition. " if src_lic and not withheld else "")
        + "The Wheel of Heaven layer — source pointing, English translation, per-verse commentary, "
        "and glossary — is dedicated to the public domain under **CC0-1.0**. "
        + (f"The bundled `reference_english` column is *{ref_ver}*, itself in the **{ref_lic}** "
           "and carrying no additional restrictions. " if has_ref else "")
        + "Documentation and the reading edition: "
        f"[{WWW}/library/{slug}/]({WWW}/library/{slug}/).\n\n"
        "```\n"
        f"Wheel of Heaven Translation Program. {en_title} (Wheel of Heaven Translation). "
        f"Wheel of Heaven, {meta.get('publicationYear', 2026)}. "
        f"{'CC0-1.0 (translation); source text ' + src_lic['name'] if src_lic and not withheld else 'CC0-1.0'}. "
        f"{WWW}/library/{slug}/\n"
        "```\n"
    )
    return front + body


# ---- Kaggle mirror -------------------------------------------------------
# Kaggle is a second Google-Dataset-Search surface. Same data as the HF bundle,
# but Kaggle wants a `dataset-metadata.json` and has hard length limits: dataset
# titles 6–50 chars, subtitles 20–80 chars. `id` is `<owner>/<slug>` where owner
# is a Kaggle user OR an organization the authenticated user belongs to.

def _trim(s, hi):
    """Trim to <= hi chars on a word boundary."""
    if len(s) <= hi:
        return s
    cut = s[:hi]
    return cut[:cut.rfind(" ")] if " " in cut else cut


def kaggle_title(en_title):
    for t in (f"{en_title} — Wheel of Heaven Translation",
              f"{en_title} — WoH Translation",
              f"{en_title} (WoH Translation)",
              f"{en_title} (WoH)"):
        if len(t) <= 50:
            return t
    return _trim(f"{en_title} (WoH)", 50)


def kaggle_subtitle(orig_name):
    name = orig_name if orig_name and orig_name != "the source language" else "Source-text"
    sub = _trim(f"{name} + Wheel of Heaven English — verse-aligned parallel corpus", 80)
    return sub if len(sub) >= 20 else (sub + " — Wheel of Heaven")[:80]


def kaggle_desc(slug, en_title, orig_name, n_rows, n_gloss, ref_ver, ref_lic, ref_status, n_ref,
                src_lic=None, note=""):
    hier = "hieroglyphs, " if (ROOT / slug).is_dir() and has_hieroglyphs(ROOT / slug) else ""
    has_ref = ref_status == "ok" and n_ref
    withheld = bool(src_lic and src_lic.get("withhold"))
    if has_ref:
        cov = "all verses" if n_ref >= n_rows else f"{round(100 * n_ref / n_rows)}% of verses"
        ref_line = (f"An aligned public-domain reference translation (**{ref_ver}**, {ref_lic}) is "
                    f"included in the `reference_english` column ({cov}), so each Wheel of Heaven "
                    f"rendering can be read against a neutral control.")
    else:
        ref_line = ("No aligned public-domain English reference is bundled for this text; the "
                    "`reference_english` column is present but empty.")
    if withheld and src_lic.get("withdrawn"):
        return (
            f"The Wheel of Heaven English version of **{en_title}**, verse by verse, with translator "
            f"notes and a {n_gloss}-entry translation glossary.\n\n"
            f"**No original-language text is included.** {note}\n\n"
            f"**Rows:** {n_rows} (one per verse).\n\n"
            f"**License:** CC0-1.0. Reading edition: {WWW}/library/{slug}/\n"
        )
    if withheld:
        return (
            f"The Wheel of Heaven English translation of **{en_title}**, verse by verse, with per-verse "
            f"translator commentary and a {n_gloss}-entry translation glossary.\n\n"
            f"**The {orig_name} text is not included** (`original` and `transliteration` are empty). It "
            f"comes from {src_lic['credit']}, which is not openly licensed; read it there.\n\n"
            f"**Rows:** {n_rows} (one per verse).\n\n"
            f"**License:** CC0-1.0. Reading edition: {WWW}/library/{slug}/\n"
        )
    return (
        f"A verse-aligned parallel corpus of **{en_title}** — the {orig_name} source text alongside "
        f"the Wheel of Heaven English translation, with transliteration, manuscript-witness "
        f"attribution, per-verse translator commentary, and a {n_gloss}-entry translation glossary.\n\n"
        f"{ref_line}\n\n"
        f"**Rows:** {n_rows} (one per verse). **Columns:** ref, chapter, verse, original, "
        f"original_license, original_lang, original_attestation, transliteration, cuneiform, cuneiform_confidence, {hier}english (WoH), reference_english, reference_version, "
        f"reference_license, commentary, glossary_refs, witness_primary, witness_secondary, manuscript_rasm.\n\n"
        + (f"**License: {src_lic['name']}.** "
           + (src_lic["why"][0].upper() + src_lic["why"][1:] if src_lic.get("why")
              else f"The `original` column reproduces a {src_lic['name']} edition")
           + f"; reusing it requires {src_lic['terms']}: {src_lic['credit']}\n\n" if src_lic else "")
        + f"**{'Other columns' if src_lic else 'License'}:** the Wheel of Heaven layer (translation, "
        f"commentary, glossary) is CC0-1.0; any "
        f"bundled reference translation is public domain. Documented reading edition + citation "
        f"widget: {WWW}/library/{slug}/\n"
    )


def kaggle_meta(slug, meta, n_rows, n_gloss, ref_ver, ref_lic, ref_status, n_ref, owner, src_lic=None):
    titles = meta.get("titles") or {}
    en_title = titles.get("en") or slug
    orig_lang = meta.get("originalLang") or meta.get("primaryLang") or ""
    orig_name = MIXED_ORIG_NAME.get(slug) or LANG_NAME.get(orig_lang, orig_lang or "the source language")
    subtitle = kaggle_subtitle(orig_name)
    if src_lic and src_lic.get("withhold"):
        subtitle = "Wheel of Heaven English translation, verse by verse, with commentary"
    if not (20 <= len(subtitle) <= 80):
        sys.exit(f"{slug}: kaggle subtitle must be 20–80 chars, got {len(subtitle)}: {subtitle!r}")
    return {
        "title": kaggle_title(en_title),
        "id": f"{owner}/{slug}",
        "subtitle": subtitle,
        "description": (f"**Not included:** {meta['heldChaptersNote']}\n\n" if meta.get("heldChapters") else "") + kaggle_desc(slug, en_title, orig_name, n_rows, n_gloss,
                                   ref_ver, ref_lic, ref_status, n_ref, src_lic,
                                   meta.get("sourceIntegrityNote") or ""),
        "licenses": [{"name": src_lic["kaggle"] if src_lic else "CC0-1.0"}],
        # Kaggle uses a CONTROLLED tag vocabulary AND caps the number of
        # category-tags per dataset ("exceeded the max category limit" if too
        # many valid ones). These three are confirmed-valid and within the cap.
        "keywords": ["nlp", "translation", "text"],
        "resources": [
            {"path": f"{slug}.jsonl", "description": f"{en_title} — verse-aligned parallel corpus"},
            {"path": "glossary.json", "description": "Wheel of Heaven translation glossary"},
        ],
    }


def emit_kaggle(slug, meta, rows, gloss, n_gloss, ref_ver, ref_lic, ref_status, n_ref, owner, src_lic=None):
    out = DIST_KG / slug
    out.mkdir(parents=True, exist_ok=True)
    with open(out / f"{slug}.jsonl", "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(out / "glossary.json", "w", encoding="utf-8") as fh:
        json.dump(gloss, fh, ensure_ascii=False, indent=2)
    (out / "dataset-metadata.json").write_text(
        json.dumps(kaggle_meta(slug, meta, len(rows), n_gloss, ref_ver, ref_lic, ref_status, n_ref, owner, src_lic),
                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build(slug, kaggle_owner=None):
    bd = ROOT / slug
    meta = json.load(open(bd / "_meta.json", encoding="utf-8"))
    if not has_cc0_part(meta):
        sys.exit(f"{slug}: versionLicense is {meta.get('versionLicense')!r}, not CC0 — refusing to package.")
    ref_map, ref_ver, ref_lic, ref_status = load_reference(slug)
    src_lic = source_text_license(bd, meta)
    withhold = bool(src_lic and src_lic.get("withhold"))
    rows = rows_for(bd, meta, (ref_map, ref_ver, ref_lic),
                    src_lic["name"] if src_lic and not withhold else "", withhold)
    if not any(r["english"].strip() for r in rows):
        print(f"  · {slug}: SKIPPED — 0 translated verses (stub or source-only)")
        return 0
    gpath = bd / "_translation-glossary.json"
    gloss = json.load(open(gpath, encoding="utf-8")) if gpath.exists() else {}
    if isinstance(gloss, dict):
        gloss.pop("$schema", None)  # broken relative ref, meaningless off-repo
    n_gloss = len(glossary_terms(gloss))
    n_ref = sum(1 for r in rows if r["reference_english"].strip())

    out = DIST / slug
    out.mkdir(parents=True, exist_ok=True)
    with open(out / f"{slug}.jsonl", "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(out / "glossary.json", "w", encoding="utf-8") as fh:
        json.dump(gloss, fh, ensure_ascii=False, indent=2)
    (out / "README.md").write_text(
        card(slug, meta, len(rows), n_gloss, review_status(bd, meta),
             ref_ver, ref_lic, ref_status, n_ref, src_lic,
             sorted({r["original_lang"] for r in rows if r["original"]})), encoding="utf-8")
    if kaggle_owner:
        emit_kaggle(slug, meta, rows, gloss, n_gloss, ref_ver, ref_lic, ref_status, n_ref, kaggle_owner, src_lic)
    filled = sum(1 for r in rows if r["english"].strip())
    ref_note = (f", {n_ref} referenced ({ref_ver})" if n_ref
                else f", no reference [{ref_status}]")
    dest = "dist-hf + dist-kaggle" if kaggle_owner else "dist-hf"
    if src_lic:
        ref_note += (f", source text WITHHELD ({src_lic['name']})" if src_lic.get("withhold")
                     else f", source text {src_lic['name']}")
    print(f"  ✓ {slug}: {len(rows)} verses ({filled} with English), {n_gloss} glossary entries"
          f"{ref_note} → {dest}/{slug}/")
    return len(rows)


CORPUS = "woh-parallel-corpus"


def build_corpus(kaggle_owner=None):
    """One dataset over every packaged book: a config per book plus `all`."""
    books = sorted(d.name for d in DIST.iterdir() if d.is_dir() and d.name != CORPUS and (d / f"{d.name}.jsonl").exists())
    out = DIST / CORPUS
    shutil.rmtree(out, ignore_errors=True)
    (out / "data").mkdir(parents=True)
    table, langs, total, notices = [], set(), 0, []
    for slug in books:
        rows = [json.loads(l) for l in open(DIST / slug / f"{slug}.jsonl", encoding="utf-8")]
        with open(out / "data" / f"{slug}.jsonl", "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps({"book": slug, **r, "hieroglyphs": r.get("hieroglyphs", "")}, ensure_ascii=False) + "\n")
        meta = json.load(open(ROOT / slug / "_meta.json", encoding="utf-8"))
        bl = sorted({r["original_lang"] for r in rows if r["original"] or r["transliteration"]})
        langs.update(bl)
        lic = sorted({r["original_license"] for r in rows if r["original_license"]}) or ["public domain / CC0"]
        title = (meta.get("titles") or {}).get("en") or slug
        table.append(f"| [{title}](https://huggingface.co/datasets/wheelofheaven/{slug}) | `{slug}` | {len(rows)} | {', '.join(bl) or '—'} | {', '.join(lic)} |")
        total += len(rows)
        if meta.get("notice"):
            notices.append(f"**{title} (`{slug}`).** {meta['notice']}")
    configs = "configs:\n- config_name: all\n  data_files: data/*.jsonl\n  default: true\n" + "".join(
        f"- config_name: {s}\n  data_files: data/{s}.jsonl\n" for s in books)
    readme = (
        "---\nlicense: cc-by-sa-4.0\npretty_name: \"Wheel of Heaven Parallel Corpus\"\n"
        "language:\n" + "".join(f"- {c}" + "\n" for c in ["en", *sorted(langs)]) +
        "task_categories:\n- translation\ntags:\n- parallel-corpus\n- religious-text\n- ancient-languages\n"
        "- transliteration\n- cuneiform\nsize_categories:\n- 10K<n<100K\n" + configs + "---\n\n"
        "# Wheel of Heaven Parallel Corpus\n\n"
        f"**{total:,} verse-aligned rows across {len(books)} books**: ancient source texts (Hebrew, Aramaic, "
        "Greek, Geʿez, Coptic, Akkadian, Ugaritic, Avestan, Arabic and more) beside a new English "
        "translation made under the Wheel of Heaven Translation Program, with transliteration, Unicode "
        "cuneiform or hieroglyphs where relevant, manuscript witnesses, translator commentary and a public-domain reference "
        "translation where one is available.\n\n"
        "Load everything with `load_dataset(\"wheelofheaven/woh-parallel-corpus\")`, or one book with "
        "`load_dataset(\"wheelofheaven/woh-parallel-corpus\", \"genesis-woh\")`. Each book also has its own "
        "dataset (linked below) with its glossary and a book-specific card.\n\n"
        + ("## Known problems\n\n" + "\n\n".join(notices) + "\n\n" if notices else "") +
        "## Books\n\n| Book | Config | Rows | Original languages | Source-text licence |\n|---|---|---:|---|---|\n"
        + "\n".join(table) + "\n\n"
        "## Columns\n\n`book` plus the per-book schema: `ref`, `chapter`, `verse`, `original`, "
        "`original_license`, `original_lang`, `original_attestation` (`complete-witness`, "
        "`fragment-with-reconstruction`, `reconstruction`, `composite-reconstruction`, `version-in-translation`), `transliteration`, "
        "`cuneiform`, `cuneiform_confidence`, `hieroglyphs` (Egyptian books), `english`, `reference_english`, `reference_version`, "
        "`reference_license`, `commentary`, `glossary_refs`, `witness_primary`, `witness_secondary`, `manuscript_rasm`.\n\n"
        "Transliterations are partly machine-generated (each book card says which); cuneiform is "
        "back-rendered from the transliteration with the OGSL sign list, a reading aid rather than an "
        "attested tablet. Where a source edition is not openly licensed (ETCSL) the `original`, "
        "`transliteration` and `cuneiform` columns are empty.\n\n"
        "## Licence\n\nThe Wheel of Heaven layer (English translation, commentary, glossary references, "
        "transliteration we generated) is CC0. Some source texts are not: SBLGNT and the Coptic Scriptorium "
        "Gospel of Thomas are CC BY 4.0; Perseus/First1KGreek texts are CC BY-SA 4.0. Every row names its "
        "source licence in `original_license` (empty = public domain or CC0), so the collection as a whole "
        "is offered under **CC BY-SA 4.0**, and individual rows can be reused under their own, more "
        "permissive terms.\n\n"
        "## Citation\n\n```bibtex\n@misc{wheelofheaven_parallel_corpus,\n"
        "  title  = {Wheel of Heaven Parallel Corpus},\n  author = {{Wheel of Heaven}},\n"
        "  year   = {2026},\n  url    = {https://huggingface.co/datasets/wheelofheaven/woh-parallel-corpus},\n"
        "  note   = {Verse-aligned ancient source texts with new English translations}\n}\n```\n\n"
        f"Read the books at {WWW}/library/.\n")
    (out / "README.md").write_text(readme, encoding="utf-8")
    if kaggle_owner:
        kd = DIST_KG / CORPUS
        shutil.rmtree(kd, ignore_errors=True)
        kd.mkdir(parents=True)
        for f in (out / "data").iterdir():
            shutil.copy(f, kd / f.name)
        (kd / "dataset-metadata.json").write_text(json.dumps({
            "title": "Wheel of Heaven Parallel Corpus",
            "subtitle": f"{total:,} verse-aligned ancient source texts with English",
            "id": f"{kaggle_owner}/{CORPUS}",
            "licenses": [{"name": "CC-BY-SA-4.0"}],
            "description": readme.split("---\n", 2)[2],
        }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  ✓ {CORPUS}: {total} rows across {len(books)} books, languages {sorted(langs)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", metavar="SLUG")
    ap.add_argument("--kaggle-owner", metavar="OWNER",
                    help="also emit dist-kaggle/<slug>/ bundles owned by OWNER "
                         "(a Kaggle username or an organization slug you belong to)")
    args = ap.parse_args()
    books = [args.only] if args.only else discover_books()
    if not args.only:
        if DIST.exists():
            shutil.rmtree(DIST)
        if args.kaggle_owner and DIST_KG.exists():
            shutil.rmtree(DIST_KG)
    total = 0
    print(f"Packaging {len(books)} CC0 translation book(s) → {DIST.relative_to(ROOT)}/"
          + (f" + {DIST_KG.name}/ (owner: {args.kaggle_owner})" if args.kaggle_owner else "") + "\n")
    for b in books:
        total += build(b, args.kaggle_owner)
    if not args.only:
        build_corpus(args.kaggle_owner)
    print(f"\n{total} verses across {len(books)} books.")
    print("Upload (HF):     hf upload wheelofheaven/<slug> scripts/dist-hf/<slug> --repo-type=dataset")
    if args.kaggle_owner:
        print("Upload (Kaggle): kaggle datasets create -p scripts/dist-kaggle/<slug> --public   (per book)")


if __name__ == "__main__":
    main()
