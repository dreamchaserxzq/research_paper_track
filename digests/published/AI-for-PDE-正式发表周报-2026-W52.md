# AI for PDE 正式发表论文追踪周报 · 2026-W52

> UTC 核验时间：2026-12-21T01:45:53.577Z。本期仅记录逐题查证的正式证据；官方会议名单仅证明 accepted，不将接收日期/会议日期作为出版日期。旧预印本复查不受三年窗限制。

## 1. 本期概览

- 增量检索窗口：2026-10-31T01:44:26.719Z 至 2026-12-21T01:45:53.577Z（UTC）；三年滚动参考 2023-12-21 至 2026-12-21，并复查历史预印本。选择性检索，不声称已覆盖全量三年论文。
- 原始逐题候选 25；去重后 25；24 个有稳定 ID，Origo 例外；正式状态明确 13；核心 4；扩展 3；已发表 2、正式接收 5；预印本正式状态升级 1；新增统一身份 6；待确认 13；排除 5（含一篇已经正式入库）。计数基于逐题审查集合，不是搜索返回总量。
- 上次成功覆盖终点 2026-11-02T01:44:26.719Z；本期 coverage **degraded**，不推进该检查点。正式期刊页面及部分会议详情受限，其他 venues 未逐一穷尽。

## 2. 趋势总结

- 表示空间的选择逐渐成为 PDE 算子设计核心：ACT 适应物理结构的运动，GIST 约束谱基不变性，额外函数维度方法优化隐空间演化；三者分别关注坐标、离散化和通道表达，不应混作同一泛化能力。
- 结构保持与多物理：SNO 提供 Hamiltonian PDE 辛性设计和长时稳定性分析；SNOW 通过物理近似和学习残差构建八场 MHD 代理。二者均不等于已解决任意多物理耦合。
- 数据及预算：DerivOpt 将字段与精度分配纳入数据系统优化，为多尺度细节保留提供可检验的指标。
- 物理约束/混合求解：EUV PINO 说明物理监督可在无预计算场标签的情况下提供可用 warm start，仍需数值迭代。未新增真 foundation model 或独立数据集、ROM 论文；Origo 暂不入库。

## 3. 核心论文

### 1. Adaptive Coordinate Transforms for Neural Operators

