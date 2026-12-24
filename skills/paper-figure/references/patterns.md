# 按画图问题找参考

优先看用户点名的图。还缺某种画法时，从下表按问题挑图，点击图号查看原图。可以用一张图确定分区，另一张图参考循环的画法，再看一张图如何用图标减少文字。最后在整图中统一线条、颜色和字形。

## 按结构选图

| 图号 | 想解决的问题 | 在图上看哪里 | 迁移到当前论文时要判断什么 |
| --- | --- | --- | --- |
| [22-01](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/22-01.png) | 分阶段的整体布局 | PTI 用一个外框容纳两个不同宽度的阶段。左侧两个分支共用解码器，右侧用引线放大干预位置。 | 找出哪些操作共享同一模型，哪一步最值得展开。正文有几项贡献并不决定画几栏。 |
| [121-07](https://github.com/ghh1125/PaperFigure/blob/main/figures/leon/121-07.png) | 用图标减少文字 | 两种微调方法复用了输入、嵌入、模型图标。虚线框的位置显示各自修改的部分。 | 先说出每个图标代表哪个对象或动作，再决定保留哪些。同一对象在各分支保持相同画法。 |
| [26-01](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/26-01.png) | 主流程和重复子模块 | 上部显示多尺度主干，下部沿同色引线展开重复块和内部运算。 | 共享计算只展开一次。标出调用位置，区分放大引线和数据箭头。 |
| [16-03](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/16-03.png) | 候选评分与选择 | 左侧保留选中词元的位置，右侧分开画敏感度估计和混合打分。 | 区分评分、筛选和重加权。只有真的删除了对象才画缺位。检查当前方法的梯度来源。 |
| [20-01](https://github.com/ghh1125/PaperFigure/blob/main/figures/training/20-01.png) | 门控与路由 | 左侧的全局调制量进入局部分数计算，路由器下方画出保留与裁剪的路径。 | 控制信号准确接入受影响的运算，区分它与被处理的数据。 |
| [136-02](https://github.com/ghh1125/PaperFigure/blob/main/figures/leon/136-02.png) | 跨轮反馈 | 顶部反馈路径绕开主流程，模型前后两种状态上下对照。 | 先写出本轮更新的对象，再决定箭头落点。内循环和外循环若更新对象不同，分别画清。 |
| [07-02](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/07-02.png) | 训练与推理输入不同 | 上下对齐重复的编码路径，推理时弱化缺失模态，单独展示预测头。 | 区分可用输入、训练监督与推理时估计量，避免读者误以为测试时能访问标签。 |
| [23-01](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/23-01.png) | 双路并行与交互 | 动词和名词分支上下对齐，交互点单独连线，解码端仍有两个输出。 | 平行对齐只表示结构相似。是否共享参数、是否融合、梯度能否回传都应按原文判断。 |
| [06-02](https://github.com/ghh1125/PaperFigure/blob/main/figures/multimodal/06-02.png) | 主路径和多个局部机制 | 左侧是帧级、片段级和文本路径，右侧分别讲采样、语义关系和掩码。 | 主图中保留每个局部机制的调用位置。先检查缩到目标宽度后能否读清再决定拆几个细节图。 |
| [125-01](https://github.com/ghh1125/PaperFigure/blob/main/figures/leon/125-01.png) | 智能体的角色和动作 | 用户、网页、智能体各有固定图标，下方用不同图标表达感知、规划、推理和执行。 | 区分角色、工具、动作和状态。回箭头标出环境实际返回的观测。 |

## 查更多候选

在技能目录下运行下列命令，或用脚本的实际路径调用。只需 Python 3.10+。完整标注、检索和审图说明见[操作指南](workflow.md)。空格分隔多个检索词，优先返回命中更多词的图。图号可直接定位。领域过滤同时考虑主领域和相关领域。

```bash
python3 scripts/find_references.py 22-01 121-07
python3 scripts/find_references.py 反馈 循环 规划 --domain Agent --limit 4
python3 scripts/find_references.py 双路 注意力
python3 scripts/find_references.py --catalog /path/to/PaperFigure/catalog.json 选择 门控
python3 scripts/find_references.py --online training inference
```

脚本优先使用指定的索引，其次查找技能所在仓库或当前目录上层的 PaperFigure。单独安装技能时，默认用自带的离线标注与向量。可指定本地索引，或在允许联网时用 `--online` 读取公开的 [catalog.json](https://github.com/ghh1125/PaperFigure/blob/main/catalog.json)。检索词在本地匹配。

脚本输出图号、总册页和 GitHub 链接。本地有原图时，直接用输出的文件路径查看。只有链接时，可用 GitHub 文件工具打开仓库 `ghh1125/PaperFigure` 内对应的 PNG，例如 `figures/multimodal/22-01.png`。将图像交给看图工具，核对实际内容后再采用。

没有精确命中时，放宽领域限制，把具体的模型名改成“反馈”“分支”“对齐”“选择”等动作。也可以浏览 [图库拼图](https://github.com/ghh1125/PaperFigure/blob/main/GALLERY.md)、[视频关键帧](https://github.com/ghh1125/PaperFigure/blob/main/VIDEOS.md) 和 [来源索引](https://github.com/ghh1125/PaperFigure/blob/main/SOURCES.md)。拼图适合判断布局，原图适合核对小字与连线。

## 把观察变成绘图决定

假设论文先筛选候选文档，再让生成器读取入选文档。下面的说明把两张参考分别落到具体设计上。

> 我会借用 22-01 的不等宽分区，给候选筛选留出更多空间。参考 16-03 保持候选位置可追踪，用斜纹标出入选文档，再把这些文档接到生成器。

如果原文其实让所有文档参与加权，保留全部文档，用深浅表示权重。相同的参考图可以导向不同的画法，取决于本方法的真实运算。
