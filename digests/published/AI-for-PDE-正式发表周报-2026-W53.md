# AI for PDE 正式发表论文追踪周报 · 2026-W53

## 1. 本期概览

- UTC 运行：2026-12-28T01:43:17.529Z；滚动补查窗口：2023-12-28 至 2026-12-28；增量覆盖起点 2026-10-31 01:44:26 UTC（W45 最后成功覆盖终点向前 48 小时）。更早的已有预印本也可复查。
- 原始候选 20 篇，去重后 20 篇（逐题审查计数；19 个稳定标识，另 Origo）。正式状态明确 8 篇；核心 3、扩展 1、排除 6、待人工确认 10。Origo 发表证据明确但缺稳定身份，故正式明确与 pending 重叠 1 篇。
- 新增正式论文身份 4；已有登记预印本状态升级 0；accepted 2、published 2。全部属于历史补录，不是本周新发表。
- 覆盖状态 degraded：选择性检索，部分出版社、会议详情页不可直接访问；未完成全部规则 venue 全量检索，不推进覆盖检查点。

## 2. 趋势总结

本期可核实的新入库论文集中在局部物理通量、潜坐标输运、离散鲁棒性、参数结构保持。对于 UPFM，点云通量和移动参考系是有价值的候选表示；RONOM 有助于建立预算态误差测试；张量 OpInf 则给出结构化参数映射的低成本对照。没有新增确认的 true_foundation_model、通用多物理预训练数据集或 PINN 主类论文，不能据此推断领域整体停滞。对于守恒、复杂几何、跨物理和非自回归任意时间查询仍须分开验证。

## 3. 核心论文

### 1. A meshfree exterior calculus for generalizable and data-efficient learning of physics from point clouds

