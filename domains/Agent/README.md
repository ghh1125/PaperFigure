# Agent · 智能体

轨迹蒸馏、多智能体协作、工具调用、具身执行与安全评测。

[下载分册 · 58 页](PaperFigure-Agent.pdf?raw=1) · [总册第 118–175 页](../../PaperFigure.pdf#page=118) · [全部领域](../../README.md)

本册收录智能体决策、工具使用、记忆管理、多智能体协作及相关的训练和评测流程。机器人策略训练与迁移见 [VLA 分册](../VLA/README.md)。

[小林博士的 5 张 Agent 框架图](../../SOURCES.md#agent-论文框架图)分布在本册第 37、24、47、38、25 页。打开其中任意一页，可用页脚数字按原帖顺序跳转。

点击图名可查看原尺寸 PNG，图号在各册中保持一致。

## 智能体训练与轨迹蒸馏

| 分册页 | 总册页 | 图号 | 图名 | 相关领域 |
| ---: | ---: | --- | --- | --- |
| 1 | 118 | 66-01 | [教师介入、轨迹回溯与分歧点优势重估](../../figures/collections/66-01.png) | ML、NLP |
| 2 | 119 | 66-03 | [长程任务的规划难度与决策步数缩减](../../figures/collections/66-03.png) | ML、NLP |
| 3 | 120 | 66-04 | [SEED 回顾式技能标注与在线自蒸馏](../../figures/collections/66-04.png) | ML、NLP |
| 4 | 121 | 67-01 | [智能体关键步骤分析与选择性自蒸馏](../../figures/collections/67-01.png) | ML、NLP |
| 5 | 122 | 67-02 | [轨迹错误诊断与逐步强化学习](../../figures/collections/67-02.png) | ML、NLP |
| 6 | 123 | 67-04 | [多视角教师监督与半马尔可夫分层信用分配](../../figures/collections/67-04.png) | ML |
| 7 | 124 | 67-05 | [PCSD 多轮交互中的持续一致性自蒸馏](../../figures/collections/67-05.png) | ML、NLP |
| 8 | 125 | 67-06 | [GRPO 预热、技能回顾与隐藏状态对齐](../../figures/collections/67-06.png) | ML |
| 9 | 126 | 67-07 | [GRSD 轨迹组反思与策略自蒸馏](../../figures/collections/67-07.png) | ML、NLP |
| 10 | 127 | 134-01 | [Agent-Pro 从动作反思到策略更新](../../figures/leon/134-01.png) | ML、NLP |
| 11 | 128 | 134-02 | [Agent-Pro 环境交互、信念更新与策略评估](../../figures/leon/134-02.png) | ML、NLP |
| 12 | 129 | 152-01 | [分层决策智能体的离线强化学习与策略微调](../../figures/leon/152-01.png) | ML、NLP |
| 13 | 130 | 152-02 | [高层规划器与低层执行器的任务拆解示例](../../figures/leon/152-02.png) | NLP |

## 多智能体协作与记忆

| 分册页 | 总册页 | 图号 | 图名 | 相关领域 |
| ---: | ---: | --- | --- | --- |
| 14 | 131 | 36-01 | [LightMem 分层记忆与检索增强生成](../../figures/papers/36-01.png) | NLP |
| 15 | 132 | 47-01 | [AgentInit 多智能体的专长分配与协作初始化](../../figures/papers/47-01.png) | NLP |
| 16 | 133 | 53-01 | [MAS² 多智能体系统的自动构建、配置与纠错](../../figures/papers/53-01.png) | NLP |
| 17 | 134 | 78-01 | [ARGUS 多智能体协作中的错误信息识别与纠正](../../figures/leon/78-01.png) | NLP |
| 18 | 135 | 79-01 | [视觉语言智能体协作定位与动态社交网络](../../figures/leon/79-01.png) | CV、NLP、GNN |
| 19 | 136 | 80-01 | [G-Memory 多智能体分层记忆与轨迹检索](../../figures/leon/80-01.png) | NLP |
| 20 | 137 | 81-01 | [G-Memory 在三种协作任务中的经验复用](../../figures/leon/81-01.png) | NLP |
| 21 | 138 | 83-01 | [CoMaPOI 轨迹分析与多智能体地点预测](../../figures/leon/83-01.png) | ML、NLP |
| 22 | 139 | 151-01 | [多领域专家智能体的任务分派](../../figures/leon/151-01.png) | NLP |
| 23 | 140 | 151-02 | [专家匹配、协作模式与团队规模设计](../../figures/leon/151-02.png) | NLP |
| 24 | 141 | 170-02 | [A4VL 多智能体视频采样与多轮互评](../../figures/collections/170-02.png) | CV |
| 25 | 142 | 170-05 | [Mem2Evolve 经验与工具双记忆的协同演化](../../figures/collections/170-05.png) | ML |

## 工具调用、检索与科研工作流

| 分册页 | 总册页 | 图号 | 图名 | 相关领域 |
| ---: | ---: | --- | --- | --- |
| 26 | 143 | 29-01 | [MMGraph-Agent 多模态知识超图检索与动态记忆](../../figures/papers/29-01.png) | NLP、CV |
| 27 | 144 | 61-01 | [SurveyGen-I 综述写作中的动态规划与记忆检索](../../figures/papers/61-01.png) | NLP |
| 28 | 145 | 120-01 | [MaskSearch 智能体检索预训练与搜索工具调用](../../figures/leon/120-01.png) | NLP、ML |
| 29 | 146 | 124-01 | [大语言模型智能体的方法、评估与应用全景](../../figures/leon/124-01.png) | NLP |
| 30 | 147 | 124-02 | [智能体真实应用中的安全、隐私与社会影响](../../figures/leon/124-02.png) | NLP |
| 31 | 148 | 124-03 | [智能体评估基准、数据集与工具分类](../../figures/leon/124-03.png) | NLP |
| 32 | 149 | 125-01 | [WebAgent 感知、规划与网页操作循环](../../figures/leon/125-01.png) | NLP、CV |
| 33 | 150 | 125-02 | [网页智能体的页面理解、推理与行动](../../figures/leon/125-02.png) | NLP、CV |
| 34 | 151 | 125-03 | [网页智能体的数据准备与分阶段训练](../../figures/leon/125-03.png) | ML、NLP |
| 35 | 152 | 130-01 | [NovelSeek 研究构想、人工反馈与实验验证](../../figures/leon/130-01.png) | NLP |
| 36 | 153 | 130-02 | [NovelSeek 在科学任务中的分工与应用](../../figures/leon/130-02.png) | ML、CV |
| 37 | 154 | 170-01 | [OS-Symphony 桌面操作调度与循环检测](../../figures/collections/170-01.png) | AI |
| 38 | 155 | 170-04 | [WebWeaver 证据检索、提纲迭代与报告撰写](../../figures/collections/170-04.png) | NLP |

## 具身执行与领域决策

| 分册页 | 总册页 | 图号 | 图名 | 相关领域 |
| ---: | ---: | --- | --- | --- |
| 39 | 156 | 66-02 | [MedEVM 逐轮证据下的等待与诊断决策](../../figures/collections/66-02.png) | NLP |
| 40 | 157 | 66-08 | [分子优化智能体的多轮采样与轨迹奖励](../../figures/collections/66-08.png) | ML |
| 41 | 158 | 66-09 | [FaGeL 从织物传感到家居控制与反馈](../../figures/collections/66-09.png) | CV、NLP |
| 42 | 159 | 104-01 | [REGNav 房间专家训练与图像目标导航](../../figures/leon/104-01.png) | CV |
| 43 | 160 | 104-02 | [REGNav 目标图像与当前位置的房间匹配](../../figures/leon/104-02.png) | CV |
| 44 | 161 | 135-01 | [BAR 任务规划中前向与反向推理的对比](../../figures/leon/135-01.png) | NLP、ML |
| 45 | 162 | 135-02 | [BAR 子目标分解、初始计划与反馈修订](../../figures/leon/135-02.png) | NLP、ML |
| 46 | 163 | 135-03 | [分层任务树中的资源依赖与合成路线](../../figures/leon/135-03.png) | ML |
| 47 | 164 | 170-03 | [VULCAN 三维场景布局的规划、执行与评估](../../figures/collections/170-03.png) | CV |

## 智能体评测与安全

| 分册页 | 总册页 | 图号 | 图名 | 相关领域 |
| ---: | ---: | --- | --- | --- |
| 48 | 165 | 44-01 | [智能体工作流的图结构生成与评估](../../figures/papers/44-01.png) | NLP |
| 49 | 166 | 66-05 | [真实交互轨迹采集与智能体防护模型训练](../../figures/collections/66-05.png) | NLP |
| 50 | 167 | 66-06 | [EvoBreak 智能体经验记忆的风险评估框架](../../figures/collections/66-06.png) | NLP |
| 51 | 168 | 67-03 | [智能体安全规则演化与策略联合优化](../../figures/collections/67-03.png) | ML、NLP |
| 52 | 169 | 77-01 | [AgentAuditor 智能体安全评估与特征记忆](../../figures/leon/77-01.png) | NLP |
| 53 | 170 | 161-01 | [CheatAgent 推荐场景中的正常与异常交互](../../figures/leon/161-01.png) | ML、NLP |
| 54 | 171 | 161-02 | [CheatAgent 推荐系统鲁棒性评估流程](../../figures/leon/161-02.png) | ML、NLP |
| 55 | 172 | 164-01 | [从语言模型训练到智能体部署的安全体系](../../figures/leon/164-01.png) | NLP |
| 56 | 173 | 164-02 | [智能体工具、记忆与多智能体交互的安全风险](../../figures/leon/164-02.png) | NLP |
| 57 | 174 | 164-03 | [智能体与多智能体系统的组件、评估与防护](../../figures/leon/164-03.png) | NLP |
| 58 | 175 | 164-08 | [智能体环境交互中的风险识别与缓解](../../figures/leon/164-08.png) | NLP |

## 其他分册中的相关图

| 主领域 | 总册页 | 图号 | 图名 |
| --- | ---: | --- | --- |
| [VLA](../VLA/README.md) | 179 | 67-08 | [AdaRSI 机器人失败归因、工具改进与按需训练](../../figures/collections/67-08.png) |
| [VLA](../VLA/README.md) | 180 | 67-09 | [EmbodiRSI 机器人场景仿真、轨迹规划与策略迁移](../../figures/collections/67-09.png) |
