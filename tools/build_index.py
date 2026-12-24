"""Build the portable index from reviewed labels and original PNGs. Requires Pillow and NumPy."""

import collections
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "skills/paper-figure/assets"


def measure(row):
    path = ROOT / row["file"]
    assert path.resolve().is_relative_to(ROOT) and path.is_file(), path
    with Image.open(path) as im:
        assert im.size == (row["width"], row["height"]), path
        im.thumbnail((700, 700))
        rgb = np.asarray(im.convert("RGB"), dtype=np.int32).reshape(-1, 3)
    # Ink coverage at thumbnail resolution. Include dark lines and saturated fills.
    spread = np.ptp(rgb, axis=1)
    ink = (rgb.mean(axis=1) < 213) | (spread > 38)
    # Group accent pixels into coarse RGB cells. Pick distinct, frequent hues.
    colors = rgb[(spread >= 29) & (rgb.mean(axis=1) > 48)]
    if len(colors) < 0.002 * len(rgb):
        colors = rgb[ink]
    code = (colors[:, 0] // 32) * 64 + (colors[:, 1] // 32) * 8 + colors[:, 2] // 32
    bins = np.bincount(code, minlength=512)
    palette = []
    for idx in np.argsort(-bins):
        if not bins[idx]:
            break
        col = np.rint(colors[code == idx].mean(axis=0)).astype(int)
        if all(np.linalg.norm(col - other) > 58 for other in palette):
            palette.append(col)
        if len(palette) == 4:
            break
    return dict(
        ink_fraction=round(float(ink.mean()), 4),
        palette=["#%02X%02X%02X" % tuple(c) for c in palette],
        sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
    )


def main():
    usage = json.loads((ASSETS / "usage.json").read_text(encoding="utf-8"))
    figures = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["figures"]
    labels = [
        json.loads(line)
        for line in Path(__file__)
        .with_name("annotations.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    by_id = {x["id"]: x for x in labels}
    if (
        len(by_id) != len(labels)
        or len(figures) != len(labels)
        or set(by_id) != {x["id"] for x in figures}
    ):
        raise ValueError("Expected exactly one reviewed annotation per catalog ID")
    rows = []
    with ThreadPoolExecutor(4) as pool:
        for x, metrics in zip(figures, pool.map(measure, figures)):
            entry = {
                k: x[k]
                for k in (
                    "id",
                    "file",
                    "pdf_page",
                    "domain",
                    "related_domains",
                    "title",
                    "topic",
                    "subtopic",
                    "width",
                    "height",
                    "paper_title",
                    "kind",
                )
                if k in x
            }
            entry.update(by_id[x["id"]], **metrics)
            entry["use_when"], entry["use_when_zh"] = usage[entry["layout"]]
            if (
                not entry["palette"]
                or not entry["visual_note"]
                or not entry["concepts"]
            ):
                raise ValueError(x["id"])
            rows.append(entry)
    (ASSETS / "visual-index.json").write_text(
        json.dumps(
            sorted(rows, key=lambda x: x["pdf_page"]), ensure_ascii=False, indent=1
        )
        + "\n",
        encoding="utf-8",
    )
    print(len(rows), collections.Counter(x["layout"] for x in rows))


if __name__ == "__main__":
    main()
