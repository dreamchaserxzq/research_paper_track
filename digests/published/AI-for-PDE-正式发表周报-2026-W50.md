# AI for PDE 正式发表论文追踪周报 · 2026-W50

## 1. 本期概览

- UTC 检索覆盖：2026-10-31T01:44:26.719Z 至 2026-12-07T01:28:43.843Z；三年回溯下限 2023-12-07，既有未核验预印本不限提交日期。
- 实际评审候选 11 篇（去重后 11 篇；不等于搜索引擎全部命中数），正式状态明确 9 篇，核心 4、扩展 4，待确认 3；其中 Origo 正式身份明确但缺稳定入库 ID。
- 8 条入选：published 2、accepted 6；已有预印本状态升级 7、全新身份 1。所有接收论文 DOI、正式出版日均未确认，填 null。
- 覆盖状态 degraded：virtual 页面受 robots 限制、部分 arXiv 直读失败、期刊与会议非完整覆盖。保留上次成功终点 2026-11-02T01:44:26.719Z。

## 2. 趋势与研究启示

本期显著主题是非结构几何与边界条件、数据预算与预训练效率、局部物理响应审计、轻量代理部署和多相流高难度评测。GAIA 将几何作为积分核条件；Geometry Meets Physics 把几何与在线合成动力学用于不同预训练任务；多保真工作把数据生成成本显式纳入优化；Neptuna 提供强界面变形工况。TREX 与谱审计分别对应部署效率和物理机制验证，不能把误差改善直接视作守恒或跨 PDE 泛化。PINN、ROM、辐射输运、MHD 本期未获得足够新增高置信证据，不代表无进展。

## 3. 核心论文

### GAIA: Geometry-Adaptive Operator Learning for Forward and Inverse Problems

