# PaperFigure

[下载总册 · 351 页](PaperFigure.pdf?raw=1) · [GNN 分册 · 28 页](domains/GNN/PaperFigure-GNN.pdf?raw=1) · [Agent 分册 · 58 页](domains/Agent/PaperFigure-Agent.pdf?raw=1) · [VLA 分册 · 20 页](domains/VLA/PaperFigure-VLA.pdf?raw=1) · [浏览图库](GALLERY.md) · [画论文框架图](#用参考图画论文框架图)

303 张图文参考图和 48 张视频截图按研究任务分为七个领域。每页一图，页眉可跳转到各领域，页脚可回到原笔记。

| 领域与原图 | 主要内容 | 总册页码 | 下载 |
| --- | --- | ---: | --- |
| [ML · 机器学习](domains/ML/README.md) | 模型压缩、时序分析、推荐系统、迁移与蒸馏 | 1–67 | [67 页 PDF](domains/ML/PaperFigure-ML.pdf?raw=1) |
| [GNN · 图神经网络](domains/GNN/README.md) | 节点分类、图聚类、图凝缩、时空图与图语言模型 | 68–95 | [28 页 PDF](domains/GNN/PaperFigure-GNN.pdf?raw=1) |
| [AI · 智能系统与科学应用](domains/AI/README.md) | 多模态推理、智能搜索、科学研究与工程设计 | 96–117 | [22 页 PDF](domains/AI/PaperFigure-AI.pdf?raw=1) |
| [Agent · 智能体](domains/Agent/README.md) | 轨迹蒸馏、多智能体协作、工具调用、具身执行与安全评测 | 118–175 | [58 页 PDF](domains/Agent/PaperFigure-Agent.pdf?raw=1) |
| [VLA · 视觉语言动作模型](domains/VLA/README.md) | 机器人策略、动作生成与相关动作预判 | 176–195 | [20 页 PDF](domains/VLA/PaperFigure-VLA.pdf?raw=1) |
| [CV · 计算机视觉](domains/CV/README.md) | 视频理解、三维场景、目标检测与分割 | 196–264 | [69 页 PDF](domains/CV/PaperFigure-CV.pdf?raw=1) |
| [NLP · 自然语言处理](domains/NLP/README.md) | 检索增强生成、知识推理、语言模型后训练与对齐 | 265–351 | [87 页 PDF](domains/NLP/PaperFigure-NLP.pdf?raw=1) |

每张图只归入一个主领域。GNN 分册包含图神经网络与配套的图结构学习方法，跨领域应用可在 [GNN 索引](domains/GNN/README.md#其他分册中的相关图) 中查找。VLA 分册前 5 页为机器人动作生成与策略学习，后 15 页是单列的 PAR-VLA 动作预判参考图。

## 2026 年 12 月 22 日补录

[查看两篇笔记的缩略图](GALLERY.md#模型图与智能体) · [按原帖页码查图](SOURCES.md#模型图与智能体)

两篇笔记共 16 页，新增 13 张，另有 3 张换用分辨率更高的版本。总册页脚的数字按每篇笔记的原始顺序跳转。

| 图集 | 新增 | 总册入口 |
| --- | --- | --- |
| [顶会顶刊论文模型图](SOURCES.md#顶会顶刊论文模型图) | CV 5 张、AI 2 张、ML 1 张 | 第 15 页起，页脚 1–11 |
| [Agent 论文框架图](SOURCES.md#agent-论文框架图) | Agent 5 张 | 第 154 页起，页脚 1–5 |

画多智能体协作可看 [OS-Symphony 的调度与反思](figures/collections/170-01.png)，画共享记忆可看 [WebWeaver 的检索与写作双循环](figures/collections/170-04.png)。[Mem2Evolve](figures/collections/170-05.png) 把规划和经验更新画成方向相反的两条路径。

## 用参考图画论文框架图

[`$paper-figure`](skills/paper-figure/SKILL.md) 是用于论文方法图的 Codex 技能。先读论文、打开原图并说明借鉴之处，再画关键机制、整合全图，最后沿箭头核对计算逻辑和版面。也可以先看[按画图问题整理的 10 张参考图](skills/paper-figure/references/patterns.md)，按分支、反馈、门控或局部放大等需求选图。

在 Codex 中发送下面的安装请求。

```text
用 $skill-installer 安装 https://github.com/ghh1125/PaperFigure/tree/main/skills/paper-figure
```

安装后在新会话附上论文或方法章节，即可这样使用。

```text
$paper-figure 先找两张结构相近的参考图，说明各借鉴什么，再画论文框架图，交付可编辑源文件和 PDF。
$paper-figure 只看这个模块的反馈箭头，帮我核对是否与公式一致。
```

已克隆仓库时也可在根目录直接检索原图。把下方的关键词换成图号或方法名即可。

```bash
python3 skills/paper-figure/scripts/find_references.py 反馈 循环
python3 skills/paper-figure/scripts/find_references.py --domain GNN 图聚类
```

## 按原帖浏览

[顶会主图审美积累 · 18 张图的页码对照表](SOURCES.md#顶会主图审美积累)按两篇笔记的原始顺序排列，含 Agent 15 张、VLA 2 张、ML 1 张。打开总册第 118 页或第 121 页，点击图下方的数字即可在同组图片之间跳转。

## 2026 年 12 月 19 日补录

新增 199 张图文框架图，包含[顶会主图审美积累 1](https://www.xiaohongshu.com/explore/6ae773e5000000001200ce22)、[顶会主图审美积累 2](https://www.xiaohongshu.com/explore/6ae82954000000002701737b) 各 9 张，以及莱昂的科研日记 181 张。保留原有 48 张视频截图。

按当前分类，这批图中有 47 张归入 Agent，2 张归入 VLA。可从 [SEED 轨迹蒸馏](figures/collections/66-04.png)、[G-Memory 分层记忆](figures/leon/80-01.png)、[WebAgent 网页操作](figures/leon/125-02.png) 和 [NovelSeek 科研流程](figures/leon/130-01.png) 开始浏览。

![六张论文框架图预览](previews/overview.jpg)

| 入口 | 内容 |
| --- | --- |
| [图文图库](GALLERY.md) | 按领域查看缩略图与原尺寸 PNG |
| [视频截图](VIDEOS.md) | PAR-VLA、MaLSF、PTI、DreamPRVR 的讲解截图 |
| [来源索引](SOURCES.md) | 原笔记、图集页码、视频时间点与去重说明 |
| [机器可读索引](catalog.json) | 主领域、相关领域、子主题、各册页码、原图路径与来源 |

总册压缩了图片，精读小字可打开分册或原尺寸 PNG。PDF 包含可搜索的文字层，自动识别的文字可能有误。

来源包括[爱科研的堂堂](https://www.xiaohongshu.com/user/profile/676018670000000018014725)、[科研配图不秃头😏](https://www.xiaohongshu.com/user/profile/68805d57000000001e03a394)、[莱昂的科研日记](https://www.xiaohongshu.com/user/profile/65d435f2000000000503320c)、[xxxxx](https://www.xiaohongshu.com/user/profile/63101f8a000000001200f621)、[麦旋风cw5](https://www.xiaohongshu.com/user/profile/6134d962000000001f03cd51)、[小林博士ai前沿分享](https://www.xiaohongshu.com/user/profile/693e0189000000000300d17b)。原论文、插图和讲解归各自作者。
