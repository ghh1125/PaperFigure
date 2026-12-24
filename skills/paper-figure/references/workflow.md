# 从论文到可编辑框架图 · Figure workflow

命令均从技能目录运行，Python 3.10+。检索、画 SVG 和几何审图仅用标准库。用户用哪种语言就用哪种语言解释，图中文字服从稿件。Core commands run offline and work in a standalone installation.

## 找图 · Search

```bash
python3 scripts/find_references.py --domain Agent "two agents sharing evidence to write a report"
python3 scripts/find_references.py --domain GNN "图聚类 节点嵌入" --layout rows
python3 scripts/find_references.py --similar 170-04 --kind figure --limit 3 --json
```

- Use a figure ID to fetch its record. Search with an operation and the object it changes. Split a long request into a main layout query and a mechanism query. Inspect candidate PNGs before transferring details.
- 默认使用双语概念词和本地潜在语义分析（LSA），用相关性排序。分数只用于本次查询内排序。长句、否定、未见术语和跨语言同义表达可能失准。用 `--mode lexical` 关闭向量部分，或切换中英文复查。按样例检索的邻居基于图示描述，并非逐像素相似度。
- `--domain` includes related fields. `--kind frame` restricts to lecture frames. Try `--layout` with flow, rows, columns, parallel, loop, hub, pair, inset, graph, tree, timeline, stack, grid or poster. Exact IDs still obey filters.
- `visual_note` 记录逐图观察，`concepts` 记录英文语义，`use_when` 与 `use_when_zh` 提供该类布局的选用建议。配色是缩略图中的代表性色样，可能来自样本照片或视频字幕。ink_fraction 是深色或高色差像素的占比，不能单独作为排版优劣指标。
- The skill ships a metadata snapshot. A local repository supplies full PNG paths. Otherwise open the returned GitHub links with an available image viewer. Use `--online` only to refresh catalog metadata. This sends no search text. A newly added figure needs a reviewed annotation and index rebuild to get vectors. See [patterns](patterns.md) for close readings.

## 选择模板 · Starter diagrams

Open the SVG for a visual preview. Copy the matching JSON to a **new working file**. The examples are original schematic layouts. Change topology, terminology and symbols to match the paper. Leave out steps with no basis in the method.

| SVG | Editable source | Design decision |
| --- | --- | --- |
| [ML](../assets/templates/ML.svg) | [JSON](../assets/templates/ML.json) | Distillation. Keep frozen and trainable paths separate. 监督与参数更新分开。 |
| [GNN](../assets/templates/GNN.svg) | [JSON](../assets/templates/GNN.json) | Aggregation. Show how the target node participates. 邻域与自身特征分路。 |
| [AI](../assets/templates/AI.svg) | [JSON](../assets/templates/AI.json) | Fusion. Preserve the two input paths until they interact. 明确第一次融合。 |
| [Agent](../assets/templates/Agent.svg) | [JSON](../assets/templates/Agent.json) | Shared memory. Route unmet conditions to the planner. 标出返回和退出条件。 |
| [VLA](../assets/templates/VLA.svg) | [JSON](../assets/templates/VLA.json) | Closed loop. Return the next observation after execution. 动作和观测分开。 |
| [CV](../assets/templates/CV.svg) | [JSON](../assets/templates/CV.json) | Encoder and decoder. Show where a skip enters. 明确跳连落点。 |
| [NLP](../assets/templates/NLP.svg) | [JSON](../assets/templates/NLP.json) | RAG. Keep the query distinct from ranked evidence. 区分查询与检索结果。 |

```bash
python3 scripts/diagram.py Agent --out example.svg
cp assets/templates/Agent.json draft.json
python3 scripts/diagram.py draft.json --width-mm 85 --min-pt 7 --fix revision.json --report check.json --out revision.svg
```

The JSON canvas uses a top-left origin. Each node has an ASCII `id`, `box` as [x, y, width, height], a `label` with optional line breaks, a `tone` (ink, blue, teal, gold, plum or red), and an optional `symbol`. See [the available symbols](../scripts/symbols.py). `role` set to `note` gives a borderless caption. Use `font` on the graph or individual nodes in canvas units. Keep colors consistent across branches. Avoid relying on color alone.

Edges connect `from` and `to` IDs. Ports L, R, T, B can carry a percentage along a side, e.g. `plan:R25`. The defaults are R and L. `via` lists intermediate [x,y] bends. Use `kind` for data (solid), feedback (red), control (purple dashed), supervision (ochre dashed) or update (teal dashed). For multiple line styles add a caption explaining what they carry.

## 审图并迭代 · Review

1. 从论文公式或伪代码独立摘出有向关系，保存为 method.json。逐项写明起点、终点、关系类型。下面只演示 Agent 示例。不要从待审图反向生成预期关系。
2. Run the graph check with `--expect method.json`. Missing or unexpected edges require a human reading of the method. The check compares IDs, directions and types. It cannot infer mathematical correctness.
3. `--fix` 尝试移动越界和重叠框、增大过小字号、给长标签换行。只接受问题减少的几何修改，重新检查并写入独立 JSON。手动处理剩余问题，尤其是箭头穿框、交叉、方向和条件。检查通过才写 SVG 和 PDF。返回码 0 表示本轮检查通过，1 表示还有问题，2 表示调用或输入错误。使用新的输出文件名，失败时不要误读上次结果。
4. Inspect the actual rendering at target column width. Geometry checks operate on the JSON graph. For figures edited in other applications, export a figure-only PDF and use the optional PDF check (PyMuPDF). It estimates type size, label overlap, missing text, cropping and outer margins. Outlined or raster text needs visual inspection. Labels may be split by font substitution. Review all flags before revising.

```json
{"edges":[["query","plan","data"],["plan","memory","data"],["memory","write","data"],["write","output","data"],["write","plan","feedback"]]}
```

```bash
python3 scripts/diagram.py revision.json --expect method.json --out checked.svg --pdf checked.pdf
python3 scripts/review_pdf.py checked.pdf --graph revision.json --width-mm 85 --previews proof --report pdf-check.json
```

The optional PDF exporter and reviewer both use PyMuPDF (`python3 -m pip install pymupdf` in your working environment). For SVG alone, omit `--pdf`. Use the paper's fonts and an exporter with appropriate language support. 中文标签尤其要核对字体替换和缺字。 Omit `--graph` for a standalone PDF. Compare the grayscale preview with the color figure, trace at least one input through the output, and check each return arrow against the text. After a change, render and review again. Deliver editable sources and the verified output in the requested formats.