- 作者：Meenakshi Krishnan；Pranav Pulijala；Ke Chen；Haizhao Yang；Ramani Duraiswami。机构：机构未独立核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2607.01128)（2607.01128，原为 preprint）；[方法/身份补充来源](https://arxiv.org/abs/2607.01128)。
- 分类：`operator`；基座层级：`general_pde_solver`；入选：`core`；评分（相关度/泛化/创新证据）：4 + 3 + 2 = 9/10。
- 方法：将边界和内部场编码为几何 token，以交叉注意力条件化积分核，实现不同输入输出域的一次前向映射。
- 数据/物理系统：Darcy flow、Poisson boundary value problems、electrical impedance tomography、optical tomography、airfoil flow；泛化轴：复杂几何、点分辨率、输入输出域。
- 贡献：七个二维/三维基准覆盖边值、正向与反演；支持跨点分辨率测试。
- 局限：未证明单套权重可跨所有物理规律；反演结果不直接代表正向能力。

### Geometry Meets Physics: Data-Efficient Pre-Training for Unstructured Neural PDE Solvers

- 作者：Luis Medrano-Navarro；Giacomo Baldan；Qiang Liu；Benjamin Holzschuh；Jan Hagnberger；Mathias Niepert；Nils Thuerey。机构：MCML/TUM 关联团队；完整机构待核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2610.03363)（2610.03363，原为 preprint）；[方法/身份补充来源](https://arxiv.org/abs/2610.03363)。
- 分类：`enabling`；基座层级：`enabling_method`；入选：`core`；评分（相关度/泛化/创新证据）：3 + 3 + 2 = 8/10。
- 方法：稳态采用几何描述符预训练，瞬态使用在线生成的合成 PDE 场，降低对预存大数据集的依赖。
- 数据/物理系统：多个任务，具体 PDE 清单未完整核实；泛化轴：非结构化三维几何、稳态/瞬态、少数据适配。
- 贡献：作者报告下游低数据微调的收敛、精度和数据效率改善，适用于非结构化三维求解。
- 局限：在线生成仍有成本；跨物理零样本和真实工业复杂边界未由摘要充分证明。

### Neptuna: A Comprehensive Machine Learning Framework for Benchmarking Complex Multiphase Flows

- 作者：Harish Ramachandran；Björn Kimpel；Thomas Paula；Josef Winter；Steffen Schmidt；Nikolaus Adams。机构：慕尼黑工业大学 TUM。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2607.22280)（2607.22280，原为 preprint）；[方法/身份补充来源](https://tumaer.github.io/Neptuna/)。
- 分类：`data`；基座层级：`enabling_method`；入选：`core`；评分（相关度/泛化/创新证据）：3 + 2 + 2 = 7/10。
- 方法：构建激波驱动可压缩多相流二维/三维数据与统一评测，比较卷积、谱算子、Transformer 和 PDE 基座模型，测试界面/结构损失。
- 数据/物理系统：shock-driven compressible multiphase flows、bubble collapse、droplet breakup；泛化轴：2D/3D、多工况、多模型评估。
- 贡献：覆盖气泡溃灭、液滴破碎；多指标评估揭示不同模型的界面与频谱保真度差异。
- 局限：目前覆盖特定多相流工况，不等于辐射流体、相变或全部多物理验证；不同版本数据量口径未统一。

### Compute-optimal data scaling for neural surrogates via multi-fidelity training

- 作者：Paul Setinek；Fabian Paischer；Nils Thuerey；Johannes Brandstetter；Felix Koehler。机构：JKU Linz、Mistral AI、TUM、MCML。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2610.17221)（2610.17221，原为 preprint）；[方法/身份补充来源](https://arxiv.org/abs/2610.17221)。
- 分类：`data`；基座层级：`enabling_method`；入选：`core`；评分（相关度/泛化/创新证据）：3 + 3 + 2 = 8/10。
- 方法：固定数据生成算力预算下联合优化样本数量与数值保真度，把保真度作为模型条件。
- 数据/物理系统：Poisson equation、linear elasticity、hyperelasticity、RANS airfoil flow；泛化轴：多保真、结构化/非结构化、不同代理架构。
- 贡献：六个 PDE 问题、四类模型、两种误差来源及七千余次训练；作者报告最佳设置数据生成算力节约至多 6.3 倍。
- 局限：数据生成算力收益不是整体训练或推理收益；最优混合比例随任务和预算变化。

## 4. 扩展论文

扩展收录侧重可复用支撑方法或高价值代理，尚不足以认定通用基座。

### Distillation of Foundation Models for Time-dependent PDEs

- 作者：Daniel Musekamp；Boshra Ariguib；Andrei Manolache；Mathias Niepert。机构：完整机构待核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2608.11937)（2608.11937，原为 preprint）；[方法/身份补充来源](https://www.roboticscenter.ai/research/papers/distillation-of-foundation-models-for-time-dependent-pdes-2608)。
- 分类：`enabling`；基座层级：`enabling_method`；入选：`extended`；评分（相关度/泛化/创新证据）：3 + 2 + 2 = 7/10。
- 方法：TREX 利用微调教师生成长时间轨迹，可注入噪声让紧凑学生学习恢复行为，并引入任务相关等变先验。
- 数据/物理系统：多个任务，具体 PDE 清单未完整核实；泛化轴：下游少数据、教师学生迁移、长时预测。
- 贡献：作者报告多个时间依赖 PDE 基准中学生接近或超越教师，参数量下降多个数量级，推理速度提升超过一个数量级。
- 局限：教师需要先适配，合成轨迹仍受教师误差影响；不证明学生保持教师跨 PDE 零样本能力。

### Conformal Prediction for Time-Dependent PDEs

- 作者：Joshua Stiller；Annika Schneider；Eyke Hüllermeier。机构：MCML 关联团队，完整机构待核实。
- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未确认；publication_date：null；DOI：null。
- 官方证据：[正式页面](https://neurips.cc/Downloads/2026)；[arXiv](https://arxiv.org/abs/2611.08409)（2611.08409，原为 preprint）；[方法/身份补充来源](https://arxiv.org/abs/2611.08409)。
- 分类：`enabling`；基座层级：`enabling_method`；入选：`extended`；评分（相关度/泛化/创新证据）：3 + 2 + 2 = 7/10。
- 方法：从函数空间与离散分辨率两层分析时间变化下共形预测覆盖失效，并在特定条件下采用加权共形预测。
- 数据/物理系统：多个任务，具体 PDE 清单未完整核实；泛化轴：时间跨度、空间分辨率、不确定性校准。
- 贡献：证明临近时刻分布也可能互奇异，离散分布差异随分辨率迅速饱和；给出条件化有限样本覆盖结果。
- 局限：不是无条件长时覆盖保证，也不直接改善预测场误差。

### Spectral audit of in-context operator networks

- 作者：Zhiwei Gao；Liu Yang；George Em Karniadakis。机构：Brown University、National University of Singapore。
- 正式状态：published（online first）；Venue：npj Artificial Intelligence；Publisher：Springer Nature；publication_date：2026-12-02；DOI：10.1038/s44387-026-00176-1。
- 官方证据：[正式页面](https://www.nature.com/articles/s44387-026-00176-1)；[arXiv](https://arxiv.org/abs/2606.02427)（2606.02427，原为 preprint）；[方法/身份补充来源](https://arxiv.org/abs/2606.02427)。
- 分类：`enabling`；基座层级：`enabling_method`；入选：`extended`；评分（相关度/泛化/创新证据）：3 + 2 + 2 = 7/10。
- 方法：固定上下文，将网络对查询函数的 Jacobian 投影到 Fourier 基底，比较局部切线映射与参考物理算子。
- 数据/物理系统：advection、Burgers equation、Allen–Cahn equation；泛化轴：多 PDE 诊断、局部扰动响应。
- 贡献：三个基准显示可识别相位输运、黏性阻尼、跨模态耦合以及反应扩散稳定性，发现点值误差掩盖的高频与相位缺陷。
- 局限：局部线性化诊断不等同于全局非线性稳定或守恒证明；复杂域谱基需另设计。

### Learning What the Operator Misses: Residual Operator-Diffusion for Spatiotemporal PDE Solution Predictions

- 作者：Jaewan Park；Farid Ahmed；Kazuma Kobayashi；Seid Koric；Iwona Jasiuk；Diab Abueidda；Syed Bahauddin Alam。机构：UIUC、NCSA、NYU Abu Dhabi。
- 正式状态：published（online first）；Venue：npj Artificial Intelligence；Publisher：Springer Nature；publication_date：2026-10-29；DOI：10.1038/s44387-026-00170-7。
- 官方证据：[正式页面](https://www.nature.com/articles/s44387-026-00170-7)；arXiv 未核实，使用正式 DOI 作为身份；[方法/身份补充来源](https://crossmark.crossref.org/dialog/?doi=10.1038%2Fs44387-026-00170-7)。
- 分类：`surrogate`；基座层级：`surrogate_model`；入选：`extended`；评分（相关度/泛化/创新证据）：3 + 2 + 2 = 7/10。
- 方法：神经算子先预测整体场，再由残差条件视频扩散模型学习未解析的局部误差，而不是重新生成全场。
- 数据/物理系统：lid-driven cavity、elasto-plasticity；泛化轴：流体与固体任务、时空残差。
- 贡献：流体与固体力学基准上改善局部瞬态结构；作者报告最高误差下降 81.8%。
- 局限：仅两个主要物理基准，不能据此声称通用跨 PDE 或严格物理守恒；扩散端到端成本需比较。

## 5. 分类汇总

| 类别 | core | extended |
|---|---:|---:|
| foundation_model | 0 | 0 |
| operator | 1 | 0 |
| surrogate | 0 | 1 |
| data | 2 | 0 |
| pinn | 0 | 0 |
| enabling | 1 | 3 |

## 6. Venue 覆盖

| 来源 | 本期实际范围与结果 |
|---|---|
| NeurIPS 2026 | [官方 Downloads](https://neurips.cc/Downloads/2026) 逐题核对 6 篇入选；virtual 访问受限，未取得 proceedings，不升级为 published。 |
| ICML 2026 | [Origo PMLR](https://proceedings.mlr.press/v306/sun26aa.html) 已确认正式论文，缺稳定 ID，pending。 |
| npj Artificial Intelligence | 2 篇正式在线发表，日期分别为 2026-12-02 与 2026-10-29。 |
| Nature Machine Intelligence / Nature Computational Science | 近期文章列表选择性检查，未形成额外入选。 |
| JCP、CMAME、其他计算科学与等离子体期刊 | 选择性关键词检索未形成已核实入选，未完成系统覆盖。 |
| 其他规则 venue | 本期未完整查询，不报告无论文。 |

## 7. 正式状态更新

| 身份 | 状态变化 | 正式日期 / DOI |
|---|---|---|
| 2607.01128 | preprint → accepted / NeurIPS 2026 | null / null |
| 2610.03363 | preprint → accepted / NeurIPS 2026 | null / null |
| 2607.22280 | preprint → accepted / NeurIPS 2026 | null / null |
| 2610.17221 | preprint → accepted / NeurIPS 2026 | null / null |
| 2608.11937 | preprint → accepted / NeurIPS 2026 | null / null |
| 2611.08409 | preprint → accepted / NeurIPS 2026 | null / null |
| 2606.02427 | preprint → published / npj Artificial Intelligence | 2026-12-02 / 10.1038/s44387-026-00176-1 |

新增 DOI-only 正式论文：10.1038/s44387-026-00170-7（历史回补，2026-10-29）。

## 8. 待人工确认

- Origo：ICML 2026 正式 [PMLR](https://proceedings.mlr.press/v306/sun26aa.html) 已证实；未查得可靠 arXiv/DOI，不绕过事件稳定身份要求。其算子分裂和可解释专家库仍值得单独精读。
- MeshTok（2606.04366）、Topological Neural Operators（2606.09806）：官方名单定向检索未得到准确匹配；不据此认定拒稿，继续保留 preprint。
- 所有 NeurIPS accepted 记录后续核验正式 proceedings、DOI 与出版日期。

## 9. 证据与发布说明

本期事件按 published-v2 写入 inbox；以统一表为权威身份，生成兼容视图及 README。查询与结构化候选见 metadata/runs/published-2026-W50.json。正式状态证据与 arXiv 辅助材料分开；未核实的信息不补造。
