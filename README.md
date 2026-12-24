# PaperFigure

**English** · [简体中文](README.zh-CN.md)

PaperFigure is a visual reference library for drawing model architectures and method diagrams in research papers. Use it to plan a layout, show how data moves between modules, or check whether a reader can follow a feedback loop.

[Browse the gallery](GALLERY.md) · [Download the full PDF (351 pages)](PaperFigure.pdf?raw=1) · [Find a layout](skills/paper-figure/references/patterns.md)

[![Six example diagrams showing parallel branches, training and inference, and multi-stage pipelines](previews/overview.jpg)](GALLERY.md)

## Browse by research area

Choose an area to open its figure index, then click a title to view the full-resolution PNG. In the full PDF, use the header to switch areas and the footer to open the source post. The indexes and PDF navigation are in Chinese. Figure IDs are the same across all formats.

| Area | Topics | Full PDF pages | Download |
| --- | --- | ---: | --- |
| [ML · Machine Learning](domains/ML/README.md) | Distillation, time series, recommender systems | 1–67 | [ML PDF](domains/ML/PaperFigure-ML.pdf?raw=1) |
| [GNN · Graph Neural Networks](domains/GNN/README.md) | Node classification, graph clustering, temporal graphs | 68–95 | [GNN PDF](domains/GNN/PaperFigure-GNN.pdf?raw=1) |
| [AI · Intelligent Systems & Scientific Applications](domains/AI/README.md) | Multimodal reasoning, search, scientific modeling | 96–117 | [AI PDF](domains/AI/PaperFigure-AI.pdf?raw=1) |
| [Agent · AI Agents](domains/Agent/README.md) | Planning, tool use, memory, multi-agent collaboration | 118–175 | [Agent PDF](domains/Agent/PaperFigure-Agent.pdf?raw=1) |
| [VLA · Vision-Language-Action Models](domains/VLA/README.md) | Robot policies, action generation and anticipation | 176–195 | [VLA PDF](domains/VLA/PaperFigure-VLA.pdf?raw=1) |
| [CV · Computer Vision](domains/CV/README.md) | Video understanding, 3D scenes, detection, segmentation | 196–264 | [CV PDF](domains/CV/PaperFigure-CV.pdf?raw=1) |
| [NLP · Natural Language Processing](domains/NLP/README.md) | Retrieval-augmented generation, reasoning, alignment | 265–351 | [NLP PDF](domains/NLP/PaperFigure-NLP.pdf?raw=1) |

## Choose a layout

Start with the part of your method that is hardest to explain. Pick a reference with a similar structure, sketch your own inputs and outputs, then trace each arrow against your equations or pseudocode.

| What do you need to show? | What to look for |
| --- | --- |
| Two agents sharing memory | [WebWeaver · 170-04](figures/collections/170-04.png) places the memory bank between the planning and writing loops. Follow what each side reads or writes. |
| A module that appears several times | [26-01](figures/multimodal/26-01.png) shows the full network above and expands the repeated blocks below. Match each detail to its location in the network. |
| Feedback across iterations | [136-02](figures/leon/136-02.png) routes feedback above the main path. Check which state changes before the next round. |

## Search the collection

From the repository root, run either command with Python 3. Search by model name or figure ID to get the page number, local path, and GitHub link.

```bash
python3 skills/paper-figure/scripts/find_references.py --domain Agent WebWeaver
python3 skills/paper-figure/scripts/find_references.py 26-01 136-02
```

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

Use the [source index](SOURCES.md) to trace a figure to its original post and the [video frames](VIDEOS.md) to find timestamps. The [JSON catalog](catalog.json) maps figure IDs to files, topics, pages, and sources. Credit belongs to the original authors.
