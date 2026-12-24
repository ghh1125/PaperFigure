# PaperFigure

**English** · [简体中文](README.zh-CN.md)

PaperFigure is a visual reference library for drawing model architectures and method diagrams in research papers. Use it to plan a layout, show how data moves between modules, or check whether a reader can follow a feedback loop.

[Browse the gallery](GALLERY.md) · [Download the full PDF (351 pages)](PaperFigure.pdf?raw=1) · [Visual index](VISUAL.md) · [Templates and checks](skills/paper-figure/references/workflow.md) · [Sources and copyright](#sources-and-copyright)

[![Six example diagrams showing parallel branches, training and inference, and multi-stage pipelines](previews/overview.jpg)](GALLERY.md)

## Browse by research area

Choose an area to open its figure index, then click a title to view the full-resolution PNG. In the full PDF, use the header to switch areas and the footer to open the source post. The indexes and PDF navigation are in Chinese. Figure IDs are the same across all formats.

| Area | Topics | Full PDF pages | Download | Editable template |
| --- | --- | ---: | --- | --- |
| [ML · Machine Learning](domains/ML/README.md) | Distillation, time series, recommender systems | 1–67 | [ML PDF](domains/ML/PaperFigure-ML.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/ML.svg) · [JSON](skills/paper-figure/assets/templates/ML.json) |
| [GNN · Graph Neural Networks](domains/GNN/README.md) | Node classification, graph clustering, temporal graphs | 68–95 | [GNN PDF](domains/GNN/PaperFigure-GNN.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/GNN.svg) · [JSON](skills/paper-figure/assets/templates/GNN.json) |
| [AI · Intelligent Systems & Scientific Applications](domains/AI/README.md) | Multimodal reasoning, search, scientific modeling | 96–117 | [AI PDF](domains/AI/PaperFigure-AI.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/AI.svg) · [JSON](skills/paper-figure/assets/templates/AI.json) |
| [Agent · AI Agents](domains/Agent/README.md) | Planning, tool use, memory, multi-agent collaboration | 118–175 | [Agent PDF](domains/Agent/PaperFigure-Agent.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/Agent.svg) · [JSON](skills/paper-figure/assets/templates/Agent.json) |
| [VLA · Vision-Language-Action Models](domains/VLA/README.md) | Robot policies, action generation and anticipation | 176–195 | [VLA PDF](domains/VLA/PaperFigure-VLA.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/VLA.svg) · [JSON](skills/paper-figure/assets/templates/VLA.json) |
| [CV · Computer Vision](domains/CV/README.md) | Video understanding, 3D scenes, detection, segmentation | 196–264 | [CV PDF](domains/CV/PaperFigure-CV.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/CV.svg) · [JSON](skills/paper-figure/assets/templates/CV.json) |
| [NLP · Natural Language Processing](domains/NLP/README.md) | Retrieval-augmented generation, reasoning, alignment | 265–351 | [NLP PDF](domains/NLP/PaperFigure-NLP.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/NLP.svg) · [JSON](skills/paper-figure/assets/templates/NLP.json) |

## Choose a layout

Start with the part of your method that is hardest to explain. Pick a reference with a similar structure, sketch your own inputs and outputs, then trace each arrow against your equations or pseudocode.

| What do you need to show? | What to look for |
| --- | --- |
| Two agents sharing memory | [WebWeaver · 170-04](figures/collections/170-04.png) places the memory bank between the planning and writing loops. Follow what each side reads or writes. |
| A module that appears several times | [26-01](figures/multimodal/26-01.png) shows the full network above and expands the repeated blocks below. Match each detail to its location in the network. |
| Feedback across iterations | [136-02](figures/leon/136-02.png) routes feedback above the main path. Check which state changes before the next round. |

## Search in English or Chinese

The [visual index](VISUAL.md) covers all 351 figures. Browse by field to see each layout, English keywords, a short design note in Chinese and sampled colors. For specific problems such as repeated blocks or feedback loops, see the [annotated examples](skills/paper-figure/references/patterns.md).

Run these commands from the repository root with Python 3.10 or later. Offline search combines keywords, bilingual synonyms and semantic similarity between figure descriptions. Search for an exact ID or use `--similar` to find related examples. Queries stay on your machine.

```bash
python3 skills/paper-figure/scripts/find_references.py --domain Agent "two agents sharing memory"
python3 skills/paper-figure/scripts/find_references.py --domain GNN "图聚类"
python3 skills/paper-figure/scripts/find_references.py --similar 170-04 --kind figure --limit 3
```

## Draw from a template

Preview an SVG in the table above. Copy its JSON and adapt the modules and arrows to your method. The command below checks the layout at an 85 mm column width, tries to fix clipping, overlaps and small type, and saves a revised copy. It writes an editable SVG when the checks pass.

```bash
cp skills/paper-figure/assets/templates/Agent.json draft.json
python3 skills/paper-figure/scripts/diagram.py draft.json --width-mm 85 --fix revision.json --report check.json --out revision.svg
```

With PyMuPDF installed, add `--pdf revision.pdf` to export a PDF. To check arrow directions and types, list the expected connections independently from the paper and pass `--expect method.json`. The [workflow](skills/paper-figure/references/workflow.md) shows the file format and how to review the rendered PDF.

## Draw with Codex

To install the [PaperFigure skill](skills/paper-figure/SKILL.md), send this request in Codex.

```text
Use $skill-installer to install https://github.com/ghh1125/PaperFigure/tree/main/skills/paper-figure
```

In a new chat, attach your methods section and try this prompt.

```text
$paper-figure Find two diagrams with a structure similar to my method.
Explain what to borrow from each, then draw my method and check the arrows
against the equations. Deliver an editable source file and a PDF.
```

## Sources and copyright

The figures and video frames come from Xiaohongshu posts shared by [爱科研的堂堂](https://www.xiaohongshu.com/user/profile/676018670000000018014725), [科研配图不秃头😏](https://www.xiaohongshu.com/user/profile/68805d57000000001e03a394), [莱昂的科研日记](https://www.xiaohongshu.com/user/profile/65d435f2000000000503320c), [xxxxx](https://www.xiaohongshu.com/user/profile/63101f8a000000001200f621), [麦旋风cw5](https://www.xiaohongshu.com/user/profile/6134d962000000001f03cd51), and [小林博士ai前沿分享](https://www.xiaohongshu.com/user/profile/693e0189000000000300d17b). The person who shared a figure may differ from its creator or copyright holder.

**Trace a figure.** Search the [catalog](catalog.json) for its ID, such as `29-01`. The `sources` field links to each recorded post. Where available, `paper_title` helps you locate the original paper. You can also browse the [source index](SOURCES.md) or [video timestamps](VIDEOS.md).

**Reuse.** Copyright remains with the respective rights holders. PaperFigure provides these materials for visual reference and grants no license to third-party content. Before reproducing, adapting, or redistributing a figure, check the original work’s license, obtain permission where required, and credit the original creators.

**Corrections and removal.** To correct a credit or request removal, [open an issue](https://github.com/ghh1125/PaperFigure/issues/new) with the figure ID or file path, a link to the original work, and the change you’re requesting.