- 作者：Benjamin D. Shaffer、Brooks Kinch、M. Ani Hsieh、Nathaniel Trask；机构：未独立核实，保留 null。
- 正式状态：accepted；venue：NeurIPS 2026；publisher：null；publication_date：null；DOI：null。
- 正式证据：[官方来源](https://neurips.cc/Downloads/2026)；[arXiv:2605.08436](https://arxiv.org/abs/2605.08436)；此前不在统一表，现作正式身份补录。
- 分类：operator；foundation_model_level：general_pde_solver；selection_tier：core。
- 方法：MEEC 在点云邻接图构造兼容的离散外微分结构，使用局部不变坐标下的共享边通量定律学习未知物理；虚拟几何测度经稀疏 Schur 补求得。
- 数据/物理系统：canonical PDE benchmarks；structural mechanics；训练集规模未核实。
- 泛化：geometry；resolution；boundary conditions；physical parameters。
- 贡献：作者报告在五类经典 PDE 基准上展示从少量数据到新几何、边界条件及参数的迁移，并以 SimJEB 验证结构力学几何泛化。离散通量兼容性提供守恒机制。
- 局限：仍依赖离散稳定性、训练特征覆盖和数值求解；非线性前向求解成本未证明满足固定少步推理，不等于多 PDE 预训练基座。
- 评分（published-v2，相关度/泛化/创新）：4/3/2 = 9/10。
- 代码与数据：未核实，null。

### 2. Advectra: Asymmetric Latent Transport for Non-Stationary Physics

- 作者：Nodens Koren、Thomas Hofmann、Georgios Kissas；机构：未独立核实，保留 null。
- 正式状态：accepted；venue：NeurIPS 2026；publisher：null；publication_date：null；DOI：null。
- 正式证据：[官方来源](https://neurips.cc/Downloads/2026)；[arXiv:2610.05098](https://arxiv.org/abs/2610.05098)；此前不在统一表，现作正式身份补录。
- 分类：operator；foundation_model_level：general_pde_solver；selection_tier：core。
- 方法：用正则化运动学坐标映射解耦源与目标潜空间坐标，使特征聚合和重构采用不同路由，并用几何感知排序的状态空间模型处理全局交互。
- 数据/物理系统：passive scalar transport in Navier–Stokes flows；Rayleigh–Taylor instability；训练集规模未核实。
- 泛化：advection dominated benchmarks；engineering tasks；moving latent frames。
- 贡献：作者报告在 Navier–Stokes 被动标量输运、Rayleigh–Taylor 不稳定性及工程任务中取得良好的预测和泛化效果，为固定潜坐标难以跟踪移动相干结构提供替代。
- 局限：坐标变换不自动保证质量、动量或能量守恒；非定常输运实验不证明跨 PDE 零样本或任意时间查询能力。
- 评分（published-v2，相关度/泛化/创新）：4/3/2 = 9/10。
- 代码与数据：未核实，null。

### 3. RONOM: Reduced-Order Neural Operator Modeling

- 作者：Sven Dummer、Dongwei Ye、Christoph Brune；机构：University of Twente；Xi’an Jiaotong-Liverpool University。
- 正式状态：published；venue：SIAM Journal on Scientific Computing；publisher：SIAM；publication_date：2026-06-23；DOI：10.1137/25m1777700。
- 正式证据：[官方来源](https://epubs.siam.org/doi/10.1137/25M1777700)；[arXiv:2507.12814](https://arxiv.org/abs/2507.12814)；此前不在统一表，现作正式身份补录。
- 分类：operator；foundation_model_level：general_pde_solver；selection_tier：core。
- 方法：结合降阶建模与算子学习，建立离散误差界，研究空间分辨率变化和时间超分辨率。
- 数据/物理系统：具体方程名未由正式摘要核实；训练集规模未核实。
- 泛化：input；spatial resolution；discretization；temporal super-resolution。
- 贡献：正式摘要报告三个数值例子中，采用普通向量网络的 RONOM 具有相当的输入泛化能力，在空间超分辨率和离散鲁棒性上表现更好。
- 局限：未证明跨物理预训练或任意复杂点云泛化；具体误差保证依赖降阶及离散假设。
- 评分（published-v2，相关度/泛化/创新）：4/2/2 = 8/10。
- 代码：[仓库](https://github.com/SCdummer/RONOM)。

## 4. 扩展论文

### Tensor Parametric Hamiltonian Operator Inference

- 作者：Arjun Vijaywargiya、Shane A. McQuarrie、Anthony Gruber；机构：University of Notre Dame；Brigham Young University；Sandia National Laboratories。
- 正式发表：SIAM Journal on Applied Dynamical Systems；SIAM；2026-12-01；DOI 10.1137/25m1756491；[出版商](https://epubs.siam.org/doi/10.1137/25M1756491)；[arXiv:2502.10888](https://arxiv.org/abs/2502.10888)。
- surrogate / surrogate_model / extended；评分 3/1/1 = 5/10。
- 将仿射参数依赖的算子表示为固定张量与参数向量的缩并，用凸最小二乘识别降阶动力学，并允许对称性约束。在扩散系数变化的热方程和波速变化的 Hamiltonian 波方程上演示；可用于设计参数条件化、结构保持的降阶专家。实验是状态线性且仿射参数依赖的问题；尚未证明复杂非线性、多物理耦合或跨几何泛化。不是通用神经算子基座。

## 5. 分类总结

| 主类别 | 入选数 | 说明 |
|---|---:|---|
| operator | 3 | MEEC、Advectra、RONOM |
| surrogate | 1 | Tensor Parametric Hamiltonian Operator Inference |
| foundation_model / data / pinn / enabling | 0 | 本期无新主类入选；不代表无研究进展 |

## 6. Venue 覆盖

| 层次 | 实际检索 | 结果与限制 |
|---|---|---|
| AI/ML | NeurIPS 官方 Downloads、OpenReview、ICML PMLR、JMLR 关键词 | 两篇 NeurIPS 正式接收；Origo 缺 ID；NeurIPS proceedings 未核实；ICLR/TMLR/AAAI/IJCAI 未完整覆盖 |
| 科学机器学习 | Springer Nature / npj AI / Scientific Reports | EUV 已入库；热流耦合候选直达失败；其他 Nature、PNAS、Science Advances、MLST、APL ML 未全面检索 |
| 计算科学 | SIAM SISC/SIADS、JCP DOI、Springer 关键词 | 两篇 SIAM 发表补录；PODNO 已入库；JCP 直达失败；其他计算科学期刊未完整覆盖 |
| 应用数学/物理、科学仿真 | Cambridge JFM、AIP、IOP 关键词 | JFM 结果为高马赫边界层专用应用线索未完成单篇审查；SNOW 已入库；未完整覆盖 APS、GMD、JAMES、Nuclear Fusion 等 |

## 7. 正式发表状态更新

本期统一表未找到四篇入选论文的旧稳定身份或精确归一化标题，故新增四个身份，而不是对既有预印本升级。两篇会议论文仅记 accepted，日期与 DOI 为 null。两篇 SIAM 论文采用出版社 Published online 日期，不使用索引、arXiv 或卷期更新时间。

## 8. 待人工确认

- [Tokeniser Pretraining](https://arxiv.org/abs/2603.05598)：官方 NeurIPS Downloads 精确题名未命中；不推断拒稿。
- [LegONet](https://arxiv.org/abs/2603.07882)：官方 NeurIPS Downloads 未命中；OpenReview 搜索结果为不相关旧视觉论文。
- [UniFluids](https://arxiv.org/abs/2603.22309)：官方名单未命中，未确认正式决定。
- [Autoregression-Free Neural Operators](https://arxiv.org/abs/2605.25413)：官方名单未命中，保留预印本。
- [MeshTok](https://arxiv.org/abs/2606.04366)：官方名单未命中，OpenReview 搜索未获决定。
- [Conditional Neural Whitney Forms](https://doi.org/10.1016/j.jcp.2026.115631)：DOI 直达失败；不把未来卷期或索引日期作为已发表日期。
- [DM-KRR](https://doi.org/10.1016/j.jcp.2026.115675)：DOI 直达失败，身份和在线出版日期仍待核实。
- [Label-free finite-volume-residual training of attention graph neural networks for coupled thermo-fluid fields](https://doi.org/10.1038/s44387-026-00172-5)：出版商索引显示 2026-12-04 在线出版；单篇直接打开失败，全文与泛化范围待复核。
- [Neural general operator networks via Banach fixed point iterations](https://doi.org/10.1007/s44439-026-00009-8)：Springer 官方搜索全文显示 2026-12-22 online/version of record，作者 M. Feischl、Ch. Schwab、F. Zehetgruber；直接打开原文和 DOI 均失败。按严格直接查证要求暂缓入库。
- [Origo](https://proceedings.mlr.press/v306/sun26aa.html)：ICML 2026 PMLR 正式论文集已直读，仍未匹配可靠 arXiv/DOI，按事件契约不写入。作者的算子分裂与 operator bank 设计值得继续跟踪。

本周真实出版线索中特别值得复核的是 GON（2026-12-22）。它把函数空间中的固定点/牛顿迭代展开为网络，并在收缩性、迭代器近似等条件下讨论收敛深度；对固定预算专家耦合的理论分析有价值，但不能把可变迭代深度结论直接理解为固定 O(1) 宏步保证。

### 排除或已入库

- [ANNO](https://arxiv.org/abs/2612.34523)：本周 arXiv 新预印本；未有正式来源证据，不作为正式周报入选。
- [Decoupled Neural Operator](https://arxiv.org/abs/2612.06754)：检索命中 arXiv，未有正式来源证据。
- [PODNO](https://doi.org/10.1137/25m1751372)：已在正式视图，SIAM 官方出版日期 2026-05-11；本次不重复写入。
- [PILNO](https://doi.org/10.1016/j.jcp.2026.115291)：已在正式视图；机构元数据吻合，DOI 直达失败；不重复。
- [EUV PINO](https://doi.org/10.1038/s41598-026-82594-4)：已在正式视图，Springer Nature 搜索结果重现 2026-12-18，非新增。
- [SNOW](https://doi.org/10.3847/2041-8213/aec447)：已在正式视图，IOP 搜索结果重现 2026-12-11，非新增。

## 9. 运行记录

- 结构化证据：[published-2026-W53.json](../../metadata/runs/published-2026-W53.json)；新增事件：[2026-12-28-published.jsonl](../../metadata/inbox/2026-12-28-published.jsonl)。
- 只写 inbox 与结构化记录，由仓库脚本生成统一表、兼容视图和 README；发布结果以运行日志、远程 main 和 CI 为准。
