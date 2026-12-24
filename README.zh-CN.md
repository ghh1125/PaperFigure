# PaperFigure

[English](README.md) · **简体中文**

PaperFigure 是一个论文绘图参考库，收录模型架构图和方法流程图。画图时，可以用它规划整体布局、梳理模块之间的数据流，或检查读者能否沿着箭头看懂反馈过程。

[浏览图库](GALLERY.md) · [下载总册（351 页）](PaperFigure.pdf?raw=1) · [按画法找参考](skills/paper-figure/references/patterns.md)

[![六张论文插图，展示并行分支、训练与推理、多阶段流程等画法](previews/overview.jpg)](GALLERY.md)

## 按研究领域找图

点击领域进入索引，再点图名查看原尺寸 PNG。总册每页一图，点击页眉切换领域，点击页脚回到原帖。图库、总册和分册使用相同的图号，方便对照。

| 领域 | 主要内容 | 总册页码 | 下载 |
| --- | --- | ---: | --- |
| [ML · 机器学习](domains/ML/README.md) | 知识蒸馏、时序分析、推荐系统 | 1–67 | [ML 分册](domains/ML/PaperFigure-ML.pdf?raw=1) |
| [GNN · 图神经网络](domains/GNN/README.md) | 节点分类、图聚类、时序图 | 68–95 | [GNN 分册](domains/GNN/PaperFigure-GNN.pdf?raw=1) |
| [AI · 智能系统与科学应用](domains/AI/README.md) | 多模态推理、智能搜索、科学建模 | 96–117 | [AI 分册](domains/AI/PaperFigure-AI.pdf?raw=1) |
| [Agent · 智能体](domains/Agent/README.md) | 任务规划、工具调用、记忆管理、多智能体协作 | 118–175 | [Agent 分册](domains/Agent/PaperFigure-Agent.pdf?raw=1) |
| [VLA · 视觉语言动作模型](domains/VLA/README.md) | 机器人策略、动作生成与预判 | 176–195 | [VLA 分册](domains/VLA/PaperFigure-VLA.pdf?raw=1) |
| [CV · 计算机视觉](domains/CV/README.md) | 视频理解、三维场景、目标检测与分割 | 196–264 | [CV 分册](domains/CV/PaperFigure-CV.pdf?raw=1) |
| [NLP · 自然语言处理](domains/NLP/README.md) | 检索增强生成、语言模型推理与对齐 | 265–351 | [NLP 分册](domains/NLP/PaperFigure-NLP.pdf?raw=1) |

## 按画图问题选布局

先找出方法里最难讲清楚的部分，选一张结构相似的参考图。画出自己方法的输入和输出后，再对照公式或伪代码，逐条核对箭头。

| 想画清楚什么 | 可以参考哪里 |
| --- | --- |
| 两个智能体如何共享记忆 | [WebWeaver · 170-04](figures/collections/170-04.png) 把记忆库放在规划和写作两个循环之间。沿箭头观察两侧分别读写了哪些内容。 |
| 一个模块在多处重复出现 | [26-01](figures/multimodal/26-01.png) 在上方画完整网络，在下方展开重复模块。顺着引线就能找到每个细节对应的调用位置。 |
| 本轮结果如何影响下一轮 | [136-02](figures/leon/136-02.png) 把反馈路径画在主流程上方。沿回箭头检查下一轮开始前更新了哪个状态。 |

## 用关键词或图号检索

克隆仓库后，在根目录用 Python 3 运行以下任一命令。把模型名或图号换成想找的内容，即可得到总册页码、本地路径和 GitHub 链接。

```bash
python3 skills/paper-figure/scripts/find_references.py --domain Agent WebWeaver
python3 skills/paper-figure/scripts/find_references.py 26-01 136-02
```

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

通过[来源索引](SOURCES.md)查找原帖，通过[视频截图](VIDEOS.md)定位讲解时间点。[JSON 索引](catalog.json)记录了图号、文件路径、主题、页码和来源。原论文、插图和讲解归各自作者。
