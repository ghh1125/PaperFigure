#!/usr/bin/env python3
"""Render an editable method graph and check the figure before submission."""

import argparse
import copy
import html
import itertools
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

from symbols import PALETTE, SYMBOLS, symbol

TEMPLATES = Path(__file__).resolve().parents[1] / "assets/templates"
STYLES = {
    "data": ("#354962", ""),
    "feedback": ("#A23D37", ""),
    "control": ("#724190", "9 6"),
    "supervision": ("#995108", "7 6"),
    "update": ("#006E69", "12 6"),
}


def text_width(s, size):
    # Conservative estimate for a sans serif font. Verify actual output at print size.
    def units(c):
        if unicodedata.east_asian_width(c) in "WF":
            return 1.0
        if c in "itljI f.,'":
            return 0.32
        if c in "MWmw@":
            return 0.88
        return 0.69 if c.isupper() else 0.56

    return sum(map(units, s)) * size


def minimum_size(g, mm, pt):
    return math.ceil(g["width"] * 25.4 * pt / (mm * 72))


def bounds(n):
    x, y, w, h = n["box"]
    return x, y, x + w, y + h


def overlaps(b, c, margin=0):
    return min(b[2], c[2]) + margin > max(b[0], c[0]) and min(
        b[3], c[3]
    ) + margin > max(b[1], c[1])


def port(node, side):
    m = re.fullmatch("([LTRB])([0-9]{1,2})?", side)
    if not m:
        raise ValueError(f"Invalid port {side}")
    x, y, w, h = node["box"]
    t = int(m[2] or 50) / 100
    if not 0.05 <= t <= 0.95:
        raise ValueError("Use ports between 5 and 95 percent")
    return {
        "L": (x, y + t * h),
        "R": (x + w, y + t * h),
        "T": (x + t * w, y),
        "B": (x + t * w, y + h),
    }[m[1]]


def hits(a, b, box):
    # Segment against axis-aligned rectangle via interval clipping.
    lo, hi = 0.0, 1.0
    for i in (0, 1):
        start, end = box[i], box[i + 2]
        delta = b[i] - a[i]
        if not delta:
            if not start < a[i] < end:
                return False
        else:
            u, v = (start - a[i]) / delta, (end - a[i]) / delta
            lo, hi = max(lo, min(u, v)), min(hi, max(u, v))
    return lo < hi


def cross(a, b, c, d):
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])

    return side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0


def signature(e):
    return (e["from"].split(":")[0], e["to"].split(":")[0], e.get("kind", "data"))


def routes(g, nodes):
    for e in g["edges"]:
        u, v, k = signature(e)
        if u in nodes and v in nodes and k in STYLES:
            a = port(nodes[u], e["from"].partition(":")[2] or "R")
            b = port(nodes[v], e["to"].partition(":")[2] or "L")
            yield e, [a] + [tuple(pt) for pt in e.get("via", [])] + [b]


