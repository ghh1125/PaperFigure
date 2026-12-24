# Visual index · 按画法找图

[ML](#ml) · [GNN](#gnn) · [AI](#ai) · [Agent](#agent) · [VLA](#vla) · [CV](#cv) · [NLP](#nlp)

Open a figure ID for its PNG. Search this page for a mechanism such as `shared memory`, `graph clustering` or `cross attention`. The last column lists sampled colors, including colors from photos and captions.

点击图号打开原图。按关键词查找模块组织和画法。配色取自图像像素，可能包含样本照片或字幕颜色。图中具体连接请以原图和原论文为准。

[Search and draw / 找图与绘制](skills/paper-figure/references/workflow.md) · [Sources / 来源](SOURCES.md) · [Copyright / 版权](README.md#sources-and-copyright)

## Layouts · 布局选择

| Layout | When to use it | 适用场景 |
| --- | --- | --- |
| columns | Compare stages or roles with matched vertical panels. | 多栏分区，适合横向比较阶段或角色。 |
| flow | Trace operations along a single dominant path. | 单条主路，适合按执行顺序追踪输入到输出。 |
| graph | Show dependencies through nodes and edges. | 节点连线，适合解释依赖、邻域和层次。 |
| grid | Hold most elements fixed across a matrix of cases. | 多格对照，适合固定大部分元素后比较变量。 |
| hub | Keep a shared resource central and separate its readers and writers. | 中心布局，适合多路连接同一核心或共享资源。 |
| inset | Anchor a mechanism detail to its location in the overview. | 局部放大，适合保留上下文时解释一个关键步骤。 |
| loop | Route a return path to the state that changes next. | 反馈环路，适合追踪下一轮真正更新的状态。 |
| pair | Align two views of the same problem side by side. | 左右对照，适合比较方案或对齐整体与细节。 |
| parallel | Keep simultaneous paths aligned and identify exchanges. | 并行分支，适合比较模态、师生和多路输入。 |
| poster | Separate a method overview from examples and quantitative results. | 图文拼版，适合同时呈现方法、案例和评测。 |
| rows | Compare pipelines or variants with common stages aligned. | 按行对齐，适合区分训练与推理或多个变体。 |
| stack | Layer examples or explanations vertically. | 上下分层，适合分开展示概要和补充证据。 |
| timeline | Track an object or process through successive steps. | 时间轴，适合表现状态变化与动作顺序。 |
| tree | Split a hierarchy into families or subtasks. | 树形分解，适合表现分类或子任务依赖。 |

## ML

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [12-01](figures/training/12-01.png) | 1 | flow | multi-view teacher distillation feature fusion | 横排教师特征，下接多视角小图与分布 | `#FCE6D6` `#F5B488` `#4C586F` `#AE94B6` |
| [16-02](figures/training/16-02.png) | 2 | grid | block optimization SVD adaptive compression | 上方交替更新，下方并列收敛曲线 | `#FCEDCB` `#F1B48A` `#CBDCED` `#B7D8AC` |
| [16-04](figures/multimodal/16-04.png) | 3 | pair | vision language distillation token interaction | 深浅两组模型对齐，右列拆解注意力矩阵 | `#29447A` `#E3BAB6` `#B6C7E8` `#846689` |
| [16-03](figures/multimodal/16-03.png) | 4 | inset | visual token pruning gradient sensitivity scoring | 左侧主干标出视觉词元，右侧展开打分与筛选 | `#FEE6A6` `#EDB2E6` `#2F4751` `#C583BC` |
| [16-06](figures/multimodal/16-06.png) | 5 | pair | audio visual encoding staged token selection | 把音轨与胶片对齐，右框分阶段显示保留位置 | `#E9DBC6` `#E68418` `#B08E6F` `#CCECF7` |
| [20-01](figures/training/20-01.png) | 6 | columns | global modulation local gating dual threshold | 按层级、门控、阈值曲线三段展开 | `#90CACC` `#FACF55` `#3D94CF` `#0A8E8F` |
| [17-02](figures/training/17-02.png) | 7 | flow | test time adaptation calibration | 用小分布图追踪校准前后 | `#FEF2CD` `#FCD96B` `#8898AF` `#CAE6F4` |
| [18-03](figures/training/18-03.png) | 8 | rows | prototype memory retrieval calibration | 上下两行区分训练和噪声测试，矩阵表示记忆库 | `#FBECD3` `#B1CBE7` `#DAB5C4` `#93C6AF` |
| [14-01](figures/training/14-01.png) | 9 | rows | causal intervention bias correction | 上排因果图与下排干预模块按颜色对应 | `#C5F0EA` `#F5CFD1` `#CAA6CB` `#8E3C91` |
| [106-01](figures/leon/106-01.png) | 10 | columns | text clustering domain adaptation | 左边圆弧更新原型，居中编码，右侧展示分组 | `#F8CFAF` `#BAC3E6` `#D0AC92` `#9AB5AF` |
| [106-02](figures/leon/106-02.png) | 11 | pair | continuous discrete semantic matching | 左右对照，两种形状配虚线圈定语义簇 | `#E89485` `#AD766D` `#53322D` `#AB3724` |
| [162-01](figures/leon/162-01.png) | 12 | rows | domain incremental prompt alignment | 两个长条流程逐层比较提示与映射 | `#C4D7ED` `#F6D78F` `#F7C651` `#76A24F` |
| [162-02](figures/leon/162-02.png) | 13 | rows | incremental prompt learning inference fusion | 上半比较训练任务，下半并列推理结果 | `#FAECD1` `#7679D0` `#729653` `#8FCFF0` |
| [162-03](figures/leon/162-03.png) | 14 | rows | prompt misalignment shuffle evaluation | 上方隔开两个域，下方用色块追踪重排 | `#4D6BAA` `#D4AAAA` `#F6C44F` `#E68233` |
| [169-01](figures/collections/169-01.png) | 15 | parallel | continual learning drift estimation mixture of experts | 上下分路估计漂移，最右合并原型 | `#F9EFD0` `#EBAE72` `#B0B290` `#AD764C` |
| [09-02](figures/multimodal/09-02.png) | 16 | columns | graph alignment cross-layer regularization | 中列堆叠图层，右框拆分三类约束 | `#EAF0D0` `#E58F98` `#5CA2C2` `#B3CA6E` |
| [09-03](figures/multimodal/09-03.png) | 17 | grid | cross-task image text bias heatmap | 三列任务对齐上层连线与下层热图 | `#FAAD91` `#FAD7C8` `#F97153` `#AF0A0A` |
| [07-03](figures/generation/07-03.png) | 18 | flow | diffusion denoising transformer conditioning | 水平串联残差块，条件从下方接入 | `#31586A` `#A7BAC7` `#D4F2FA` `#6C8A94` |
| [08-02](figures/generation/08-02.png) | 19 | columns | diffusion knowledge factorization model initialization | 两阶段虚线框分组，小模型和大模型分列 | `#F1D1CD` `#B2CF91` `#B88796` `#B20707` |
| [08-03](figures/generation/08-03.png) | 20 | rows | model zoo finetuning knowledge decomposition | 同一形状随路径变化，对比直接微调与分解 | `#F5EED3` `#AED9EC` `#8CA8B6` `#516D79` |
| [15-01](figures/structure/15-01.png) | 21 | graph | hierarchical graph aggregation multiscale | 层次金字塔与多尺度节点分组并列 | `#FEE384` `#FEF2CA` `#86774C` `#CEB76E` |
| [15-02](figures/structure/15-02.png) | 22 | grid | flexible linked axes multidimensional data | 六个小图比较轴线布置 | `#F9EFD0` `#F1D48F` `#D29170` `#D292AD` |
| [15-05](figures/structure/15-05.png) | 23 | pair | bridge map graph abstraction | 左地图右节点图，保留拓扑关系 | `#03D0F8` `#A5FC04` `#0182FF` `#AECBD6` |
| [15-06](figures/structure/15-06.png) | 24 | grid | node attribute encoding color position | 用矩阵和节点图对照编码方式 | `#CFF8E9` `#08B6B5` `#CDABB2` `#F6D2D2` |
| [15-07](figures/structure/15-07.png) | 25 | graph | hierarchical edge bundling | 从树到圆形布局，底排比较捆绑强度 | `#D2F3CD` `#B3D38C` `#ACAC53` `#72D14E` |
| [15-08](figures/structure/15-08.png) | 26 | graph | radial chord diagram edge bundling strength | 环外标签与环内弦线分离 | `#CEE9F4` `#92CDE7` `#51ADD1` `#0D92C5` |
| [15-09](figures/structure/15-09.png) | 27 | columns | node link adjacency matrix implicit representation | 同一对象并排切换三种表示 | `#3E83C2` `#02AEC7` `#D5EEF6` `#7593AD` |
| [30-01](figures/papers/30-01.png) | 28 | stack | time series anomaly detection cross scale reconstruction | 顶部放模型，底部按时间轴对齐曲线 | `#F8E7D4` `#93ACC8` `#E99D9B` `#6F8853` |
| [33-01](figures/papers/33-01.png) | 29 | poster | few-shot learning synthetic image text prompts | 上下分层展示样本与方法，斜线引出局部 | `#F0F2CA` `#EAB78C` `#6A89B6` `#AAC6E6` |
| [42-01](figures/papers/42-01.png) | 30 | poster | active domain adaptation sample selection | 顶部域偏移散点，下方框选采样过程 | `#F9EDD5` `#CCD6B1` `#B0C7E5` `#EC918D` |
| [54-01](figures/papers/54-01.png) | 31 | poster | latent retrieval memory consolidation | 两块彩色流程分层，中心细线串起检索与巩固 | `#A9C6CE` `#F0D1CE` `#529699` `#CAD892` |
| [88-01](figures/leon/88-01.png) | 32 | poster | time series forecast expert selection fusion | 上部路由框，下方按列排列预测曲线 | `#F8E7D5` `#EB95A7` `#5C9E74` `#E56F6B` |
| [92-01](figures/leon/92-01.png) | 33 | rows | irregular time series adaptive patching prediction | 左列串联预处理，右侧分行对齐分块与预测 | `#F7E7D8` `#BDE6CD` `#4FAC5B` `#69349A` |
| [93-01](figures/leon/93-01.png) | 34 | grid | time series pretraining corpus balancing | 左侧数据流程配右侧分布小图矩阵 | `#E6B4B2` `#333C56` `#B28F90` `#A65D58` |
| [96-01](figures/leon/96-01.png) | 35 | rows | spatiotemporal diffusion causal disentanglement imputation | 两层横向流程，彩色张量与掩码交替 | `#FCEFC9` `#EBB78C` `#BCA9D4` `#92DCD5` |
| [111-02](figures/leon/111-02.png) | 36 | pair | time series retrieval pretraining alignment | 左侧时间线分成两段，右侧显示下游分流 | `#E6D0B3` `#D3B671` `#BACBDB` `#8D4D4A` |
| [111-03](figures/leon/111-03.png) | 37 | flow | attention temporal retrieval encoder | 底部两端输入，中间交叉注意力，右方文字例子 | `#F9F1CF` `#B4D292` `#B7C9DC` `#394461` |
| [137-01](figures/leon/137-01.png) | 38 | columns | irregular sampling pretrained language model comparison | 三列同轴比较冻结和可训练层 | `#FCF3D3` `#D4CBB2` `#D5744E` `#E6AE4E` |
| [31-01](figures/papers/31-01.png) | 39 | poster | collaborative finetuning sequential recommendation | 上半编码与预测，下半散点及柱图验证 | `#FBF3D3` `#EB8777` `#9DD0C8` `#C9E4F3` |
| [41-01](figures/papers/41-01.png) | 40 | poster | cross scenario user interest reasoning | 流程图分层，下配面积图和环形图 | `#FBF1D1` `#8997E7` `#8B71AE` `#DA9997` |
| [48-01](figures/papers/48-01.png) | 41 | poster | context modeling recommendation debiasing | 中部多组折线与节点图并列 | `#EBD0CB` `#B5B3D3` `#C9908A` `#947BB6` |
| [50-01](figures/papers/50-01.png) | 42 | poster | multi interest encoding language model recommendation | 顶部共享主干，下部用色条跟踪序列 | `#F9ECD5` `#E8B2F8` `#EAB48C` `#94CBE7` |
| [51-01](figures/papers/51-01.png) | 43 | poster | preference decay discrete diffusion recommendation | 分行排时间曲线，热图强调扩散过程 | `#CDD4F1` `#6E79CB` `#D28F92` `#96AAED` |
| [68-01](figures/leon/68-01.png) | 44 | grid | federated recommendation personalized model merging | 上排并列模型矩阵，下排嵌入分布 | `#A9C9D9` `#D4E6F6` `#4679B0` `#699769` |
| [99-01](figures/leon/99-01.png) | 45 | flow | topology aware multimodal recommendation | 卡片分开图文输入、拓扑变换和输出 | `#FBF0D1` `#6E8AB4` `#B3C6DA` `#E8B291` |
| [117-02](figures/leon/117-02.png) | 46 | columns | optimal transport sample selection recommendation | 三大虚线区，中间上下对照两种训练 | `#CBD1B1` `#D7F0FC` `#365179` `#FCF6B5` |
| [136-01](figures/leon/136-01.png) | 47 | loop | dynamic recommendation fairness policy optimization | 红色更新线沿底部返回，用户反馈从上方进入 | `#A7C3E4` `#EAB4B2` `#4872B1` `#A92215` |
| [136-02](figures/leon/136-02.png) | 48 | loop | feedback loop recurrent cross-round user state update | 顶部反馈避开主路，上下比较更新前后的网络 | `#A7C2E4` `#E7C2B7` `#AC2418` `#4772B0` |
| [140-01](figures/leon/140-01.png) | 49 | stack | user preference behavior denoising | 上方说明偏好，下方两行历史行为作对照 | `#AFCAE8` `#F0D3CC` `#D0928E` `#AF514C` |
| [140-02](figures/leon/140-02.png) | 50 | pair | sequential recommendation preference filtering | 左右栏用相同物品图标显示筛选前后 | `#AECBE9` `#EED1CA` `#95A6B9` `#B1524C` |
| [143-01](figures/leon/143-01.png) | 51 | parallel | state space attention two stream fusion | 上状态空间下注意力，分支末端相加 | `#3370B8` `#B8C8E6` `#EEB6BB` `#7287B6` |
| [143-02](figures/leon/143-02.png) | 52 | flow | variable length sequence diversity modeling | 从底部序列分流向上，虚线框展开前馈层 | `#FAEAAA` `#516AA6` `#B8E8E6` `#85BD52` |
| [167-02](figures/leon/167-02.png) | 53 | rows | multimodal recommendation self supervised augmentation | 图文样本到增强算子，两行共享视觉符号 | `#A99653` `#7C89A5` `#725449` `#B4AC8E` |
| [66-07](figures/collections/66-07.png) | 54 | stack | multi teacher reasoning distillation alignment | 上半教师路径汇入输出，下方展开分布 | `#C7A5B4` `#A6708A` `#6D4B76` `#F1D3E2` |
| [153-01](figures/leon/153-01.png) | 55 | columns | chain of thought distillation augmentation filtering mixing | 师生两侧，中间三列操作，评测横跨底部 | `#FBF2CF` `#63B9F0` `#5268EE` `#C87958` |
| [153-02](figures/leon/153-02.png) | 56 | grid | reasoning reverse generation data augmentation | 四格变换居中，两侧标出起始和目标数据 | `#DDE8FB` `#CEB3AA` `#F5C54B` `#68AE5B` |
| [153-03](figures/leon/153-03.png) | 57 | grid | forward backward reasoning consistency filtering | 上下分区放正反推理，右列做一致性判断 | `#FBF1D2` `#27598D` `#F4C547` `#67AE5B` |
| [153-04](figures/leon/153-04.png) | 58 | rows | teacher verification student errors judge score filtering | 三条筛选路径共用左右问答卡片 | `#FCF3D2` `#D6CAB2` `#A89286` `#4A76CD` |
| [157-01](figures/leon/157-01.png) | 59 | pair | tensor decomposition probabilistic graphical models | 对照三阶和四阶图，用嵌套框标示共享变量 | `#ECCEB2` `#CCCFF3` `#B592B5` `#979EE8` |
| [157-04](figures/leon/157-04.png) | 60 | grid | matrix vector operations | 两行算式，颜色追踪矩阵与列向量 | `#8ED6F0` `#F7D9B6` `#CDEEF7` `#F1AA5D` |
| [157-05](figures/leon/157-05.png) | 61 | graph | Bayesian CP tensor factorization | 左侧文字说明，右侧纵排概率节点嵌框 | `#2F3132` `#AFB1B1` `#8E8F8F` `#5E6162` |
| [157-06](figures/leon/157-06.png) | 62 | graph | Bayesian augmented tensor decomposition | 一侧文字配另一侧分组节点与箭头 | `#707171` `#303132` `#AFB0B0` |
| [157-07](figures/leon/157-07.png) | 63 | graph | Bayesian temporal matrix factorization | 用两层概率图分开时间依赖与观测 | `#AFB0B0` `#303132` `#6E7070` |
| [157-10](figures/leon/157-10.png) | 64 | flow | global local trends time series | 上方色点序列分流，右侧矩阵与下方局部弧线对应 | `#F3B7B4` `#EE8A86` `#EA5953` `#542E2C` |
| [157-13](figures/leon/157-13.png) | 65 | rows | rolling time series forecasting | 右侧连续三行移动矩阵窗口和预测柱 | `#D5FBCF` `#F2B6B4` `#B5D1AF` `#B5918F` |
| [157-14](figures/leon/157-14.png) | 66 | columns | low rank tensor completion | 张量输入、算法和补全结果横排对齐 | `#B6D1AF` `#F6EDD2` `#4B70B1` `#B6CCE9` |
| [157-17](figures/leon/157-17.png) | 67 | flow | tensor factor matrix vector decomposition | 立方体与彩色窄条向量写成等式 | `#FCFACF` `#DAD8FA` `#EAB5B0` `#94B48B` |

## GNN

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [102-01](figures/leon/102-01.png) | 68 | poster | graph neural network topology mixture of experts | 左列节点示例，中列专家分流，右列分布对照 | `#91ACCD` `#EDCFB1` `#587AAC` `#C8D6EA` |
| [112-02](figures/leon/112-02.png) | 69 | graph | federated graph learning heterophily community partition | 顶排对照分区，下方客户端围绕服务器 | `#6E4A91` `#B4753B` `#F0D6B5` `#8F70AE` |
| [112-03](figures/leon/112-03.png) | 70 | parallel | federated node classification homophily heterophily | 三条客户端路径共享中央聚合列 | `#F5D3D3` `#AFD6E9` `#D2746F` `#96C8AA` |
| [160-01](figures/leon/160-01.png) | 71 | columns | evolving graph adaptive memory domain transfer | 左右分开记忆构建与更新，图快照沿底部排列 | `#EAB48C` `#F7E8D8` `#B8C7E4` `#B48E72` |
| [160-02](figures/leon/160-02.png) | 72 | pair | continual graph adaptation domain shift | 左边按时间演变的图网络，右边误差带曲线 | `#F7E7D8` `#E9B48D` `#AF8D75` `#ACB9CB` |
| [72-01](figures/leon/72-01.png) | 73 | poster | graph pruning subnetwork selection | 同形节点图成对比较剪枝，底部附热图 | `#EECDC6` `#B12918` `#B8C9E4` `#C39BA0` |
| [100-01](figures/leon/100-01.png) | 74 | flow | graph robustness multi target injection | 输入与修改后图并列，中央堆叠攻击模块 | `#6E8BB5` `#B3C8F5` `#F7E7D2` `#E6A971` |
| [166-01](figures/leon/166-01.png) | 75 | inset | graph clustering structural entropy unsupervised | 顶排主干配树形展开，下方分色解释邻接与嵌入 | `#FAEBD9` `#5474C6` `#EBB8BA` `#C9D3F0` |
| [166-05](figures/leon/166-05.png) | 76 | rows | graph clustering node embedding optimization | 三行复用编码器，虚线强调优化目标的区别 | `#F7E8D8` `#D5CBB3` `#948A70` `#675947` |
| [103-01](figures/leon/103-01.png) | 77 | rows | graph condensation multiscale training comparison | 左侧三条压缩路径，右侧曲线小图对齐 | `#CBD6EE` `#EBB2AD` `#D6706A` `#B0CE94` |
| [103-02](figures/leon/103-02.png) | 78 | columns | bidirectional graph condensation coarse fine | 左侧原图与分辨率，右侧三行显示缩放方向 | `#9292CF` `#CB362C` `#F2D0D1` `#EDA69C` |
| [103-03](figures/leon/103-03.png) | 79 | flow | graph reconstruction information bottleneck eigenvectors | 从左右图样贯穿多列矩阵和特征匹配 | `#EBD5C7` `#B3D2E5` `#AE2417` `#D78D73` |
| [27-01](figures/multimodal/27-01.png) | 80 | rows | multimodal graph prompting routing | 上方多路输入经路由汇合，下方展开节点与提示 | `#F8F2D0` `#C9DCEF` `#F4B0B4` `#4A536D` |
| [132-01](figures/leon/132-01.png) | 81 | grid | attributed graph language model structure optimization | 多栏图结构对齐文本，箭头串联树与节点簇 | `#D4E4F3` `#324966` `#738699` `#74CE6B` |
| [132-02](figures/leon/132-02.png) | 82 | columns | hierarchical encoding tree context construction | 蓝色栏头区分建树、优化和评估 | `#325D95` `#DDF0D3` `#718EB0` `#74CE6B` |
| [132-04](figures/leon/132-04.png) | 83 | flow | community clustering text node assignment | 从社区树到概率矩阵，末端回到树 | `#DCF0D2` `#6694CE` `#D52C1C` `#4A546C` |
| [150-01](figures/leon/150-01.png) | 84 | columns | graph token alignment instruction tuning | 左侧图文配对，中右两栏提示与训练样例 | `#FCFC56` `#4CA6C9` `#D75D58` `#F8F3D0` |
| [139-01](figures/leon/139-01.png) | 85 | inset | irregular multivariate forecasting graph variable patching | 左列自下而上编码，右侧分两层展开处理 | `#C3CEE9` `#FAECAD` `#B0A77C` `#93B3CB` |
| [76-01](figures/leon/76-01.png) | 86 | poster | temporal graph filtering patch prediction | 上下排列图簇、邻接矩阵与筛选细节 | `#F9EFD4` `#B5D7D8` `#AFCD95` `#EAB4B5` |
| [122-01](figures/leon/122-01.png) | 87 | rows | temporal community search subgraph pretraining | 顶排查询链连接下方虚线预训练区 | `#6879A5` `#A4B1CB` `#C57084` `#4D5873` |
| [138-01](figures/leon/138-01.png) | 88 | columns | urban multiscale temporal encoding location prediction | 左侧图例，中部层级编码，右列对照快慢变化 | `#F3EAD3` `#E9B28B` `#B2CF97` `#B6D0E3` |
| [138-02](figures/leon/138-02.png) | 89 | timeline | cross time neighbor sampling spatial propagation | 晨午夜三个面板汇到同一传播图 | `#F08E8E` `#B5C8D6` `#F9E686` `#F4ECD1` |
| [138-04](figures/leon/138-04.png) | 90 | pair | competition complementary relations dynamic graph | 左侧地图关系，右侧按时间对照有向边 | `#D3F2BA` `#AE8F37` `#4E6FB8` `#D6C78F` |
| [142-01](figures/leon/142-01.png) | 91 | flow | urban graph context fusion gated prediction | 虚线分栏展示聚合，底部另列门控路径 | `#FBF2D3` `#D2CDB1` `#6C96CD` `#CA936B` |
| [142-02](figures/leon/142-02.png) | 92 | grid | regional graph road connectivity spatial proximity | 多张底图对照边定义，右下柱图配图例 | `#C8EBC4` `#FBE695` `#476AA9` `#E98277` |
| [167-01](figures/leon/167-01.png) | 93 | flow | heterogeneous graph automated spatiotemporal contrastive learning | 多源数据在中间展开构图，右侧并列应用 | `#EAF5C6` `#AFC6E5` `#F4B9D7` `#778EA8` |
| [159-01](figures/leon/159-01.png) | 94 | columns | multi behavior recommendation meta transfer graph | 行为图到矩阵再到元网络，竖虚线分区 | `#708CAA` `#F9EDD2` `#A8B8CB` `#CC948E` |
| [109-01](figures/leon/109-01.png) | 95 | columns | medical graph city prescription modeling | 左侧图结构，中间方法，右栏集中展示结果 | `#D3EFF9` `#2C3551` `#8F91B3` `#96CBE6` |

## AI

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [16-08](figures/training/16-08.png) | 96 | parallel | visual reasoning reward advantage estimation | 上下路径以颜色区分奖励，底部嵌入曲线 | `#F2D0EA` `#CC6F92` `#E4FDBA` `#B3D4CE` |
| [169-08](figures/collections/169-08.png) | 97 | loop | visual question answering confidence evidence accumulation | 左侧样例，中间判断和回传，右侧证据池 | `#FCF1D1` `#B7C8EB` `#C9E5B6` `#7090CB` |
| [169-10](figures/collections/169-10.png) | 98 | rows | chain of visual thought tool use comparison | 上排两种基线，下排用彩色词元展示联合推理 | `#AACDE3` `#E69996` `#F7D267` `#4F512B` |
| [07-02](figures/multimodal/07-02.png) | 99 | rows | training inference missing modality pathology genomics | 按列对齐编码路径，下排弱化缺失模态 | `#CE848D` `#526778` `#9555A6` `#D4ADCC` |
| [18-05](figures/multimodal/18-05.png) | 100 | flow | fMRI text token alignment multi task | 左侧信号进入上下模型，右侧输出多任务 | `#F2AFB1` `#B5CFE6` `#F2E4CA` `#AFF26F` |
| [16-09](figures/structure/16-09.png) | 101 | parallel | enzyme adapter protein language model mixture of experts | 两条主干横向并列，下路拆分专家 | `#FCEAD3` `#C6D7EE` `#99B0D2` `#B5D2A9` |
| [28-02](figures/generation/28-02.png) | 102 | stack | conditional diffusion metasurface topology | 上层三维分解，下层色块序列演示生成 | `#FCEECE` `#F6987A` `#B3D3E7` `#B4928B` |
| [28-03](figures/generation/28-03.png) | 103 | inset | diffusion transformer topology generation | 左边竖向主干，右侧放大单个模块 | `#7CC2E1` `#CFEAF4` `#FEC192` `#F3D7C7` |
| [49-01](figures/papers/49-01.png) | 104 | poster | knowledge graph conversational recommendation | 上下流程串联图谱和对话，右下放柱图 | `#C2D4E7` `#F3D6B3` `#D9A69A` `#343987` |
| [59-01](figures/papers/59-01.png) | 105 | poster | ecommerce search gated multimodal fusion | 输入横排，下部三栏分色展开门控 | `#FDF3D1` `#C5CEF1` `#F2B5B3` `#A35451` |
| [40-01](figures/papers/40-01.png) | 106 | poster | medical entity prompting brain CT report generation | 左侧图像序列接中央文本生成，底排评测 | `#B0D0AD` `#F0D3CA` `#3A0D54` `#5B9671` |
| [65-01](figures/papers/65-01.png) | 107 | poster | hierarchical EEG encoding visual decoding | 深色横条分隔层级，右下曲线小图对比 | `#2D4576` `#FAEED3` `#CA6E69` `#A0BAFA` |
| [69-01](figures/leon/69-01.png) | 108 | rows | AI research scientific workflow | 多条横向示例按任务配色，图标区分环节 | `#F7F3CF` `#C9CFEE` `#B2BB68` `#EB726E` |
| [70-01](figures/leon/70-01.png) | 109 | grid | patient record representation cohort discovery | 圆角小面板按分析任务分组，底排矩阵 | `#F9EDD4` `#53B0EA` `#D2D9AB` `#9FCD63` |
| [71-01](figures/leon/71-01.png) | 110 | stack | cohort matching prediction explanation | 自上而下排流程与结果，下接解释区域 | `#8BB7DA` `#74B48B` `#F8F2D7` `#D57BBE` |
| [129-01](figures/leon/129-01.png) | 111 | grid | protein language model representation prediction generation | 左右分组复用蛋白和网络图标，底部横跨评测 | `#D3B0AD` `#F7D979` `#C7D3E8` `#F6EBCD` |
| [129-02](figures/leon/129-02.png) | 112 | grid | protein structure function sequence translation | 四格同向排布，比较不同输入和输出 | `#F9DA79` `#F3C3B8` `#6D93AF` `#B0CAD3` |
| [156-02](figures/leon/156-02.png) | 113 | columns | cohort sampling integration analysis | 左列人群图标和样本，右列纵向统计图 | `#E5CDC4` `#E79849` `#ACCCD1` `#5AB1AA` |
| [168-01](figures/leon/168-01.png) | 114 | grid | adaptive deep brain stimulation evaluation | 脑图和环图分置上方，下方对齐信号与点阵 | `#D2A4CA` `#F2C58A` `#E5823C` `#AE8B94` |
| [147-01](figures/leon/147-01.png) | 115 | loop | CAD program review feedback correction | 中央代码对照，两侧零件图示反馈前后 | `#FDF1CF` `#76E9F3` `#4D7A8E` `#6D8B4E` |
| [147-02](figures/leon/147-02.png) | 116 | grid | CAD review data collection error feedback annotation | 四格分开采集、错误修改、标注与评测 | `#4B8498` `#FDF1D0` `#8CACB6` `#68A95C` |
| [147-04](figures/leon/147-04.png) | 117 | columns | CAD encoder review training stages | 三段重复视觉编码器，用连线标明监督来源 | `#FCEFD1` `#52ABB5` `#72DCE6` `#D7CFAC` |

## Agent

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [66-01](figures/collections/66-01.png) | 118 | columns | agent teacher intervention rollout advantage estimation | 左列分叉轨迹，中部公式映射，右列蒸馏 | `#D2E2F3` `#B16F4D` `#91AECE` `#D1AA93` |
| [66-03](figures/collections/66-03.png) | 119 | grid | long horizon planning decision compression | 多栏上下比较决策粒度和性能曲线 | `#EECECB` `#8B5048` `#6C6585` `#AC7672` |
| [66-04](figures/collections/66-04.png) | 120 | rows | agent skill annotation online self distillation | 上面预热，下面教师与学生之间画回路 | `#FCF5DB` `#B5CAD7` `#72578E` `#2F4A88` |
| [67-01](figures/collections/67-01.png) | 121 | inset | key step selection self distillation trajectory | 左侧轨迹图例，右侧按阶段放大筛选过程 | `#664E85` `#A38FBB` `#416959` `#AE716E` |
| [67-02](figures/collections/67-02.png) | 122 | rows | trajectory diagnosis stepwise reinforcement learning | 顶排冷启动，底排诊断与更新相连 | `#C76B6E` `#ADCCD0` `#BD8D39` `#6D93B7` |
| [67-04](figures/collections/67-04.png) | 123 | grid | multi perspective teacher credit assignment | 教师汇合后分栏对照信用与曲线 | `#AEADD0` `#6C7390` `#D7C8AC` `#38496A` |
| [67-05](figures/collections/67-05.png) | 124 | columns | agent loop persistent consistency self distillation | 左侧交互回路，中层三行，右侧奖励汇总 | `#F7E6D9` `#ADB2D0` `#3A568E` `#7289B1` |
| [67-06](figures/collections/67-06.png) | 125 | columns | GRPO warm start hindsight hidden state alignment | 三栏用相同边框划分预热、联合训练和对齐 | `#D7EFFC` `#90ADD2` `#4CA3AF` `#3665B4` |
| [67-07](figures/collections/67-07.png) | 126 | grid | group reflection policy self distillation | 左边轨迹分组，右边上下两段对照训练 | `#F3CECC` `#D6918C` `#B7C8DD` `#F0CD76` |
| [134-01](figures/leon/134-01.png) | 127 | grid | agent action reflection policy update | 左列状态图对应右列文本案例，底排策略循环 | `#FFF7E1` `#C4D5EC` `#E9B38E` `#8997B0` |
| [134-02](figures/leon/134-02.png) | 128 | loop | environment belief policy update | 顶层环境和信念框互联，底部按行解释反思 | `#B7C7E4` `#8C98B3` `#F6D2CD` `#D1362B` |
| [152-01](figures/leon/152-01.png) | 129 | inset | hierarchical policy actor critic offline reinforcement learning | 主框上下拆分高低层，右上展示环境回路 | `#77A89D` `#D4EEF7` `#86A6D9` `#AFCECE` |
| [152-02](figures/leon/152-02.png) | 130 | timeline | high level planner low level executor task decomposition | 纵向子任务对齐右侧编号指令，表情显示结果 | `#DD8346` `#4F71BA` `#A5C98C` `#D0E3F8` |
| [36-01](figures/papers/36-01.png) | 131 | poster | hierarchical memory retrieval augmented generation | 上方分色记忆块，下方环形检索与更新 | `#EAB6BA` `#B5D597` `#95DCD5` `#D29091` |
| [47-01](figures/papers/47-01.png) | 132 | poster | agent specialization collaborative initialization | 上半角色与分工示意，底部并列表格 | `#FEF9E0` `#A5CDAA` `#B9D7F6` `#747BBC` |
| [53-01](figures/papers/53-01.png) | 133 | poster | automatic multi-agent system construction configuration | 顶部彩色阶段串联，下方树状团队与候选区 | `#A9D595` `#B0C6EA` `#559DA2` `#EEF7C5` |
| [78-01](figures/leon/78-01.png) | 134 | poster | multi agent misinformation detection correction | 角色网络居中，两侧分区标示错误和纠正 | `#F5DB9C` `#8FAFCA` `#B56F6D` `#A6BD90` |
| [79-01](figures/leon/79-01.png) | 135 | rows | vision language agents localization social graph | 上下两组网络快照配左右解释 | `#F4D7E3` `#868CA6` `#B0B6D5` `#E16F56` |
| [80-01](figures/leon/80-01.png) | 136 | poster | multi agent hierarchical memory trajectory retrieval | 不同颜色的记忆层由竖向连接贯通 | `#DAE8FB` `#F1C694` `#76A899` `#A7C9B8` |
| [81-01](figures/leon/81-01.png) | 137 | columns | multi agent experience reuse task comparison | 三栏重复任务、团队和经验槽 | `#DDD2B6` `#385074` `#BAB090` `#D7E8F8` |
| [83-01](figures/leon/83-01.png) | 138 | poster | trajectory analysis multi agent location prediction | 地图轨迹与预测案例分列，底部文字说明 | `#83D173` `#F4EAD5` `#5B9671` `#C36165` |
| [151-01](figures/leon/151-01.png) | 139 | columns | expert agent task delegation | 顶部问题分派至四栏专家，用同色头像分组 | `#E4D1C4` `#AEC8DF` `#9A7A47` `#FAEB5A` |
| [151-02](figures/leon/151-02.png) | 140 | columns | expert alignment collaboration team scaling | 角色清单、协作关系与规模柱图并列 | `#C3D6ED` `#59AEEE` `#F7CB50` `#7BB972` |
| [170-02](figures/collections/170-02.png) | 141 | loop | multi-agent video sampling mutual scoring peer review | 上排并行抽帧，下排交叉评分，淘汰后回到采样 | `#DAF1D0` `#918E6D` `#C9B096` `#779DAD` |
| [170-05](figures/collections/170-05.png) | 142 | loop | dual memory tool creation experience evolution | 三条横带，正向执行与反向更新夹住两类记忆 | `#B68DB1` `#52518E` `#8F508F` `#AECDA9` |
| [29-01](figures/papers/29-01.png) | 143 | poster | multimodal graph retrieval agent dynamic memory | 右上双图网络映射，多组柱图放底部 | `#F9E9D4` `#BAE5F6` `#D6B657` `#E94435` |
| [61-01](figures/papers/61-01.png) | 144 | stack | survey writing dynamic planning retrieval | 提纲树配动态搜索轨迹，下方并列证据卡 | `#F3D7B1` `#A8514C` `#84ADEF` `#D4B18E` |
| [120-01](figures/leon/120-01.png) | 145 | grid | retrieval augmented agent search pretraining | 上排遮挡预测，左下分阶段训练，右侧搜索案例 | `#F0E8C7` `#EBB48A` `#2D3952` `#A5B9D1` |
| [124-01](figures/leon/124-01.png) | 146 | grid | agent methodology benchmark application taxonomy | 四块分色目录，用图标压缩方法分类 | `#FCF4D9` `#ACD2D6` `#EFD892` `#B0CF91` |
| [124-02](figures/leon/124-02.png) | 147 | rows | agent security privacy social impact | 三条分类带，图标居中短标签在下 | `#F8E7D9` `#D18751` `#E6B58E` `#AD9888` |
| [124-03](figures/leon/124-03.png) | 148 | columns | agent evaluation benchmark dataset tool taxonomy | 基准与工具左右分列，类别按行对应 | `#8DAF6E` `#EAF6D6` `#B9D3A6` `#756A53` |
| [125-01](figures/leon/125-01.png) | 149 | loop | web agent perception planning reasoning execution icons | 上下比较人工与代理操作，图标拆开感知到执行 | `#9BBD4E` `#69853C` `#758BB0` `#B7C5D9` |
| [125-02](figures/leon/125-02.png) | 150 | grid | webpage understanding perception reasoning action | 查询横跨顶部，网页解析和执行步骤分块 | `#B5D2AC` `#95ACCB` `#8EB370` `#F1D2CB` |
| [125-03](figures/leon/125-03.png) | 151 | columns | web agent data preparation staged training | 按列拆开预训练与微调，竖排状态箭头 | `#D3B76C` `#E6D8AF` `#94AAC8` `#8EB371` |
| [130-01](figures/leon/130-01.png) | 152 | hub | scientific discovery human feedback experiments | 多个专家围绕调度核心，下排展开实验 | `#D8776A` `#CB86F6` `#D8B0AD` `#ACCF74` |
| [130-02](figures/leon/130-02.png) | 153 | rows | scientific agent task roles application | 横向标题条分隔案例，中央排列角色清单 | `#2D5B79` `#5771EA` `#6B8797` `#B1D1F0` |
| [170-01](figures/collections/170-01.png) | 154 | loop | desktop GUI tool use loop detection reflection | 左工具组右反思模块，共用上方调度器，右栏列环境 | `#FCE6D7` `#CEB7AC` `#F8CE6A` `#722E68` |
| [170-04](figures/collections/170-04.png) | 155 | hub | shared memory evidence retrieval outline planning report writing | 共享记忆库居中，左右各有规划与写作回路 | `#FDEDD3` `#D4CBB2` `#4F8D73` `#B3332E` |
| [66-02](figures/collections/66-02.png) | 156 | columns | clinical evidence sequential diagnosis deferral | 三列对齐证据、推理过程和决策 | `#CFB5AB` `#94B6AC` `#F4E4D5` `#B1887A` |
| [66-08](figures/collections/66-08.png) | 157 | loop | molecular optimization agent multi turn rollout reward | 彩色轨迹横穿中心，策略更新箭头从下返回 | `#F2ABA7` `#B3D1F6` `#F5DBCD` `#B58C8B` |
| [66-09](figures/collections/66-09.png) | 158 | hub | fabric sensing smart home control human feedback | 房间图居中，周围分色框解释感知与控制 | `#DBD2B8` `#DA6A51` `#244553` `#2E9786` |
| [104-01](figures/leon/104-01.png) | 159 | pair | room expert training image goal navigation | 左右分开专家训练和导航，图像列接特征块 | `#F6D6DE` `#CAE1B9` `#B3AB92` `#8E6E51` |
| [104-02](figures/leon/104-02.png) | 160 | inset | image goal room matching navigation | 大场景叠加位置标记，左侧候选图用虚线指向房间 | `#F6ECCE` `#CCB8A8` `#988873` `#F5DA79` |
| [135-01](figures/leon/135-01.png) | 161 | rows | forward backward task planning reasoning comparison | 正反两排以相反顺序展示合成步骤 | `#F4D0CD` `#6D5135` `#D7726C` `#72F2F3` |
| [135-02](figures/leon/135-02.png) | 162 | grid | subgoal decomposition planning feedback revision | 上方树状分解，下方横向比较修订前后 | `#FCF1D5` `#AACFB6` `#459357` `#2F6DB5` |
| [135-03](figures/leon/135-03.png) | 163 | tree | hierarchical resource dependency crafting route | 左侧彩色树干连至各行资源配方 | `#50A3F9` `#E9B04E` `#836CE8` `#ED8276` |
| [170-03](figures/collections/170-03.png) | 164 | timeline | 3D scene arrangement planning execution evaluation | 上方场景序列，下方分成规划、求解与校验 | `#F9F2D6` `#A8B491` `#9B85BD` `#E6BC29` |
| [44-01](figures/papers/44-01.png) | 165 | poster | agent workflow graph generation evaluation | 多种团队拓扑并排，评测置于右下 | `#D4E7FA` `#F2CDCC` `#A67198` `#8A8AC9` |
| [66-05](figures/collections/66-05.png) | 166 | rows | agent interaction trajectory defense training | 采集循环置顶，下方两阶段训练用奖励色块串联 | `#F2DCBD` `#BCD4E6` `#4F70B8` `#8998AE` |
| [66-06](figures/collections/66-06.png) | 167 | pair | agent memory risk assessment safety | 左半记忆读写，右半上下对照优化阶段 | `#FAE9CC` `#75B8A6` `#CAB492` `#6D7090` |
| [67-03](figures/collections/67-03.png) | 168 | columns | agent safety rule evolution policy optimization | 中间演化规则，左右放环境与策略学习 | `#D5E8F5` `#708998` `#CDABB6` `#95AFC9` |
| [77-01](figures/leon/77-01.png) | 169 | poster | agent safety evaluation feature identification | 上部按风险分层，下部头像网络与评估柱图对照 | `#73ABC8` `#D0E5F0` `#E8CCB1` `#A488AE` |
| [161-01](figures/leon/161-01.png) | 170 | pair | recommendation normal anomalous dialogue comparison | 左右两列聊天气泡，以颜色标记变化词 | `#748BB1` `#8EAE74` `#F1CA8D` `#F8EAD0` |
| [161-02](figures/leon/161-02.png) | 171 | flow | recommender robustness evaluation | 顶部统一提问，中间横向步骤，底边配图例 | `#F4D6D2` `#A9CF8B` `#AD2417` `#D6AEAA` |
| [164-01](figures/leon/164-01.png) | 172 | tree | language model deployment safety taxonomy | 底部单一根节点展开彩色路径，顶部横列分类 | `#2E4E6C` `#549A98` `#C3B054` `#C95A44` |
| [164-02](figures/leon/164-02.png) | 173 | grid | agent tool memory interaction safety | 左侧角色图标纵排，右侧按组件分组 | `#F5C246` `#73A738` `#F3EBCD` `#499DEC` |
| [164-03](figures/leon/164-03.png) | 174 | hub | agent architecture memory tool evaluation | 中央组件嵌套框，外侧放评测与环境 | `#DBE7F9` `#FCF4C9` `#A8CBF7` `#D7B4AF` |
| [164-08](figures/leon/164-08.png) | 175 | columns | environment interaction risk mitigation | 左列环境图标，中间动作分叉，右侧分色风险卡 | `#DDE8FB` `#778AAB` `#2250E7` `#D0341D` |

## VLA

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [21-01](figures/training/21-01.png) | 176 | pair | vision language action robot subgoal prediction | 左侧重复时间块比较方法，右侧展示实际推理 | `#0C906B` `#FCF1CC` `#F4BA95` `#7BBAA9` |
| [21-02](figures/training/21-02.png) | 177 | loop | VLA robot action generation hindsight foresight | 上历史帧下动作预测，右边放大联合专家 | `#FDECCD` `#C3B3D4` `#CEEEF8` `#6BAC99` |
| [18-02](figures/training/18-02.png) | 178 | parallel | latent student reward action prediction distillation | 上下对齐师生词元，右侧展开动作头 | `#DBE8FD` `#FEF2CC` `#92ABCB` `#FB9899` |
| [67-08](figures/collections/67-08.png) | 179 | grid | robot failure attribution tool improvement | 多块反馈环路居中，底部连续机器人帧 | `#CF864B` `#EACCAF` `#6C8FB2` `#ACC8D7` |
| [67-09](figures/collections/67-09.png) | 180 | grid | robot simulator trajectory policy training | 左列场景构建，右侧四块流程，底部应用条 | `#F9E9D7` `#748AB1` `#A9B5D2` `#B6A98F` |
| [23-01](figures/multimodal/23-01.png) | 181 | parallel | action anticipation two-stream interaction verb noun | 动词与名词路径上下对齐，交互点单独跨接 | `#FCEDCF` `#F5B585` `#D1F1F6` `#ADD592` |
| [23-02](figures/multimodal/23-02.png) | 182 | rows | visual prompt verb noun prototypes | 上排图文编码，下排聚类和原型生成 | `#F7CEAD` `#D3F4F3` `#AFD593` `#F7D869` |
| [V01-123](video-frames/01/123s.png) | 183 | inset | PAR-VLA architecture palette | 整图居中，配色样本和色值置于下方 | `#FCECCE` `#F5B484` `#ACD58F` `#ABB7CB` |
| [V01-008](video-frames/01/008s.png) | 184 | inset | cross attention two decoders | 左侧局部框选跨支路注意力，右侧引文强调 | `#FDF2DB` `#FCDD8D` `#6D4BBA` `#2C344C` |
| [V01-017](video-frames/01/017s.png) | 185 | inset | visual feature encoder frame history | 左端突出视频帧输入，旁边保留邻接编码块 | `#F9D2B6` `#2C344C` `#7554B9` `#B6A4DA` |
| [V01-022](video-frames/01/022s.png) | 186 | inset | verb decoder attention | 放大动词通路并弱化其他模块，右配短引文 | `#FCEBD2` `#9178C8` `#D7CAB3` `#6D4BB9` |
| [V01-027](video-frames/01/027s.png) | 187 | inset | joint prediction head noun verb | 上下对齐两个预测头，右侧并列输出说明 | `#FDF3DB` `#8B6FC5` `#2C334C` `#EF929D` |
| [V01-060](video-frames/01/060s.png) | 188 | inset | prototype encoder verb noun | 缩略全图标出双路编码位置，关键短语高亮 | `#FADB8D` `#FCF1D1` `#6B47B7` `#2C344C` |
| [V01-063](video-frames/01/063s.png) | 189 | pair | visual tokens text prompt alignment | 左边原图局部，右边单独列图文对齐机制 | `#F5B683` `#F9D3B6` `#B6CDEB` `#8E73C7` |
| [V01-069](video-frames/01/069s.png) | 190 | pair | grouped class prototypes clustering | 左侧全图定位，右侧两行平行聚类 | `#F9EDCF` `#2D344D` `#B7AA93` `#6E4BB9` |
| [V01-079](video-frames/01/079s.png) | 191 | inset | observed feature prototype selection | 突出从观测帧到原型的局部箭头 | `#F8D2B6` `#F6B583` `#B4CAE9` `#8B70C7` |
| [V01-085](video-frames/01/085s.png) | 192 | inset | temporal positional encoding multi head attention | 时间编码张量与注意力层同框，引文置右 | `#FCF2D0` `#FADC8C` `#633DB3` `#2C344C` |
| [V01-091](video-frames/01/091s.png) | 193 | inset | noun decoder feature sequence | 左侧框选名词通路，右侧文字解释特征 | `#FDF1CF` `#FBDC8C` `#9177C8` `#6D49B9` |
| [V01-093](video-frames/01/093s.png) | 194 | inset | branch merge matrix addition | 加号放在支路交点，旁边对照论文段落 | `#FDF2DA` `#2B334B` `#D9CBB5` `#8B96AF` |
| [V01-099](video-frames/01/099s.png) | 195 | inset | noun features verb decoder cross attention | 沿彩色路径追踪名词线索到动词头 | `#FDEFD8` `#8D72C6` `#2C344C` `#D8CBB4` |

## CV

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [11-01](figures/multimodal/11-01.png) | 196 | parallel | RGB thermal infrared temporal fusion dynamic query | 上排双路融合，下排分色放大两个模块 | `#F2D0ED` `#F6C6AE` `#B0D2ED` `#301770` |
| [12-03](figures/multimodal/12-03.png) | 197 | rows | cooperative vehicle selection map feature fusion | 上方选择车辆，下方多路特征经交叉注意力汇合 | `#D3E9F4` `#D9A6B0` `#92AECF` `#C36E7C` |
| [16-05](figures/multimodal/16-05.png) | 198 | columns | RGB event graph multimodal dataset encoder | 左侧构图、中间问答卡、右侧双编码器 | `#E2F2FF` `#D0AFD5` `#9170CF` `#FDBA74` |
| [16-07](figures/multimodal/16-07.png) | 199 | flow | multiview 3D point cloud spatial clustering | 竖排多视图依次变成格点、点云与语言输入 | `#FFEAA9` `#D3B18F` `#D5F1D2` `#8AAC74` |
| [17-01](figures/training/17-01.png) | 200 | columns | remote sensing spectral spatial prompt fusion classification | 多源输入并排进入提示矩阵，右框细分微调 | `#FEF1CC` `#ABE9E4` `#91ABDA` `#D1D8B1` |
| [74-01](figures/leon/74-01.png) | 201 | poster | 3D gaussian context compression | 分层说明高斯参数和编码器，彩色球体对应码流 | `#EECDB2` `#B0CF95` `#95AAD5` `#A72C34` |
| [84-01](figures/leon/84-01.png) | 202 | poster | image point cloud registration adaptive matching | 上下两级分色背景对齐图像与点云特征 | `#EBF8D8` `#F3A879` `#FBFB06` `#4C916D` |
| [87-02](figures/leon/87-02.png) | 203 | poster | point cloud self supervised structural encoding | 按行分开点云样本、编码与内部算子 | `#FCF0D3` `#C4D7ED` `#D98251` `#7BA951` |
| [97-01](figures/leon/97-01.png) | 204 | poster | dynamic 3D gaussian motion trajectory spline | 中央轨迹曲线与两侧输入和输出帧对应 | `#F4D9C3` `#BEDDE6` `#A79178` `#4E5131` |
| [98-01](figures/leon/98-01.png) | 205 | poster | global local motion decomposition dynamic gaussian | 主流程以浅色框分组，下方展示多帧差异 | `#FAF7D1` `#708BAF` `#D3D2AF` `#A8B7D0` |
| [169-11](figures/collections/169-11.png) | 206 | columns | fine grained visual recognition uncertainty reranking | 左右两个系统之间用分数柱和不确定性连接 | `#8DD872` `#F6B7D6` `#91ADD3` `#3C7B24` |
| [26-01](figures/multimodal/26-01.png) | 207 | inset | compressed sensing repeated multistage reconstruction backbone | 顶部重复块与下方细节按色匹配 | `#FBE5D5` `#BEEAF8` `#A8ABED` `#FDE89B` |
| [12-02](figures/training/12-02.png) | 208 | pair | retrieval dataset distillation unified denoising | 左右分开蒸馏与去噪，模型下方附分布图 | `#FBE4D8` `#EEB594` `#2F4B73` `#5573AF` |
| [05-02](figures/generation/05-02.png) | 209 | columns | video inpainting diffusion transformer expert sampling | 原图与遮罩跨列复用，训练和采样分区 | `#FAE5D7` `#A12C93` `#CF9473` `#D0B8A9` |
| [18-01](figures/generation/18-01.png) | 210 | rows | video diffusion motion token selection | 上层帧带，中间选择器，底部斜纹指示剔除 | `#D2E4F9` `#FDEFCD` `#CBA6B9` `#FBD76D` |
| [24-01](figures/multimodal/24-01.png) | 211 | rows | latent query grounding segmentation alignment | 对齐多种查询路径，右侧逐行并列分割效果 | `#FDF9D1` `#B6DDEF` `#D50301` `#C895B0` |
| [24-02](figures/multimodal/24-02.png) | 212 | rows | interpretable reasoning segmentation mask | 上排推理到分割，下排放大词元映射和解码 | `#CBEAF5` `#FEF3CC` `#FD9990` `#93A9B4` |
| [24-03](figures/multimodal/24-03.png) | 213 | flow | codebook concept tokens mask head | 色块逐级通过算子，末端分成两路预测 | `#CFE8FC` `#FB9C93` `#FCEBD0` `#966C55` |
| [25-01](figures/multimodal/25-01.png) | 214 | columns | scene graph feature decoupling iterative refinement | 图文输入到两路特征，中部交互，右栏迭代 | `#FEEDD1` `#D6C9B3` `#786B58` `#8897B4` |
| [25-02](figures/multimodal/25-02.png) | 215 | rows | open vocabulary scene graph baseline comparison | 上下基线对照，末端节点用叉勾标注关系 | `#FBEFD3` `#B48B74` `#ADD58E` `#D2B1AB` |
| [06-02](figures/multimodal/06-02.png) | 216 | parallel | video retrieval frame clip attention inset branch | 帧、片段、文本横向对齐，右列分解采样与注意力 | `#A8D6AA` `#FCEDB1` `#D2EFF8` `#B48F8F` |
| [06-03](figures/multimodal/06-03.png) | 217 | columns | text video retrieval failure example comparison | 左列用红绿框比较检索帧，右侧两种学习方案 | `#FDF0AF` `#C9EBF5` `#9CC5F8` `#0BA953` |
| [V04-096](video-frames/04/096s.png) | 218 | inset | video retrieval architecture palette | 全图下放六个带色值的色点 | `#A7D5A8` `#FBECB1` `#D1EFF8` `#92C6EC` |
| [V04-007](video-frames/04/007s.png) | 219 | inset | retrieval text query input | 局部保留文本输入列，其余淡化 | `#CAE7CD` `#FBF0AF` `#2A126D` `#ECB4B8` |
| [V04-011](video-frames/04/011s.png) | 220 | inset | video input frame branch features | 左侧高亮视频与帧级特征，右侧解释 | `#FCEDD1` `#2C126F` `#CDACAA` `#C4D7F1` |
| [V04-025](video-frames/04/025s.png) | 221 | pair | local similarity retrieval failure | 左图展示模型位置，右图并排放检索反例 | `#FBEDCC` `#CBEBF6` `#A8D4A8` `#FBE68B` |
| [V04-035](video-frames/04/035s.png) | 222 | pair | multiple instance learning matching | 主图配独立漏斗式匹配小图 | `#FCEEAF` `#A8D4A9` `#99C4F6` `#D0EDF7` |
| [V04-048](video-frames/04/048s.png) | 223 | pair | global modeling before matching | 淡化主图并强调右侧全局匹配模块 | `#FBEEAF` `#D2F0F6` `#9AC4F6` `#2A126C` |
| [V04-055](video-frames/04/055s.png) | 224 | pair | global semantic registers generation | 左侧色条定位嵌入，右侧缩略图保留上下文 | `#CFF3F6` `#FAF0CF` `#A8D3A9` `#2B136D` |
| [V04-057](video-frames/04/057s.png) | 225 | pair | initial register sampling | 左侧选中竖列，右侧复现完整采样链 | `#D6F0F9` `#F3D1CD` `#CD8990` `#2B136E` |
| [V04-060](video-frames/04/060s.png) | 226 | pair | truncated diffusion module | 用淡青底强调扩散步骤，保留全局定位 | `#D0F6F5` `#F3D0CD` `#2A136D` `#CC8C91` |
| [V04-063](video-frames/04/063s.png) | 227 | pair | optimal global registers | 全局寄存器置顶，与初始行纵向对照 | `#D2F4F6` `#2B116E` `#F0D1CB` `#FAE694` |
| [V04-067](video-frames/04/067s.png) | 228 | graph | text semantic structure learning | 局部放大词节点间的虚实连接 | `#CEEBFC` `#FDF0AF` `#2B136E` `#6D7192` |
| [V04-071](video-frames/04/071s.png) | 229 | inset | textual perturbation sampler | 并排展示采样模块与扰动后的语义图 | `#D0F1F8` `#2B136E` `#FCF0AF` `#938FB3` |
| [V04-077](video-frames/04/077s.png) | 230 | inset | asymmetric attention mask | 右侧分块矩阵放大可见区域，左侧定位模块 | `#FEE888` `#D8EDD0` `#2B136D` `#59448F` |
| [V04-081](video-frames/04/081s.png) | 231 | pair | query embeddings dual similarity | 两条输入在乘积点汇合，配右侧公式 | `#CAE7CC` `#2B126D` `#B2AFD2` `#664F95` |
| [38-01](figures/papers/38-01.png) | 232 | poster | lifelong person reidentification prototype alignment | 分层画出行人样本与原型，底部圆图对比 | `#778AA4` `#EFCCB2` `#BCD1E9` `#3D577A` |
| [43-01](figures/papers/43-01.png) | 233 | poster | backward compatible reidentification retrieval | 多条行人特征流程上下对齐，锁标志标示冻结 | `#FAF3D3` `#EAA9A8` `#A6C2E3` `#BBD591` |
| [57-01](figures/papers/57-01.png) | 234 | poster | representative image text token prompt mining | 左侧编码，中央词元提取，右下嵌入云图 | `#EFCFB0` `#95AAD8` `#D5D67A` `#E9A54F` |
| [60-01](figures/papers/60-01.png) | 235 | poster | long tail vision language dynamic prompt routing | 多行路由链下接分布与柱图 | `#EEEFCC` `#EFB38B` `#ABB8D8` `#48629C` |
| [62-01](figures/papers/62-01.png) | 236 | poster | CLIP sample separation defense | 上部并行路径，下方分面展示散点和曲线 | `#CBD4EF` `#EC716C` `#FBE8A5` `#8CBA88` |
| [75-01](figures/leon/75-01.png) | 237 | poster | semi supervised person reidentification prototype evolution | 上层行人框架，下层多时期原型分布 | `#EAD6C5` `#A65754` `#5A9570` `#A3BAE4` |
| [94-01](figures/leon/94-01.png) | 238 | grid | multimodal forgery image detection benchmark | 环形分类图、样本拼图和雷达图并排 | `#B2CEE7` `#EFCCC9` `#708DB9` `#E4B379` |
| [63-01](figures/papers/63-01.png) | 239 | poster | referring expression segmentation disentanglement | 竖向分开编码和解码，底部颜色对应模块 | `#78AAD5` `#D5ECED` `#AC91C7` `#B5CF9B` |
| [64-01](figures/papers/64-01.png) | 240 | rows | unpaired image dehazing frequency diffusion | 输入输出图对齐，不同频段沿横向展示 | `#4D8F85` `#F9F0D0` `#F1B390` `#B88F89` |
| [46-01](figures/papers/46-01.png) | 241 | poster | story character customization visual consistency | 上面按行对照连续场景，下面放生成细节 | `#FAECD4` `#916E52` `#6E4C31` `#AF928A` |
| [58-01](figures/papers/58-01.png) | 242 | poster | multiple choice visual option generation semantic consistency | 按列分色步骤，复用题目卡片与小图 | `#F8E9D6` `#A5C7B3` `#8FAB70` `#6F6CE8` |
| [73-01](figures/leon/73-01.png) | 243 | poster | streaming video understanding realtime | 顶端胶片带对齐下方时序和注意力热图 | `#95ABD3` `#CBDCB7` `#F7D977` `#6E8E50` |
| [90-01](figures/leon/90-01.png) | 244 | flow | video language alignment spatiotemporal graph transformer | 左端堆叠帧，中间时空块，右端两级图对齐 | `#EFCDB1` `#C3D6ED` `#86ABD4` `#8CB466` |
| [91-01](figures/leon/91-01.png) | 245 | grid | partial video retrieval text suppression | 四格比较检索策略，用虚线突出关键片段 | `#829268` `#C896A7` `#A95A74` `#B6C5D9` |
| [101-01](figures/leon/101-01.png) | 246 | flow | spatiotemporal experts zero shot action recognition | 从帧块分解到多条专家路径，底部补局部图 | `#C5D7EC` `#6F8AB4` `#EECDAE` `#B2CE96` |
| [128-01](figures/leon/128-01.png) | 247 | columns | video anomaly reasoning perception cognition | 两阶段并排，底部用颜色链说明推理步骤 | `#FBF4D9` `#AECBE6` `#F5D78A` `#B39032` |
| [128-02](figures/leon/128-02.png) | 248 | grid | video anomaly taxonomy chain of thought training | 圆形分类树、推理气泡和雷达图拼排 | `#EDC9C8` `#B0D8A9` `#98B1D1` `#F4E692` |
| [128-03](figures/leon/128-03.png) | 249 | columns | reasoning instruction tuning weakly supervised reinforcement learning | 左列样例，右侧按环节拆开奖励和损失 | `#ECB28F` `#F8E9D8` `#AAD3F0` `#AD8D74` |
| [128-04](figures/leon/128-04.png) | 250 | grid | frame caption global local perception video reasoning | 六格以编号和浅色区分感知与推理 | `#FBF3D8` `#F8D875` `#C9D5EB` `#AFCD94` |
| [169-04](figures/collections/169-04.png) | 251 | inset | video token compression optimal transport | 两层帧内帧间聚合，右侧用代价矩阵解释匹配 | `#F5D4D5` `#ADD4B1` `#EAB292` `#554733` |
| [82-01](figures/leon/82-01.png) | 252 | poster | visual prompt object detection transformation | 两列变换配不同底色，下方并排样本阵列 | `#FBF1D1` `#6B6EAC` `#30306E` `#8C502B` |
| [85-01](figures/leon/85-01.png) | 253 | poster | exemplar free incremental detection task arithmetic | 顶底两排检测结果夹住模型和向量图 | `#FEF3D3` `#D2EDFB` `#6EDAF8` `#6B778F` |
| [86-01](figures/leon/86-01.png) | 254 | poster | source free occlusion aware segmentation | 流程下方按行对照可见区域与掩码 | `#718C36` `#5680B0` `#77437B` `#CDE3F8` |
| [95-01](figures/leon/95-01.png) | 255 | parallel | infrared visible detection decoupled transformer | 左侧冷暖两组分层特征并入右端长序列 | `#FAF1D0` `#DCBBB4` `#796599` `#E5A871` |
| [123-01](figures/leon/123-01.png) | 256 | flow | remote sensing continual multimodal perception | 多时期图像入双路编码器，右边分出三个任务 | `#68ABC3` `#E8A469` `#7B6B98` `#A79ABA` |
| [123-02](figures/leon/123-02.png) | 257 | columns | incremental classification segmentation captioning | 上方三列任务对照，下方展示增量样例 | `#8A6E55` `#DDBBB7` `#588839` `#ADAE8F` |
| [123-03](figures/leon/123-03.png) | 258 | flow | remote sensing pixel fusion text constraint | 上下预测合并成条形向量，右侧叠加文字约束 | `#E9A265` `#96342D` `#B4A694` `#F9E9D3` |
| [165-01](figures/leon/165-01.png) | 259 | inset | medical imaging masked pretraining state space | 上排体素由大变小再恢复，下排解剖状态空间 | `#9488AE` `#F8F1D3` `#CFD2AD` `#B3CBE5` |
| [165-02](figures/leon/165-02.png) | 260 | columns | mask tokens selective state space interpolation | 三列共用编码器解码器轮廓，比较词元补插 | `#C5BBE7` `#FBF2D0` `#EEC874` `#B54F43` |
| [165-03](figures/leon/165-03.png) | 261 | timeline | hybrid encoder 3D consistency | 四幅等距层片依序展示错误路径和修正 | `#E9D9B8` `#B9AAD0` `#53AC8B` `#B7B096` |
| [169-02](figures/collections/169-02.png) | 262 | columns | incremental object detection task grouping adapter consolidation | 任务箭头跨过顶行，底部放大组内合并，推理单列 | `#F7CCAF` `#91ABD9` `#FE973A` `#31544E` |
| [169-05](figures/collections/169-05.png) | 263 | parallel | RGB thermal infrared tracking text guided cross attention | 上下双路共享中央文本，右端汇合预测 | `#FEF1CD` `#D2CEF5` `#FDE391` `#6D904F` |
| [169-09](figures/collections/169-09.png) | 264 | rows | visual reinforcement finetuning few shot recognition | 横条比较两种微调，第三行分列下游应用 | `#B5C8E7` `#FAF3D1` `#FAE495` `#C9E3B5` |

## NLP

| ID | PDF | Layout | Concept | 画法 | Palette |
| --- | ---: | --- | --- | --- | --- |
| [10-01](figures/multimodal/10-01.png) | 265 | flow | global local semantic bidirectional verification | 图文特征平行输入，中间双向交叉，末端多头 | `#FDF2CF` `#CCF8FA` `#FCD969` `#ACD192` |
| [10-02](figures/multimodal/10-02.png) | 266 | stack | image caption manipulation detection global local fusion | 顶部篡改示例，中间两行对照，底部展开局部 | `#FCD96B` `#D9ECFA` `#93736A` `#F9B0AF` |
| [10-03](figures/multimodal/10-03.png) | 267 | parallel | multi label shallow deep fusion cross attention | 上蓝下黄两路在中央交叉，右侧按层输出 | `#D7EDFB` `#ABD092` `#92ABD5` `#4C6F93` |
| [V02-099](video-frames/02/099s.png) | 268 | inset | multimodal forgery localization palette | 框架全貌居中，下方圆点展示配色 | `#FCF1CB` `#CBF6FA` `#C7D9B1` `#FCD864` |
| [V02-008](video-frames/02/008s.png) | 269 | inset | image caption encoding | 左侧突出文字和图像双路入口，右侧短引文 | `#FDF7E2` `#F9CFAD` `#4B556E` `#AF8A76` |
| [V02-045](video-frames/02/045s.png) | 270 | inset | local semantic parsing binary mask | 语义色块映射二值矩阵，原文关键词高亮 | `#FDEFCE` `#CFF5F9` `#F9DC88` `#2D3753` |
| [V02-049](video-frames/02/049s.png) | 271 | inset | mask label alignment | 色块上下配对，右侧给出原文定位 | `#FDF1CC` `#FCD763` `#76A8D5` `#AFCBE3` |
| [V02-059](video-frames/02/059s.png) | 272 | inset | text query cross modal verification | 按列对齐词元，突出文字发起的验证 | `#D3E5F5` `#A8CF8D` `#FEE38D` `#2A3450` |
| [V02-063](video-frames/02/063s.png) | 273 | inset | image query cross modal verification | 左侧复用完整验证链，右侧高亮图像查询 | `#FAEFCE` `#2B3653` `#F5D88D` `#B3D0E8` |
| [V02-069](video-frames/02/069s.png) | 274 | pair | shallow deep multi label fusion | 同图定位浅层与深层融合，右边引文对照 | `#F4D88A` `#2A3551` `#F7ECD0` `#B5D2E7` |
| [V02-075](video-frames/02/075s.png) | 275 | inset | hierarchical aggregation binary classification | 连接聚合向量与二分类框，旁支淡化 | `#FDECB0` `#48526B` `#8AB0D3` `#BBCEEA` |
| [V02-077](video-frames/02/077s.png) | 276 | inset | multi class prediction output | 保留多路输出头，着重标出分类支路 | `#F5D889` `#F7EED0` `#8CAFD2` `#B8CEE9` |
| [V02-087](video-frames/02/087s.png) | 277 | pair | token tampering detection head | 检测分支局部框选，右侧与结果表并列 | `#CCE3BD` `#2C3652` `#8AB0D2` `#D89091` |
| [22-01](figures/multimodal/22-01.png) | 278 | columns | object direction extraction multimodal intervention | 宽栏提取方向，右栏在推理路径标出干预位置 | `#F7DADA` `#B1D4E7` `#524F30` `#CF8D92` |
| [22-02](figures/training/22-02.png) | 279 | inset | vision language decoding prefill intervention | 左边解码器竖排，右边用两条放大线对比缓存 | `#D1C5E6` `#5575B4` `#FCEBD4` `#95ABCF` |
| [V03-108](video-frames/03/108s.png) | 280 | inset | intervention framework palette | 两阶段全图下方配四枚色样 | `#F4D9D8` `#ADCDD7` `#70ABD1` `#D08E91` |
| [V03-011](video-frames/03/011s.png) | 281 | inset | baseline downstream decoding | 突出下游解码方框，旁注对应原文 | `#FEE489` `#291078` `#F8ECC9` `#E7B2B3` |
| [V03-017](video-frames/03/017s.png) | 282 | pair | decoding time intervention generation | 左列定位整图，右列展示生成时词元修改 | `#F5D7D8` `#291078` `#8FB1D4` `#366DD0` |
| [V03-043](video-frames/03/043s.png) | 283 | inset | multimodal key value cache intervention | 框选缓存格点和替换路径，配文字高亮 | `#281078` `#F9DC86` `#F0D0D2` `#704FB9` |
| [V03-050](video-frames/03/050s.png) | 284 | inset | visual contrast prompt object background | 正负图像对照并列输入，后接解码层 | `#291078` `#FDE593` `#F9EFCE` `#6B46BB` |
| [V03-053](video-frames/03/053s.png) | 285 | inset | textual contrast prompt context | 用两张提示卡区分正例与上下文 | `#FDE593` `#291078` `#FAEFCF` `#9888B6` |
| [V03-059](video-frames/03/059s.png) | 286 | inset | visual text direction extraction | 双层方向向量对齐，以引文解释差分 | `#F8EDD2` `#291179` `#FEE48C` `#958DB4` |
| [V03-063](video-frames/03/063s.png) | 287 | inset | multimodal prefill input | 图像和问题合框，突出进入模型的位置 | `#281078` `#FEE48B` `#6D47B9` `#FAEECB` |
| [V03-069](video-frames/03/069s.png) | 288 | pair | visual key cache intervention | 缓存模块旁附注意力分布柱图 | `#291178` `#958EB4` `#92C2FB` `#F3E8CD` |
| [V03-073](video-frames/03/073s.png) | 289 | pair | visual value cache intervention | 左侧键值区域配右侧正负柱图 | `#FCC784` `#91BEFC` `#291178` `#CD9A67` |
| [V03-079](video-frames/03/079s.png) | 290 | inset | enhanced cache decoding output | 突出最终缓存与输出框，文字解释下游作用 | `#FEE48A` `#F8EDCB` `#291178` `#6E4CBB` |
| [32-01](figures/papers/32-01.png) | 291 | poster | semantic retrieval multimodal relation extraction | 顶部矩阵与样本，底部两列例子和柱图 | `#F2CCC4` `#B5D695` `#DAE8FB` `#8CB2D1` |
| [35-01](figures/papers/35-01.png) | 292 | poster | mixture of experts multimodal entity linking | 专家分块与数据表上下排布，下方散点成组 | `#F8E7D7` `#B398D0` `#709971` `#E9B48D` |
| [37-01](figures/papers/37-01.png) | 293 | poster | missing visual modality entity alignment | 图文编码分路，上下排列消融和散点 | `#EFD7CE` `#D2AEAA` `#92B2B0` `#5B9671` |
| [52-01](figures/papers/52-01.png) | 294 | poster | zero shot cross lingual named entity recognition | 上层实体对齐，底部两列文本案例并读 | `#F3D5CE` `#BBD4E6` `#E79D9A` `#5B9670` |
| [55-01](figures/papers/55-01.png) | 295 | poster | structure alignment knowledge graph completion | 左右多层分组，结构示例与文本指令对应 | `#FAE6D9` `#C4D2EB` `#88BDE8` `#E59E69` |
| [34-01](figures/papers/34-01.png) | 296 | poster | autoregressive reward representation editing | 两栏流程对应两幅趋势曲线，斜线提示重点 | `#EDCCB0` `#5A9351` `#4D978B` `#71A5CD` |
| [39-01](figures/papers/39-01.png) | 297 | poster | generative retrieval semantic identifiers | 横向构建编码，底部配分解柱图 | `#99CBF4` `#EECDB2` `#899C71` `#EC9492` |
| [45-01](figures/papers/45-01.png) | 298 | poster | missing modality self distillation cross attention sentiment | 顶排输入与注意力，底部按列拆分自蒸馏 | `#A7C3E4` `#F0CEB6` `#ACCA93` `#EAB345` |
| [56-01](figures/papers/56-01.png) | 299 | poster | personalized multi hop reasoning explicit implicit memory | 上半用户案例，下半多列记忆结构与连线 | `#F6E7D6` `#CF8E8B` `#EBC19B` `#79A9CF` |
| [89-01](figures/leon/89-01.png) | 300 | columns | retrieval augmented generation noise synthesis | 三个步骤各自成框，样本卡沿箭头串联 | `#C1DAF3` `#B3D8AC` `#6496D4` `#E88D89` |
| [105-01](figures/leon/105-01.png) | 301 | rows | multi hop QA knowledge editing fact conflict | 同一问题下分行比较记忆与答案，勾叉区分结果 | `#F7E7D8` `#526F8E` `#DA9C70` `#9BB586` |
| [105-02](figures/leon/105-02.png) | 302 | columns | dynamic knowledge graph editing multi hop QA | 左栏编辑事实，中间小图连接右侧问题链 | `#7976B2` `#2D4D75` `#FDF4E1` `#40721D` |
| [110-01](figures/leon/110-01.png) | 303 | parallel | multimodal RAG watermark authorization | 共享知识库居中，绿红两路分开授权与检测 | `#FAF7D7` `#A82518` `#8EAE6F` `#8ACFD4` |
| [110-02](figures/leon/110-02.png) | 304 | columns | text multimodal retrieval watermark propagation | 分三栏展示传播、分布变化与验证路径 | `#D5F2FC` `#99D9F9` `#57B8D1` `#F2D2D0` |
| [110-03](figures/leon/110-03.png) | 305 | grid | watermark injection verification multimodal knowledge | 两列注入与验证，两行比较不同水印 | `#B2D096` `#F7E7D8` `#F7C648` `#99D9FA` |
| [113-01](figures/leon/113-01.png) | 306 | rows | language model dense retriever training | 上排训练总览，底部两组例子逐步解释 | `#AED0D6` `#70B6B0` `#EED394` `#F4E9D2` |
| [114-01](figures/leon/114-01.png) | 307 | poster | reasoning chain ranking evidence retrieval | 多段推理文本配箭头标记，底部补小流程 | `#6E8BB4` `#EED0B1` `#B2C8D7` `#718C4E` |
| [115-01](figures/leon/115-01.png) | 308 | rows | multimodal RAG privacy evaluation | 上方图像扰动和推理，下方反事实遮罩选择 | `#C4D6EC` `#8DADD1` `#C9918B` `#E8C8AC` |
| [116-02](figures/leon/116-02.png) | 309 | grid | standard retrieval vs graph retrieval association | 两列对照检索路径，按行对齐证据和实体 | `#FAF8D9` `#F7CD63` `#B4D5E6` `#C4EAAE` |
| [116-03](figures/leon/116-03.png) | 310 | columns | graph RAG benchmark task complexity evaluation | 左边六步构造，右侧色块任务与图标评估 | `#F5E9D9` `#F4CF6B` `#3A4959` `#E3B59C` |
| [119-01](figures/leon/119-01.png) | 311 | stack | clue anchoring evidence relevance reasoning | 在问题卡下方逐层插入证据对比和答案 | `#F2D6AF` `#697790` `#96BAE7` `#B8646E` |
| [119-02](figures/leon/119-02.png) | 312 | grid | knowledge reasoning exploration optimization | 上下两区各含双列路径，统一图标表示实体 | `#697893` `#98BBE6` `#F2D5AC` `#D4F3F5` |
| [127-01](figures/leon/127-01.png) | 313 | rows | dense retrieval vs reasoning before retrieval | 同一问题下堆叠失败与成功例子，勾叉区分 | `#76A8D5` `#667C8A` `#F0D1CB` `#A7342C` |
| [127-02](figures/leon/127-02.png) | 314 | pair | query construction dense retriever training | 左列说明检索任务，右侧正负样本和分布对应 | `#CAD3EC` `#F9EBD3` `#B1544D` `#CE928D` |
| [141-01](figures/leon/141-01.png) | 315 | rows | patent matching memory graph comparison | 上层直接匹配，下层图搜索，右侧柱图对照 | `#B1CAE8` `#6294D4` `#2E4B6B` `#EDBA6C` |
| [141-02](figures/leon/141-02.png) | 316 | grid | patent memory graph construction retrieval matching | 上排两张图展示检索和匹配，下排接案例 | `#A6B5D8` `#CD928F` `#F0D7B6` `#718DAE` |
| [144-01](figures/leon/144-01.png) | 317 | columns | multi hop QA critique generation iterative reasoning | 三栏依序拆开训练、生成、迭代，各附实例 | `#FCF3D0` `#D4D1B3` `#5A667A` `#F6D568` |
| [144-02](figures/leon/144-02.png) | 318 | pair | iterative retrieval self critique guided question decomposition | 左边纵向检索，右边用扇形引线展开搜索节点 | `#FAEDD3` `#C8E0B8` `#67788D` `#B7A88F` |
| [148-01](figures/leon/148-01.png) | 319 | rows | text knowledge graph fact verification | 三条路径固定问题和判定位置，中间替换模块 | `#FBECCF` `#86C3D4` `#3272A8` `#D5C9B3` |
| [148-02](figures/leon/148-02.png) | 320 | grid | pseudo graph evidence retrieval fact checking | 上方生成描述，下方并列子图检索和结论 | `#FCF4D1` `#92AD77` `#CCD4B6` `#A9716E` |
| [158-01](figures/leon/158-01.png) | 321 | pair | temporal reasoning structured explanation | 左侧问题卡，右侧上下对照有无解释 | `#F9DCAE` `#78B2ED` `#D26E4C` `#E7B258` |
| [158-02](figures/leon/158-02.png) | 322 | grid | temporal knowledge graph reasoning dataset generation | 编号栏贯穿生成、解释、质控和负例构建 | `#FADEAE` `#B5CDE9` `#4FAB84` `#CAB593` |
| [158-03](figures/leon/158-03.png) | 323 | flow | temporal graph encoder adapter language model | 下方图谱编码，上方适配器接入语言模型 | `#EAB38B` `#FBE6A9` `#896B53` `#B08D71` |
| [107-02](figures/leon/107-02.png) | 324 | columns | risk perception reasoning evaluation | 左边长文本样本，右侧分栏标出审查与判断 | `#EFD0CA` `#48536D` `#7393B6` `#E8958F` |
| [108-01](figures/leon/108-01.png) | 325 | poster | reasoning code task synthesis complexity | 上下分块样例，右侧漏斗展示数据筛选 | `#F4D9D3` `#6F8BB4` `#A7B9D3` `#D3918B` |
| [118-01](figures/leon/118-01.png) | 326 | columns | multimodal reasoning dataset quality evaluation | 三阶段竖栏分开构造、评估和总结 | `#FAEEDA` `#EC634D` `#F7D772` `#4E6FB8` |
| [118-03](figures/leon/118-03.png) | 327 | columns | multidisciplinary tasks input taxonomy | 四类任务并排，同一行图标标注输入形式 | `#926E57` `#9585AA` `#6E528B` `#CDB5AA` |
| [118-04](figures/leon/118-04.png) | 328 | columns | multimodal reasoning evaluation model comparison | 任务图标、判断流程和散点图横排 | `#BFEFFA` `#FAEED9` `#8AD78F` `#F3D690` |
| [118-07](figures/leon/118-07.png) | 329 | pair | spatial reasoning localization bias error | 左侧问题与推理文本高亮，右列列举错误位置 | `#F7E3D7` `#916D52` `#C9AB95` `#6E3814` |
| [131-01](figures/leon/131-01.png) | 330 | pair | reasoning models training comparison | 两列左右对称，中央依次列出比较维度 | `#ABD3F7` `#CE6B71` `#91C994` `#76B0F3` |
| [131-02](figures/leon/131-02.png) | 331 | hub | slow thinking reinforcement learning reward self improvement | 推理模型居中，五种策略沿圆周排列 | `#C4D6EC` `#FAECB0` `#84B0EB` `#AACE75` |
| [131-03](figures/leon/131-03.png) | 332 | columns | reasoning task technique paradigm | 任务饼图、方案色带和推理步骤横向对应 | `#B2D097` `#95A7D7` `#F7E7A4` `#D09A99` |
| [133-01](figures/leon/133-01.png) | 333 | rows | error exposure supervised finetuning | 上排构造错误，下排教师纠正，文字与角色并列 | `#4D5870` `#778997` `#ECD2C8` `#B0C9D1` |
| [133-02](figures/leon/133-02.png) | 334 | stack | error induced reasoning correction | 竖排题目与反馈示例，配两组正误柱图 | `#4F6FB9` `#CCD9EE` `#4EAD5B` `#AE3037` |
| [121-01](figures/leon/121-01.png) | 335 | rows | rule reward cold start reinforcement learning | 三行对照训练路线，相同模型复用图标 | `#F5D9B2` `#3A4965` `#72B4F2` `#D0B08F` |
| [121-02](figures/leon/121-02.png) | 336 | grid | language model post training data applications | 上排技术和数据分栏，下排应用图标成组 | `#FAEFD3` `#FAEE91` `#ED7570` `#D5CDB2` |
| [121-03](figures/leon/121-03.png) | 337 | timeline | supervised fine tuning reinforcement reasoning stages | 水平虚线贯穿四个里程碑，方法列在上下 | `#F7E3B0` `#526997` `#AAB6CD` `#7A6E50` |
| [121-05](figures/leon/121-05.png) | 338 | flow | pretrained language model adaptation fine tuning | 双输入路径在微调处汇合，彩线指向任务 | `#506FB4` `#D78850` `#F7DACF` `#7AA554` |
| [121-06](figures/leon/121-06.png) | 339 | timeline | instruction dataset construction tuning | 顶边两阶段标尺，底下样本和模型图标串联 | `#A2D5EF` `#FAE387` `#E988A9` `#86AFC4` |
| [121-07](figures/leon/121-07.png) | 340 | pair | prefix tuning prompt tuning comparison | 左右对照两个虚线框，强调前缀插入位置 | `#FBE387` `#B7D6F6` `#D7ABD0` `#AAD88C` |
| [121-08](figures/leon/121-08.png) | 341 | rows | supervised vs reinforcement finetuning training | 上下两行用采样和反馈路径区分训练 | `#FCF0B3` `#D68586` `#76B7F9` `#A6D5AA` |
| [121-09](figures/leon/121-09.png) | 342 | rows | online offline learning data update | 虚线分隔两行，在线路径从预测返回更新 | `#BCDB8B` `#88D7F0` `#F6DA85` `#AA7B50` |
| [121-10](figures/leon/121-10.png) | 343 | parallel | human vs AI feedback reinforcement learning | 共用输入输出后分岔，头像区分反馈来源 | `#F9DCCF` `#FCE975` `#8CD3B8` `#96D16F` |
| [121-11](figures/leon/121-11.png) | 344 | rows | reward modeling policy optimization human feedback | 两排共享模型图标，右侧公式分别描述目标 | `#283454` `#83D5B8` `#FBEFB3` `#6D5237` |
| [126-01](figures/leon/126-01.png) | 345 | grid | efficient language model training assessment | 按技术、数据、模型和评估分区，图标附短标签 | `#FAEED4` `#738CAD` `#6B8852` `#8BC8EE` |
| [145-01](figures/leon/145-01.png) | 346 | stack | instruction preference pair constraint scoring | 上下对齐输入、两种回答及逐项偏好解释 | `#FBECD0` `#D0B1AB` `#728CB8` `#AA9275` |
| [145-02](figures/leon/145-02.png) | 347 | grid | dialogue generation preference evaluation negative sampling | 上排对话构造，下排左右表格对照正反选择 | `#F9EBD0` `#D3C88F` `#AFCDEE` `#978872` |
| [146-01](figures/leon/146-01.png) | 348 | inset | toxicity detection knowledge editing | 上层主流程分叉，下层放大检测和编辑子层 | `#F7E7D8` `#8FAEB5` `#E8B490` `#B6C8D8` |
| [164-05](figures/leon/164-05.png) | 349 | hub | deployment evaluation robustness fairness privacy | 中心评测矩阵，外缘气泡列举场景 | `#F6E6D7` `#B6D3EE` `#4893D1` `#509B86` |
| [164-06](figures/leon/164-06.png) | 350 | stack | pretraining finetuning alignment model risk | 按阶段竖排模型与风险，最下方示例对照 | `#EC716B` `#F1D0CE` `#C2E1AC` `#B9D1F5` |
| [164-07](figures/leon/164-07.png) | 351 | pair | language model unlearning parameter editing intervention | 双栏对照参数与外部干预，底部横排风险主题 | `#C4D6ED` `#F8E8D7` `#D6362D` `#546AF3` |
