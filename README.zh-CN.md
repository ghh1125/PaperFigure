# PaperFigure

[English](README.md) · **简体中文**

PaperFigure 是一个论文绘图参考库，收录模型架构图和方法流程图。画图时，可以用它规划整体布局、梳理模块之间的数据流，或检查读者能否沿着箭头看懂反馈过程。

[浏览图库](GALLERY.md) · [下载总册（351 页）](PaperFigure.pdf?raw=1) · [逐图标注](VISUAL.md) · [模板与审图](skills/paper-figure/references/workflow.md) · [图片来源与版权](#图片来源与版权)

[![六张论文插图，展示并行分支、训练与推理、多阶段流程等画法](previews/overview.jpg)](GALLERY.md)

## 按研究领域找图

点击领域进入索引，再点图名查看原尺寸 PNG。总册每页一图，点击页眉切换领域，点击页脚回到原帖。图库、总册和分册使用相同的图号，方便对照。

| 领域 | 主要内容 | 总册页码 | 下载 | 可编辑模板 |
| --- | --- | ---: | --- | --- |
| [ML · 机器学习](domains/ML/README.md) | 知识蒸馏、时序分析、推荐系统 | 1–67 | [ML 分册](domains/ML/PaperFigure-ML.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/ML.svg) · [JSON](skills/paper-figure/assets/templates/ML.json) |
| [GNN · 图神经网络](domains/GNN/README.md) | 节点分类、图聚类、时序图 | 68–95 | [GNN 分册](domains/GNN/PaperFigure-GNN.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/GNN.svg) · [JSON](skills/paper-figure/assets/templates/GNN.json) |
| [AI · 智能系统与科学应用](domains/AI/README.md) | 多模态推理、智能搜索、科学建模 | 96–117 | [AI 分册](domains/AI/PaperFigure-AI.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/AI.svg) · [JSON](skills/paper-figure/assets/templates/AI.json) |
| [Agent · 智能体](domains/Agent/README.md) | 任务规划、工具调用、记忆管理、多智能体协作 | 118–175 | [Agent 分册](domains/Agent/PaperFigure-Agent.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/Agent.svg) · [JSON](skills/paper-figure/assets/templates/Agent.json) |
| [VLA · 视觉语言动作模型](domains/VLA/README.md) | 机器人策略、动作生成与预判 | 176–195 | [VLA 分册](domains/VLA/PaperFigure-VLA.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/VLA.svg) · [JSON](skills/paper-figure/assets/templates/VLA.json) |
| [CV · 计算机视觉](domains/CV/README.md) | 视频理解、三维场景、目标检测与分割 | 196–264 | [CV 分册](domains/CV/PaperFigure-CV.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/CV.svg) · [JSON](skills/paper-figure/assets/templates/CV.json) |
| [NLP · 自然语言处理](domains/NLP/README.md) | 检索增强生成、语言模型推理与对齐 | 265–351 | [NLP 分册](domains/NLP/PaperFigure-NLP.pdf?raw=1) | [SVG](skills/paper-figure/assets/templates/NLP.svg) · [JSON](skills/paper-figure/assets/templates/NLP.json) |

## 按画图问题选布局

先找出方法里最难讲清楚的部分，选一张结构相似的参考图。画出自己方法的输入和输出后，再对照公式或伪代码，逐条核对箭头。

| 想画清楚什么 | 可以参考哪里 |
| --- | --- |
| 两个智能体如何共享记忆 | [WebWeaver · 170-04](figures/collections/170-04.png) 把记忆库放在规划和写作两个循环之间。沿箭头观察两侧分别读写了哪些内容。 |
| 一个模块在多处重复出现 | [26-01](figures/multimodal/26-01.png) 在上方画完整网络，在下方展开重复模块。顺着引线就能找到每个细节对应的调用位置。 |
| 本轮结果如何影响下一轮 | [136-02](figures/leon/136-02.png) 把反馈路径画在主流程上方。沿回箭头检查下一轮开始前更新了哪个状态。 |

## 用中英文找图

[视觉索引](VISUAL.md)收录全部 351 张图。按领域浏览，查看每张图的布局、英文关键词、中文画法说明和代表性色样。遇到重复模块、共享记忆或跨轮反馈等具体问题，可以先看[参考图解读](skills/paper-figure/references/patterns.md)。

克隆仓库后，在根目录用 Python 3.10 或更高版本运行。离线检索会结合关键词、双语同义词和图示描述的语义相似度排序。用图号直接定位，或用 `--similar` 从一张图出发找相近画法。搜索内容留在本机。

```bash
python3 skills/paper-figure/scripts/find_references.py --domain Agent "两个智能体共享记忆"
python3 skills/paper-figure/scripts/find_references.py --domain GNN "graph clustering"
python3 skills/paper-figure/scripts/find_references.py --similar 170-04 --kind figure --limit 3
```

## 从模板开始画图

从上表预览 SVG，复制对应 JSON，按自己的方法修改模块和箭头。以下命令按 85 毫米栏宽检查布局，尝试修复越界、重叠和小字问题，将修改写入新文件。检查通过后生成可编辑 SVG。

```bash
cp skills/paper-figure/assets/templates/Agent.json draft.json
python3 skills/paper-figure/scripts/diagram.py draft.json --width-mm 85 --fix revision.json --report check.json --out revision.svg
```

安装 PyMuPDF 后可加 `--pdf revision.pdf` 导出 PDF。要核对箭头方向和类型，先根据论文单独列出预期连接，再用 `--expect method.json` 比对。[操作指南](skills/paper-figure/references/workflow.md)提供了关系表样例和 PDF 审图命令。

## 用 Codex 辅助画图

在 Codex 中发送以下请求，安装 [PaperFigure 技能](skills/paper-figure/SKILL.md)。

```text
用 $skill-installer 安装 https://github.com/ghh1125/PaperFigure/tree/main/skills/paper-figure
```

新建会话，附上论文的方法章节，然后试试这段提示词。

```text
$paper-figure 找两张与我的方法结构相似的参考图，说明各自可以借鉴什么。
画出我的方法框架图，对照公式核对箭头，交付可编辑源文件和 PDF。
```

## 图片来源与版权

本库的图片和视频截图来自以下小红书账号分享的笔记与视频。

[爱科研的堂堂](https://www.xiaohongshu.com/user/profile/676018670000000018014725) · [科研配图不秃头😏](https://www.xiaohongshu.com/user/profile/68805d57000000001e03a394) · [莱昂的科研日记](https://www.xiaohongshu.com/user/profile/65d435f2000000000503320c) · [xxxxx](https://www.xiaohongshu.com/user/profile/63101f8a000000001200f621) · [麦旋风cw5](https://www.xiaohongshu.com/user/profile/6134d962000000001f03cd51) · [小林博士ai前沿分享](https://www.xiaohongshu.com/user/profile/693e0189000000000300d17b)

**查找出处。** 分享者、原图作者和版权方可能不同。在 [JSON 索引](catalog.json)中搜索图号（如 `29-01`），查看 `sources` 中的原帖链接。部分条目还提供了 `paper_title`，可据此查找原论文。也可以直接浏览[来源索引](SOURCES.md)或[视频时间点](VIDEOS.md)。

**引用与使用。** 相关作品的版权归各自权利人所有。PaperFigure 收录这些材料供绘图参考，不授予第三方作品的使用许可。复制、改编或转载前，请核对原作的许可条款，按需取得授权，并注明原作者和出处。

**更正署名或申请移除。** 请[提交 Issue](https://github.com/ghh1125/PaperFigure/issues/new)，附上图号或文件路径、原作链接以及希望更正或移除的内容。