def audit(g, mm=85, pt=7, expected=None):
    issues = []

    def flag(code, obj, hint):
        issues.append(dict(code=code, element=obj, action=hint))

    W, H = g["width"], g["height"]
    if not 0 < W < 1e5 or not 0 < H < 1e5 or mm <= 0 or pt <= 0:
        raise ValueError("Canvas and print dimensions must be positive.")
    nodes = {}
    min_size = minimum_size(g, mm, pt)
    if not g["nodes"]:
        flag("empty", "figure", "Draw a method first.")
    for n in g["nodes"]:
        idx = n["id"]
        if not re.fullmatch("[a-zA-Z][a-zA-Z0-9_-]*", idx) or idx in nodes:
            flag("node-id", idx, "Give every node a distinct XML-safe name.")
        nodes[idx] = n
        if n.get("tone", "ink") not in PALETTE or (
            n.get("symbol") and n["symbol"] not in SYMBOLS
        ):
            raise ValueError("Unknown tone or symbol on " + idx)
        x, y, r, b = bounds(n)
        if x < 3 or y < 3 or r > W - 3 or b > H - 3 or x >= r or y >= b:
            flag("clip", idx, "Bring this box inside the canvas.")
        size = n.get("font", g.get("font", 31))
        if size < min_size:
            flag("small-type", idx, f"Use at least {min_size} units for {mm:g} mm.")
        lines = n["label"].split("\n")
        if not n["label"].strip():
            flag("empty-label", idx, "Name the operation.")
        if (
            max(text_width(s, size) for s in lines) > r - x - 12
            or len(lines) * size * 1.15 + (77 if n.get("symbol") else 0) > b - y
            or (n.get("symbol") and r - x < 140)
        ):
            flag("overflow", idx, "Shorten or wrap the label or enlarge its box.")
    for a, b in itertools.combinations(nodes, 2):
        if overlaps(bounds(nodes[a]), bounds(nodes[b]), 5):
            flag("overlap", a + "/" + b, "Separate the two boxes.")
    triples = set()
    for e in g["edges"]:
        u, v, k = signature(e)
        name = u + "->" + v
        if u not in nodes or v not in nodes:
            flag("dangling", name, "Connect to existing node IDs.")
        if k not in STYLES:
            flag("kind", name, "Choose a supported edge type.")
        if (u, v, k) in triples:
            flag("duplicate", name, "Check whether the same arrow is repeated.")
        triples.add((u, v, k))
    if expected is not None:
        required = {tuple(t) for t in expected["edges"]}
        if any(len(t) != 3 for t in required):
            raise ValueError("Expect [from,to,kind] triples")
        for t in sorted(required - triples):
            flag(
                "missing-edge",
                list(t),
                "Check the missing direction against the method.",
            )
        for t in sorted(triples - required):
            flag("extra-edge", list(t), "Confirm this edge has a basis in the method.")
    for n in g["nodes"]:
        if n.get("role") != "note" and not any(n["id"] in t[:2] for t in triples):
            flag(
                "isolated", n["id"], "Connect this operation or mark its role as note."
            )
    segments = []
    for e, pts in routes(g, nodes):
        u, v, k = signature(e)
        tag = u + "->" + v
        if any(not (2 <= x <= W - 2 and 2 <= y <= H - 2) for x, y in pts):
            flag("edge-clip", tag, "Route bends inside the page.")
        if math.dist(pts[-2], pts[-1]) < 15:
            flag("short-arrow", tag, "Leave room for the arrowhead.")
        for a, b in zip(pts, pts[1:]):
            if a == b:
                flag("empty-segment", tag, "Remove repeated route points.")
            for idx, n in nodes.items():
                if hits(a, b, bounds(n)):
                    flag(
                        "occlusion",
                        tag + "/" + idx,
                        "Reroute around the box or change its port.",
                    )
            for other, c, d in segments:
                if cross(a, b, c, d):
                    flag(
                        "crossing",
                        tag + "/" + other,
                        "Separate the paths or move feedback to the perimeter.",
                    )
            segments.append((tag, a, b))
    return issues


def repair(g, mm, pt, expected):
    """Apply only geometric changes. Retain an edit only if it reduces violations."""
    result = copy.deepcopy(g)
    review = audit(result, mm, pt, expected)

    def consider(trial):
        nonlocal result, review
        new = audit(trial, mm, pt, expected)
        if len(new) < len(review) and {x["code"] for x in new} <= {
            x["code"] for x in review
        }:
            result, review = trial, new

    for i in range(len(g["nodes"])):
        t = copy.deepcopy(result)
        n = t["nodes"][i]
        x, y, w, h = n["box"]
        n["box"][:2] = [
            max(6, min(x, g["width"] - w - 6)),
            max(6, min(y, g["height"] - h - 6)),
        ]
        consider(t)
        t = copy.deepcopy(result)
        n = t["nodes"][i]
        n["font"] = max(minimum_size(g, mm, pt), n.get("font", g.get("font", 31)))
        consider(t)
        label = result["nodes"][i]["label"]
        if "\n" not in label:
            for j in sorted(
                [k for k, c in enumerate(label) if c == " "],
                key=lambda k: abs(k - len(label) / 2),
            ):
                t = copy.deepcopy(result)
                t["nodes"][i]["label"] = label[:j] + "\n" + label[j + 1 :]
                consider(t)
    for issue in review[:]:
        if issue["code"] != "overlap":
            continue
        a, b = issue["element"].split("/")
        for left, right in ((a, b), (b, a)):
            for axis in (0, 1):
                t = copy.deepcopy(result)
                boxes = {n["id"]: n["box"] for n in t["nodes"]}
                boxes[right][axis] = boxes[left][axis] + boxes[left][axis + 2] + 16
                consider(t)
    return result, review