- 作者：Chaoyu Liu、Zhonghao Li、Gaohang Chen、Zakhar Shumaylov、Zhongying Deng、Qian Zhang、Zhonghua Qiao、Carola-Bibiane Schönlieb；机构：机构未逐一核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null（尚无正式出版证明）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；预印本：[arXiv:2605.06203](https://arxiv.org/abs/2605.06203)。会议官方 Downloads 精确题名；未核实正式论文集。
- 分类：`operator`；foundation_model_level：`enabling_method`；层级：`core`。
- 方法：通过可微采样学习特征依赖的坐标映射，在潜空间移动坐标以对齐输运、变形与尖锐移动结构；作为可插拔 ACT 模块接入不同神经算子。
- 数据/系统：Navier–Stokes；reaction–diffusion；shallow water；active matter；MHD。泛化轴：多种 PDE 基准；不同神经算子架构；移动结构对齐。
- 核心贡献：多 PDE 基准和不同骨干的改进表明坐标表示本身可以降低学习复杂度；与固定欧拉坐标的对照尤其适用于输运主导工况。
- 局限：跨基准验证并非单模型跨方程零样本；坐标变换的可逆性、守恒性和复杂边界适用性需另行验证。
- 评分（published-v2）：相关度 3/5、泛化 2/3、创新与证据 2/2，合计 **7/10**。

### 2. GIST: Gauge-Invariant Spectral Transformers for Scalable Graph Neural Operators

- 作者：Mattia Rigotti、Nicholas Thumiger、Thomas Frick；机构：IBM Research（作者机构页面）。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null（尚无正式出版证明）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；预印本：[arXiv:2603.16849](https://arxiv.org/abs/2603.16849)。会议官方名单精确题名；IBM 机构页补充交叉核对。
- 分类：`operator`；foundation_model_level：`general_pde_solver`；层级：`core`。
- 方法：随机投影构造近似谱嵌入，利用成对内积保持谱基变换的规范不变性；以线性复杂度的注意力设计避免昂贵特征分解。
- 数据/系统：AirfRANS；DrivAerNet；DrivAerNet++。泛化轴：网格分辨率；图与几何；谱分解变化。
- 核心贡献：论文给出离散化失配误差界；在 AirfRANS、DrivAerNet/++ 等网格任务上验证，报告规模可达约 75 万节点。适合研究不规则网格的可迁移物理表示。
- 局限：规范不变针对谱基选择及离散化，不等同于任意物理系统间泛化；仍需评估具体几何与工况分布外行为。
- 评分（published-v2）：相关度 4/5、泛化 3/3、创新与证据 2/2，合计 **9/10**。

### 3. Reformulating Neural Operators in $d+1$ Dimensions for Embedding Evolution

- 作者：Haoze Song、Zhihao Li、Xiaobo Zhang、Zecheng Gan、Zhilu Lai、Wei Wang；机构：未核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null（尚无正式出版证明）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；预印本：[arXiv:2505.11766](https://arxiv.org/abs/2505.11766)。官方 Downloads 精确题名；尚无正式出版证据。
- 分类：`operator`；foundation_model_level：`general_pde_solver`；层级：`core`。
- 方法：把隐空间 embedding 的演化表示为额外的函数维度，在物理域和辅助域联合实施 Fourier 算子；不单纯扩大通道。
- 数据/系统：heat equation；3D Rayleigh–Taylor instability。泛化轴：空间分辨率；时间区间；多种 PDE 基准。
- 核心贡献：十余个基准涵盖一维热方程至三维 Rayleigh–Taylor 不稳定性；论文报告预算对照、混合分辨率训练、超分辨率和未见时间区间的外推优势。
- 局限：辅助维不是新的物理坐标；同一网络跨方程预训练及复杂非规则几何泛化尚未证实。
- 评分（published-v2）：相关度 4/5、泛化 2/3、创新与证据 2/2，合计 **8/10**。

### 4. Symplectic Neural Operators for Learning Infinite Dimensional Hamiltonian Systems

- 作者：Yeang Makara、Yusuke Tanaka、Takashi Matsubara、Takaharu Yaguchi；机构：Kobe University / RIKEN AIP、NTT、Hokkaido University、Kyushu University（RIKEN 名单）。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null（尚无正式出版证明）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；预印本：[arXiv:2605.15881](https://arxiv.org/abs/2605.15881)。旧注册表为 preprint；官方 Downloads 精确题名，RIKEN 名单交叉验证；作者采用 arXiv 显示顺序（机构页写 Makara Yeang）。
- 分类：`operator`；foundation_model_level：`general_pde_solver`；层级：`core`。
- 方法：构造保持无限维 Hamiltonian PDE 辛结构的神经算子，结合结构保持与学习误差建立长时间稳定性分析。
- 数据/系统：canonical Hamiltonian PDEs。泛化轴：Hamiltonian PDE 族；长时间稳定性。
- 核心贡献：在典型 Hamiltonian PDE 的实验中相较非结构保持算子改善能量行为；对 UPFM 波动、守恒专家的长时间稳定性设计有参考价值。
- 局限：辛性不等同于精确能量守恒；理论适用条件以及耗散、强非线性、多物理组合仍需另行验证。
- 评分（published-v2）：相关度 4/5、泛化 2/3、创新与证据 2/2，合计 **8/10**。

## 4. 扩展论文

### 1. Derived Fields Increase the Recoverable Information in Budgeted Neural PDE Surrogate

- 作者：Wenshuo Wang、Fan Zhang；机构：未核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null（尚无正式出版证明）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；预印本：[arXiv:2603.29224](https://arxiv.org/abs/2603.29224)。官方 Downloads 精确题名；支撑技术。
- 分类：`enabling`；foundation_model_level：`enabling_method`；层级：`extended`。
- 方法：DerivOpt 在既定存储/位宽预算和校准信道模型下，对原始场与导出场的选择及精度分配做后验风险最小化。
- 数据/系统：incompressible Navier–Stokes；PDEBench。泛化轴：固定预算；多物理变量；PDEBench。
- 核心贡献：以周期不可压 NS 的速度、涡量等谱信息分析揭示粗化及量化损失，并在 PDEBench 中报告细频带误差与 rollout 误差改善。
- 局限：依赖候选场库及信道校准；是上游数据编码优化而非独立 PDE 求解器，非周期复杂几何的有效性待验证。
- 评分（published-v2）：相关度 3/5、泛化 2/3、创新与证据 2/2，合计 **7/10**。扩展理由：支撑技术或特定高价值物理应用，未证明通用多 PDE 求解能力。

### 2. Physics-informed neural operator for warm-starting background-decomposed and preconditioned PSFD: enabling scalable 3-D EUV mask simulation

- 作者：Doyun Kim、Seungjin Lee、Werner Gillijns；机构：IMEC, Belgium。
- 正式状态：published；Venue：Scientific Reports；Publisher：Springer Nature；publication_date：2026-12-18；DOI：10.1038/s41598-026-82594-4。
- 正式证据：[官方页面](https://www.nature.com/articles/s41598-026-82594-4)；预印本：[arXiv:2607.25330](https://arxiv.org/abs/2607.25330)。出版商 2026-12-18 明确在线发表且 DOI 可引；article in press 尚待最终编校，按 published。正式版新增 Seungjin Lee，保留正式作者列表。
- 分类：`pinn`；foundation_model_level：`single_task_method`；层级：`extended`。
- 方法：将 FNO 因子化为二维横向和一维轴向分支，利用背景分解 PSFD 方程做物理监督；网络输出作为数值求解器 warm start，结合频谱阻尼。
- 数据/系统：3D electromagnetic scattering；LithoBench。泛化轴：未见掩模图形；离散精度。
- 核心贡献：约 1.6 万 LithoBench 掩模图形、无需预计算电磁场训练；留出掩模散射强度 MAE 约 0.007，并加速更细离散下的 PSFD。
- 局限：限于掩模 Maxwell 电磁散射，非 EUV 等离子体辐射流体；仍需数值求解迭代，不能当成严格单次前向精确解。
- 评分（published-v2）：相关度 3/5、泛化 1/3、创新与证据 2/2，合计 **6/10**。扩展理由：支撑技术或特定高价值物理应用，未证明通用多 PDE 求解能力。

### 3. Fast and Differentiable Magnetohydrodynamic Surrogate for Solar Wind Using a Neural Operator

- 作者：Prateek Mayank、Enrico Camporeale、Thomas E. Berger、Zhenguang Huang、Gabor Toth；机构：UCAR、University of Colorado Boulder、Queen Mary University of London、NCAR、University of Michigan。
- 正式状态：published；Venue：The Astrophysical Journal Letters；Publisher：American Astronomical Society；publication_date：2026-12-11；DOI：10.3847/2041-8213/aec447。
- 正式证据：[官方页面](https://iopscience.iop.org/article/10.3847/2041-8213/aec447/meta)；预印本：[arXiv:2610.05657](https://arxiv.org/abs/2610.05657)。IOP 官方元数据页明确在线日期 2026-12-11，卷期日期不代替在线日期；历史补录，非本周初次出版。
- 分类：`surrogate`；foundation_model_level：`surrogate_model`；层级：`extended`。
- 方法：SNOW 将太阳自转弹道近似、球谐神经算子与因果径向 Transformer 结合，通过多阶段课程训练沿球壳传播八个 MHD 变量。
- 数据/系统：steady-state 3D solar-wind MHD；AWSoM。泛化轴：太阳周期内未见工况；球壳径向传播。
- 核心贡献：88 个 AWSoM 稳态模拟覆盖太阳周期，报告 20–240 太阳半径的 22 次径向转换，单 GPU 全三维推理少于 1 秒；检验磁散度及感应诊断。
- 局限：径向自回归不是时间演化；不处理 CME 等瞬态；局部压缩结构误差和跨分布泛化仍有限。
- 评分（published-v2）：相关度 2/5、泛化 1/3、创新与证据 2/2，合计 **5/10**。扩展理由：支撑技术或特定高价值物理应用，未证明通用多 PDE 求解能力。

## 5. 分类总结

| 主类 | core | extended |
|---|---:|---:|
| operator | 4 | 0 |
| enabling | 0 | 1 |
| pinn | 0 | 1 |
| surrogate | 0 | 1 |
| foundation_model / data | 0 | 0 |

## 6. Venue 覆盖与异常

| 类别 | 实际查询及结果 |
|---|---|
| AI/ML | NeurIPS 2026 [官方 Downloads](https://neurips.cc/Downloads/2026)，五篇入选；virtual 页面受限，未确认 proceedings。ICLR 2026 [CFO](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) 已在正式库，不重复入库。ICML 2026 [Origo](https://proceedings.mlr.press/v306/sun26aa.html) 缺稳定 ID；AAAI-27 [官方日程](https://aaai.org/conference/aaai/aaai-27/) 无 KNO 论文级决定。JMLR/TMLR 检索未发现本次可核实入选项。IJCAI 未充分覆盖。 |
| 科学机器学习 / 期刊 | Springer Nature 搜索：EUV PINO 入选，两个专用应用排除且详情读取失败；MLST LARC-K 特定逆源任务排除。NMI、NCS、Nat Commun、Science Advances、PNAS、APL ML 等未完成逐刊覆盖。 |
| 计算科学 | JCP 两篇 DOI 直达失败，pending；SISC GPE 专用基态求解排除。CMAME、CPC、JSC、Computational Mechanics 未完成充分覆盖。 |
| 应用数学/物理/仿真 | AAS/IOP 的 SNOW 入选；Cambridge/APS/AIP 选择性查询；JFM、PRF、PRE、PRR、Chaos、GMD、JAMES、Physics of Plasmas、Nuclear Fusion、Computational Materials Science 未完成全面覆盖。 |

## 7. 已有预印本状态更新

| arXiv | 原状态 | 新状态 | DOI | venue / publication_date |
|---|---|---|---|---|
| [2605.15881](https://arxiv.org/abs/2605.15881) | preprint | accepted | null | NeurIPS 2026 / null |

其余 6 篇在本期统一表读取时不存在，经稳定 ID 和标题去重后新增；EUV、SNOW 属在线正式发表，其中 SNOW 是 12 月 11 日的回溯发现而非本周新发表。CFO 已正式入库，未新增事件。不存在可核实的新旧正式 DOI 冲突需要覆盖。

## 8. 待人工确认

| 论文 | 原因与下一步 |
|---|---|
| [On the Value of Tokeniser Pretraining in Physics Foundation Models](https://arxiv.org/abs/2603.05598) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [LegONet](https://arxiv.org/abs/2603.07882) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [UniFluids](https://arxiv.org/abs/2603.22309) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [CompNO](https://arxiv.org/abs/2605.11691) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [Neural-Schwarz Tiling](https://arxiv.org/abs/2605.12343) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [Autoregression-Free Neural Operators](https://arxiv.org/abs/2605.25413) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [Harness In-Context Operator Learning with Chain of Operators](https://arxiv.org/abs/2606.12318) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [MeshTok](https://arxiv.org/abs/2606.04366) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [Topological Neural Operators](https://arxiv.org/abs/2606.09806) | NeurIPS 官方名单本次未找到可确认完整题名；继续查正式决定及其他 venue，不判定拒稿。 |
| [KNO](https://arxiv.org/abs/2608.10234) | 作者预印本镜像称 AAAI 2027 接收；官方日程无具体决定，直接 arXiv 访问失败；等待论文级官方证据。 |
| [Conditional Neural Whitney Forms](https://arxiv.org/abs/2508.06981) | 候选 DOI [10.1016/j.jcp.2026.115631](https://doi.org/10.1016/j.jcp.2026.115631)；索引记录 12 月 13 日，卷期为 2027 年 3 月，出版商页面不可读；不据此填写正式日期。多物理结构保持 ROM 值得优先回查。 |
| [DM-KRR](https://arxiv.org/abs/2512.17203) | 候选 DOI [10.1016/j.jcp.2026.115675](https://doi.org/10.1016/j.jcp.2026.115675)；同样缺出版商在线证据，留待核验。 |
| [Origo](https://proceedings.mlr.press/v306/sun26aa.html) | PMLR 306:116957–116975 确认 ICML 2026 正式论文；仍无已核实 arXiv/正式 DOI。依据 OPERATIONS 的稳定身份契约暂不入库，不把 PMLR URL 填为 DOI。 |

排除（不入库）：

- [10.1038/s41598-026-81498-7](https://doi.org/10.1038/s41598-026-81498-7)：2026-12-17 Scientific Reports 官方搜索结果；单一建筑墙体热排序应用，未证明方法跨任务贡献。直接页面访问受限，不纳入。
- [10.1038/s41598-026-75792-7](https://doi.org/10.1038/s41598-026-75792-7)：2026-12-16 Scientific Reports 官方搜索结果；单一黏弹性边值问题的 PINN 对照，无充分推广证据。直接页面访问受限，不纳入。
- [10.1137/26M1841495](https://doi.org/10.1137/26M1841495)：2026-12-16 SISC 官方页；投影 Sobolev 自然梯度求 Gross–Pitaevskii 基态，结构约束有价值，但本次未证实跨 PDE 或通用算子价值。
- [10.1088/2632-2153/aebd3a](https://doi.org/10.1088/2632-2153/aebd3a)：2026-12-11 MLST 官方元数据；二维对流扩散逆源重建，特定逆问题，通用正向求解贡献证据不足。
- [2512.05297](https://arxiv.org/abs/2512.05297)：CFO：ICLR 2026 官方论文集确认；最新统一表已有 published/ICLR 2026，不重复入库。

## 9. 发布与可追溯性

本期依据 PUBLISHED_CRITERIA.md 和 OPERATIONS.md，通过 inbox 追加 7 条 publication 事件、结构化 run 记录、确定性 build/check 重建统一表和 README 索引；不手改兼容视图，不改写历史证据。最终 Git 发布状态在运行日志中记录，检索覆盖 degraded 与发布状态分别判定。

- [结构化运行证据](../../metadata/runs/published-2026-W52.json)
- [本期 publication 事件](../../metadata/inbox/2026-12-21-published.jsonl)
