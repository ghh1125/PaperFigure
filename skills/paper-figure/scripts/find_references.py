#!/usr/bin/env python3
"""Find candidate PaperFigure originals by ID, visual structure or topic."""

import argparse
import array
import base64
import json
import math
import re
import ssl
from collections import Counter
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from features import ASSETS, LAYOUTS, concepts, contains, features, fields, norm, tokens

WEB = "https://github.com/ghh1125/PaperFigure/blob/main/"
INDEX = "https://raw.githubusercontent.com/ghh1125/PaperFigure/main/catalog.json"


def load_catalog(args):
    if args.online:
        # Fetch only the public metadata. Manuscript text and queries stay local.
        context = ssl.create_default_context()
        # Some Python distributions on macOS ship without an OpenSSL CA bundle.
        system_ca = Path("/etc/ssl/cert.pem")
        if not context.get_ca_certs() and system_ca.is_file():
            context.load_verify_locations(cafile=str(system_ca))
        with urlopen(INDEX, timeout=15, context=context) as response:
            return json.load(response)["figures"], None
    path = args.catalog
    if path is None:
        for origin in (Path(__file__).resolve().parent, Path.cwd()):
            for root in (origin, *origin.parents):
                if (root / "catalog.json").is_file() and (
                    root / "GALLERY.md"
                ).is_file():
                    path = root / "catalog.json"
                    break
            if path is not None:
                break
    if path is None:
        return [], None
    path = path.expanduser().resolve()
    return json.loads(path.read_text(encoding="utf-8"))["figures"], path.parent


def unit(encoded):
    vec = array.array("b", base64.b64decode(encoded))
    length = math.sqrt(sum(x * x for x in vec)) or 1
    return [x / length for x in vec]


def search(rows, terms, domain="", layout="", similar=None, mode="hybrid", kind=None):
    """Rank literal evidence, bilingual concepts and latent vector neighbors."""
    query = " ".join(terms)
    terms = list(dict.fromkeys(query.split()))
    query_words = tokens(query)
    keys = query_words | concepts(query)
    exact = {s.lower() for s in terms if re.fullmatch(r"[vV]?\d+-\d+", s)}
    only_ids = bool(terms) and all(t.lower() in exact for t in terms)
    corpus = {x["id"]: features(x) for x in rows}
    df = Counter(k for doc in corpus.values() for k in doc)

    def idf(k):
        return 1 + math.log((1 + len(corpus)) / (1 + df[k]))

    index = {"figures": {}, "terms": {}}
    if mode == "hybrid" and (similar or (keys and not only_ids)):
        index = json.loads((ASSETS / "lsa.json").read_text(encoding="utf-8"))
    vectors = index["figures"]
    if similar and similar not in vectors:
        raise ValueError("Unknown reference ID: " + similar)
    qv = [unit(index["terms"][k]) for k in sorted(keys) if k in index["terms"]]
    if similar:
        qv.append(unit(vectors[similar]))
    qv = [sum(v) for v in zip(*qv)]
    size = math.sqrt(sum(t * t for t in qv)) or 1
    qv = [x / size for x in qv]
    results = []
    for row in rows:
        key = row["id"]
        if key == similar or (layout and row.get("layout") != layout):
            continue
        if kind and (key.startswith("V") != (kind == "frame")):
            continue
        primary = row["domain"].casefold()
        if (
            domain
            and domain != primary
            and domain not in map(str.casefold, row["related_domains"])
        ):
            continue
        match_id = key.casefold() in exact
        if only_ids and not match_id:
            continue
        doc = corpus[key]
        matches = sorted(keys.intersection(doc))
        literal = sum(
            idf(k) * doc[k] * (1.6 if k.startswith("@") else 1) for k in matches
        )
        # Prefer coverage of several distinct query words over a single rare
        # word counted twice through its bilingual alias. Cap this for long prose.
        coverage = len(query_words.intersection(doc))
        literal += 8 * min(3, max(0, coverage - 1))
        title, detail, _ = fields(row)
        for t in terms:
            text = norm(t)
            if len(text) < 2 or not tokens(text) or t.lower() in exact:
                continue
            if contains(norm(title), text):
                literal += 9
            elif contains(norm(detail), text):
                literal += 4
        if match_id:
            literal += 10000
        sim = 0
        if qv and key in vectors and mode == "hybrid":
            sim = sum(a * b for a, b in zip(qv, unit(vectors[key])))
        if similar and not terms and sim <= 0:
            continue
        if terms and not literal and sim < 0.48:
            continue
        score = literal + 12 * max(sim, 0)
        if domain and primary == domain:
            score *= 1.12
        results.append(
            dict(row, score=round(score, 3), matched=matches, similarity=round(sim, 3))
        )
    return sorted(
        results,
        key=lambda x: (
            -x["score"],
            bool(domain and x["domain"].casefold() != domain),
            x["pdf_page"],
        ),
    )


def resolve(args):
    portable = json.loads((ASSETS / "visual-index.json").read_text(encoding="utf-8"))
    rows, root = load_catalog(args)
    if root is None and not args.online:
        return portable, None
    extras = {(x["id"], x["file"]): x for x in portable}
    return [dict(extras.get((x["id"], x["file"]), {}), **x) for x in rows], root


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "terms",
        nargs="*",
        help="English or Chinese description, keywords, model name or figure ID",
    )
    p.add_argument(
        "--domain",
        type=str.casefold,
        default="",
        help="Primary or related field, e.g. GNN or Agent",
    )
    p.add_argument("--layout", choices=sorted(LAYOUTS))
    p.add_argument("--kind", choices=["figure", "frame"])
    p.add_argument("--similar", type=str.upper, help="Find neighbors by example ID")
    p.add_argument("--limit", type=int, default=6)
    p.add_argument("--json", action="store_true")
    p.add_argument("--mode", choices=["hybrid", "lexical"], default="hybrid")
    source = p.add_mutually_exclusive_group()
    source.add_argument(
        "--online", action="store_true", help="Refresh catalog metadata from GitHub"
    )
    source.add_argument("--catalog", type=Path)
    args = p.parse_args()
    if args.limit < 1 or not (
        args.terms or args.domain or args.layout or args.similar or args.kind
    ):
        p.error("Provide search terms or a filter, and a positive limit.")
    if args.mode == "lexical" and args.similar:
        p.error("--similar requires hybrid mode")
    try:
        rows, root = resolve(args)
        hits = search(
            rows,
            args.terms,
            args.domain,
            args.layout,
            args.similar,
            args.mode,
            args.kind,
        )[: args.limit]
        for x in hits:
            x["url"] = WEB + quote(x["file"])
            if root:
                path = (root / x["file"]).resolve()
                if root in path.parents and path.is_file():
                    x["local_path"] = str(path)
    except (OSError, KeyError, ValueError, TypeError) as e:
        p.error(f"Cannot load or search the catalog: {e}")
    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
        return
    if not hits:
        print(
            "No matches. Try fewer terms or remove a filter. 没有匹配的图，请减少关键词或放宽筛选。"
        )
    for x in hits:
        print(f"{x['id']} · {x['domain']} · 总册 p.{x['pdf_page']} · {x['title']}")
        if x.get("visual_note"):
            print(f"  {x['layout']} · {x['concepts']} · {x['visual_note']}")
            print("  " + x.get("use_when", ""))
            print(
                "  "
                + " ".join(x["palette"])
                + f" · {x['width']} × {x['height']} · ink {x['ink_fraction']:.0%}"
            )
        if x.get("local_path"):
            print("  " + x["local_path"])
        print("  " + x["url"])


if __name__ == "__main__":
    main()