def svg(g, mm):
    W, H = g["width"], g["height"]
    a = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{mm:g}mm" height="{mm * H / W:g}mm">',
        "<title>" + html.escape(g.get("title", "Method")) + "</title>",
        f'<rect width="{W}" height="{H}" fill="white"/>',
    ]
    nodes = {n["id"]: n for n in g["nodes"]}
    for i, (e, pts) in enumerate(routes(g, nodes)):
        u, v, k = signature(e)
        color, dash = STYLES[k]
        a.append(f'<g id="edge-{i}"><title>{u} to {v} ({k})</title>')
        x, y = pts[-1]
        p, q = pts[-2]
        theta = math.atan2(y - q, x - p)
        dx, dy = math.cos(theta), math.sin(theta)
        base = (x - 16 * dx, y - 16 * dy)
        points = " ".join(
            f"{i:g},{j:g}" for i, j in pts[:-1] + [(x - 11 * dx, y - 11 * dy)]
        )
        stroke = f' stroke-dasharray="{dash}"' if dash else ""
        a.append(
            f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"{stroke}/>'
        )
        a.append(
            f'<path d="M{x:g} {y:g} L{base[0] - 8 * dy:g} {base[1] + 8 * dx:g} L{base[0] + 8 * dy:g} {base[1] - 8 * dx:g} Z" fill="{color}"/></g>'
        )
    for n in g["nodes"]:
        x, y, w, h = n["box"]
        color, bg = PALETTE[n.get("tone", "ink")]
        size = n.get("font", g.get("font", 31))
        lines = n["label"].split("\n")
        a.append(f'<g id="{n["id"]}">')
        if n.get("role") != "note":
            a.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="15" fill="{bg}" stroke="{color}" stroke-width="2.6"/>'
            )
        gap = 0
        if n.get("symbol"):
            gap = 77
            start = y + (h - len(lines) * size * 1.15 - gap) / 2
            a.append(
                f'<g transform="translate({x + w / 2 - 66:g} {start:g})">'
                + symbol(n["symbol"], color)
                + "</g>"
            )
        ty = y + (h + gap) / 2 - (len(lines) - 1) * size * 0.575 + size * 0.34
        for j, label in enumerate(lines):
            a.append(
                f'<text x="{x + w / 2:g}" y="{ty + size * 1.15 * j:g}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="600" font-size="{size}" fill="{color}">{html.escape(label)}</text>'
            )
        a.append("</g>")
    return "\n".join(a + ["</svg>"]) + "\n"


def load(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", help="Template name (Agent, ML, ...) or a graph JSON file")
    p.add_argument("--width-mm", type=float, default=85)
    p.add_argument("--min-pt", type=float, default=7)
    p.add_argument(
        "--expect",
        type=Path,
        help="Independent list of [from,to,kind] edges from the method",
    )
    p.add_argument("--out", type=Path, help="Write editable SVG")
    p.add_argument("--pdf", type=Path, help="Export a vector PDF with PyMuPDF")
    p.add_argument(
        "--fix", type=Path, help="Save a repaired JSON copy and check it again"
    )
    p.add_argument("--report", type=Path)
    args = p.parse_args()
    options = {v.stem.lower(): v for v in TEMPLATES.glob("*.json")}
    source = options.get(args.source.lower(), Path(args.source))
    try:
        files = [
            f.resolve()
            for f in (source, args.expect, args.out, args.fix, args.report, args.pdf)
            if f
        ]
        if len(files) != len(set(files)):
            p.error("Use distinct paths for each input and output.")
        g = json.loads(load(source))
        expected = json.loads(load(args.expect)) if args.expect else None
        before = audit(g, args.width_mm, args.min_pt, expected)
        after = before
        if args.fix:
            g, after = repair(g, args.width_mm, args.min_pt, expected)
            args.fix.write_text(
                json.dumps(g, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )
        report = dict(
            title=g.get("title"),
            width_mm=args.width_mm,
            min_pt=args.min_pt,
            before=before,
            remaining=after,
            compared_to_method=expected is not None,
        )
        if args.report:
            args.report.write_text(
                json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        if not after and (args.out or args.pdf):
            markup = svg(g, args.width_mm)
            if args.out:
                args.out.write_text(markup, encoding="utf-8")
            if args.pdf:
                try:
                    import pymupdf
                except ImportError:
                    p.error(
                        "--pdf requires PyMuPDF. Use --out for standalone SVG export."
                    )
                with pymupdf.open(stream=markup.encode("utf-8"), filetype="svg") as doc:
                    args.pdf.write_bytes(doc.convert_to_pdf())
        print(f"{source.stem}: {len(before)} initial, {len(after)} remaining")
        for issue in after:
            print(issue["code"], issue["element"], issue["action"])
        if after:
            return 1
    except (
        RuntimeError,
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        OSError,
        AttributeError,
    ) as exc:
        p.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
