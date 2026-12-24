#!/usr/bin/env python3
"""Inspect final figure PDFs at print size; requires PyMuPDF. Use figure-only pages."""

import argparse
import itertools
import json
import sys
from pathlib import Path


def inspect(page, mm, min_pt, preview=None, expected=()):
    import pymupdf as fitz

    rect = page.rect
    scale = mm * 72 / 25.4 / rect.width
    findings = []

    def flag(code, where):
        findings.append(dict(code=code, element=where))

    texts = []
    for block in page.get_text(
        "dict", flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES
    )["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                label = span["text"].strip()
                if not label:
                    continue
                size = span["size"] * scale
                box = fitz.Rect(span["bbox"]) * page.rotation_matrix
                texts.append((box, label))
                if size < min_pt - 0.01:
                    flag("small-type", [label, round(size, 2)])
                if not rect.contains(box):
                    flag("text-clipped", label)
                if "\ufffd" in label:
                    flag("missing-glyph", label)
    if not texts:
        flag(
            "no-searchable-text",
            "Inspect labels in the original source or a rendering.",
        )
    for (a, s), (b, t) in itertools.combinations(texts, 2):
        if (a & b).get_area() > 0.18 * min(a.get_area(), b.get_area()):
            flag("possible-text-overlap", [s, t])
    joined = "".join("".join(s.split()) for _, s in texts)
    for s in expected:
        if "".join(s.split()) not in joined:
            flag("missing-label", s)
    factor = min(3000 / max(rect.width, rect.height), scale * 3)
    pix = page.get_pixmap(
        matrix=fitz.Matrix(factor, factor), colorspace=fitz.csGRAY, alpha=False
    )
    if preview:
        pix.save(str(preview))
    data = pix.samples
    w, h = pix.width, pix.height
    # One byte per pixel keeps the memory bound independent of ink coverage.
    mask = data.translate(bytes([1]) * 215 + bytes(41))
    count = mask.count(b"\x01")
    white = 1 - count / (w * h)
    if not count:
        flag("blank", "No visible marks")
    else:
        left, right = w, -1
        top = mask.find(b"\x01") // w
        bottom = mask.rfind(b"\x01") // w
        for row in range(top, bottom + 1):
            line = mask[row * w : (row + 1) * w]
            first = line.find(b"\x01")
            if first >= 0:
                left = min(left, first)
                right = max(right, line.rfind(b"\x01"))
        margins = [left / w, top / h, (w - 1 - right) / w, (h - 1 - bottom) / h]
        if min(margins) == 0:
            flag("possible-edge-clipping", "Ink touches the page boundary")
        if max(margins) > 0.22:
            flag("large-outer-margin", [round(t, 2) for t in margins])
    return dict(
        page=page.number + 1,
        print_width_mm=mm,
        labels=len(texts),
        light_fraction=round(white, 4),
        issues=findings,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--width-mm", type=float, default=85)
    p.add_argument("--min-pt", type=float, default=7)
    p.add_argument("--graph", type=Path, help="Check rendered text against node labels")
    p.add_argument("--previews", type=Path, help="Directory for grayscale PNGs")
    p.add_argument("--report", type=Path)
    args = p.parse_args()
    if not (0 < args.width_mm <= 2000 and 0 < args.min_pt < 100):
        p.error("Invalid width or type size")
    if args.report and args.report.resolve() in {
        f.resolve() for f in (args.file, args.graph) if f
    }:
        p.error("Report must be a new path separate from the inputs.")
    try:
        import pymupdf
    except ImportError:
        p.error("PDF checks require PyMuPDF. Graph and SVG checks work without it.")
    try:
        if args.previews:
            args.previews.mkdir(parents=True, exist_ok=True)
        labels = (
            [
                s
                for n in json.loads(args.graph.read_text(encoding="utf-8"))["nodes"]
                for s in n["label"].splitlines()
            ]
            if args.graph
            else []
        )
        with pymupdf.open(args.file) as doc:
            if labels and len(doc) != 1:
                p.error("Pass --graph for one figure page at a time.")
            report = [
                inspect(
                    pg,
                    args.width_mm,
                    args.min_pt,
                    args.previews / f"page-{pg.number + 1}.png"
                    if args.previews
                    else None,
                    labels,
                )
                for pg in doc
            ]
        data = json.dumps(report, ensure_ascii=False, indent=2)
        print(data)
        if args.report:
            args.report.write_text(data + "\n", encoding="utf-8")
        return int(any(x["issues"] for x in report))
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
