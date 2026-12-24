"""Publish the reviewed visual cues as a browsable GitHub index."""

import json
from itertools import groupby
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = json.loads(
    (root / "skills/paper-figure/assets/visual-index.json").read_text(encoding="utf-8")
)
areas = list(dict.fromkeys(x["domain"] for x in rows))
lines = [
    "# Visual index · 按画法找图",
    "",
    " · ".join(f"[{area}](#{area.lower()})" for area in areas),
    "",
    "Open a figure ID for its PNG. Search this page for a mechanism such as `shared memory`, `graph clustering` or `cross attention`. The last column lists sampled colors, including colors from photos and captions.",
    "",
    "点击图号打开原图。按关键词查找模块组织和画法。配色取自图像像素，可能包含样本照片或字幕颜色。图中具体连接请以原图和原论文为准。",
    "",
    "[Search and draw / 找图与绘制](skills/paper-figure/references/workflow.md) · [Sources / 来源](SOURCES.md) · [Copyright / 版权](README.md#sources-and-copyright)",
    "",
    "## Layouts · 布局选择",
    "",
    "| Layout | When to use it | 适用场景 |",
    "| --- | --- | --- |",
]
for key in sorted(set(x["layout"] for x in rows)):
    example = next(x for x in rows if x["layout"] == key)
    lines.append(f"| {key} | {example['use_when']} | {example['use_when_zh']} |")
for area, items in groupby(rows, key=lambda r: r["domain"]):
    lines += [
        "",
        f"## {area}",
        "",
        "| ID | PDF | Layout | Concept | 画法 | Palette |",
        "| --- | ---: | --- | --- | --- | --- |",
    ]
    for x in items:
        palette = " ".join("`" + v + "`" for v in x["palette"])
        lines.append(
            f"| [{x['id']}]({x['file']}) | {x['pdf_page']} | {x['layout']} | {x['concepts']} | {x['visual_note']} | {palette} |"
        )
(root / "VISUAL.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
