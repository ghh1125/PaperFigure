# Maintaining the visual index

Review each PNG alongside its catalog record. Use the stable figure ID to add one record to [annotations.jsonl](annotations.jsonl). Pick a primary layout from [usage.json](../skills/paper-figure/assets/usage.json), describe the mechanism in English in `concepts`, and write a concrete observation about the layout in Chinese in `visual_note`. Keep the original post links, paper titles and credit information in [catalog.json](../catalog.json).

Run the builders in order from the repository root with Python 3.10+, Pillow and NumPy. Use PyMuPDF to include PDF tests.

```bash
python3 -B tools/build_index.py
python3 -B tools/train_search.py
python3 -B tools/visual_guide.py
python3 -B -m unittest discover -s tests -v
```

The builder checks ID coverage and PNG dimensions, computes a SHA-256 digest per original, and estimates color and ink coverage from thumbnails. Photos and subtitles can influence the samples. Review the affected images again if a digest changes.

Search uses a 96-dimensional latent semantic analysis of weighted bilingual text and layout tags. The stored vectors use signed 8-bit coordinates. Retrain after changing annotations, feature extraction or [concept aliases](../skills/paper-figure/assets/concepts.json). Similarity reflects the descriptions and their shared vocabulary. Inspect the originals before borrowing a layout.

For a template change, regenerate its SVG with `python3 -B skills/paper-figure/scripts/diagram.py Agent --out skills/paper-figure/assets/templates/Agent.svg`, substituting the relevant field in both places. Inspect the rendered template and run the tests again.
