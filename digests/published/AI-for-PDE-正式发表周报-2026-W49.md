# AI for PDE 正式发表论文追踪周报 · 2026-W49

> UTC 核验时间：2026-11-30T01:28:07.406Z。规则：published-v2；检索覆盖 degraded，论文正式状态与 Git 发布状态独立。

## 1. 本期概览

- 常规检索窗口：2026-10-31T01:44:26.719Z 至 2026-11-30T01:28:07.406Z；三年回溯下界 2023-11-30，历史预印本复查不限初次提交时间。上次成功覆盖终点 2026-11-02T01:44:26.719Z，本期不推进。
- 原始候选 14 篇（实际人工审查不同标题，不是搜索引擎命中总数），去重后 14；正式状态明确 12；核心 5、扩展 4；新增正式身份 5，既有预印本状态升级 4；待确认 3（其中 Origo 缺稳定 ID，未进入结构化候选）；排除 2。
- 入选 9 篇：published 6，accepted 3；本期最新在线发表为 Scientific Reports 2026-11-29，其他含历史回填。会议日期、索引日期与正式出版日期不混用；未核实精确出版日填 null。

## 2. 趋势总结

- 基础物理联合训练：用简化物理任务提高复杂 PDE 数据效率，与算子专家的预训练思路相关，但尚不能证明独立专家的可组合性。
- 复杂几何与规模：Transolver-3 的分块与缓存、RIGNO 的区域网格、NHMO 的几何边界核、Neural-HSS 的层次低秩结构体现不同的计算与表示策略。NHMO 对稳态扩散算子具有直接启发。
- 稳定性与物理约束：NeurDE 的熵松弛强调粗网格能量耗散；PIELM benchmark 提醒速度与准确率须独立评估；Infinite NO 给出概率核视角。
- 基座模型、多物理、ROM：本轮未新增经独立确认的真正基座模型或专门 ROM；Origo 已有官方论文集，但身份字段不足待补，不把它强行入库。未发现不能解释为领域没有进展。

## 3. 核心论文

### Transolver-3: Scaling Up Transformer Solvers to Industrial-Scale Geometries

- 作者：Hang Zhou；Haixu Wu；Haonan Shangguan；Yuezhou Ma；Huikun Weng；Jianmin Wang；Mingsheng Long；机构：本轮未逐一核实。
- Venue / publisher：ICML 2026 / PMLR；status：published；publication_date：2026-09-29；DOI：null。
- 正式证据：[官方页面](https://proceedings.mlr.press/v306/zhou26ay.html)；[arXiv 2602.04940](https://arxiv.org/abs/2602.04940)（已有预印本正式状态升级）。
- 分类：`operator`；基座级别：`general_pde_solver`；层级：`core`；评分：相关度 4/5，泛化 2/3，创新证据 2/2，总分 8/10。
- 方法：以矩阵乘法结合律优化 slice/deslice，并以几何分块、随机子网格训练及推理物理状态缓存降低内存开销。
- 数据/物理系统：航空与汽车工业仿真。泛化维度：大规模非结构网格；计算规模扩展。
- 核心贡献：论文报告可处理超过 1.6 亿单元的网格，三个高难仿真基准。
- 局限：规模扩展不等于跨 PDE 零样本能力；需要独立测量耦合瞬态、训练与端到端成本。
- 代码：[仓库](https://github.com/thuml/Transolver-3)。

### Neural-HSS: Hierarchical Semi-Separable Neural PDE Solver

- 作者：Pietro Sittoni；Emanuele Zangrando；Angelo Alberto Casulli；Nicola Guglielmi；Francesco Tudisco；机构：本轮未逐一核实。
- Venue / publisher：ICML 2026 / PMLR；status：published；publication_date：2026-09-29；DOI：null。
- 正式证据：[官方页面](https://proceedings.mlr.press/v306/sittoni26a.html)；[arXiv 2602.18248](https://arxiv.org/abs/2602.18248)（已有预印本正式状态升级）。
- 分类：`operator`；基座级别：`general_pde_solver`；层级：`core`；评分：相关度 4/5，泛化 2/3，创新证据 2/2，总分 8/10。
- 方法：以椭圆 PDE 格林函数结构启发分层半可分矩阵参数化，利用低秩远场与局部作用实现数据高效学习。
- 数据/物理系统：三维 Poisson；电磁；流体；生物。泛化维度：多物理领域；低数据量；大规模离散。
- 核心贡献：给出低数据区间的精确性分析，并在约二百万点三维 Poisson 网格验证。
- 局限：理论假设依赖算子结构；不能直接推广为任意强非线性瞬态或跨 PDE 零样本保证。

### Learning Data-Efficient and Generalizable Neural Operators via Fundamental Physics Knowledge

- 作者：Siying (Sydney) Ma；Mehrdad Momeni Zadeh；Mauricio Soroco；Wuyang Chen；Jiguo Cao；Vijay Ganesh；机构：本轮未逐一核实。
- Venue / publisher：ICLR 2026 / ICLR；status：published；publication_date：null（精确在线日期未核实）；DOI：null。
- 正式证据：[官方页面](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b6554ab420ad26328d73e3387613f4e-Abstract-Conference.html)；[arXiv 2602.15184](https://arxiv.org/abs/2602.15184)（已有预印本正式状态升级）。
- 分类：`enabling`；基座级别：`enabling_method`；层级：`core`；评分：相关度 3/5，泛化 3/3，创新证据 2/2，总分 8/10。
- 方法：将原始 PDE 与简化基础物理方程联合学习，不限定具体神经算子架构。
- 数据/物理系统：一维、二维、三维 PDE 基准。泛化维度：物理参数 OOD；合成到真实迁移；多 PDE 基础形式。
- 核心贡献：用简化物理监督改善数据效率和跨分布表现；可为基础算子专家预训练提供对照实验。
- 局限：共享训练不等于独立专家可组合；未证明任意算子组合及耦合轨迹一致性。

### RIGNO: A Graph-based Framework For Robust And Accurate Operator Learning For PDEs On Arbitrary Domains

- 作者：Sepehr Mousavi；Shizheng Wen；Levi E. Lingsch；Maximilian Herde；Bogdan Raonic；Siddhartha Mishra；机构：本轮未逐一核实。
- Venue / publisher：NeurIPS 2025 / NeurIPS；status：published；publication_date：null（精确在线日期未核实）；DOI：10.52202/085713-5018。
- 正式证据：[官方页面](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dcb91f43033bb1d367d1848806dee98d-Abstract-Conference.html)；[arXiv 2501.19205](https://arxiv.org/abs/2501.19205)（正式版本身份匹配）。
- 分类：`operator`；基座级别：`general_pde_solver`；层级：`core`；评分：相关度 4/5，泛化 3/3，创新证据 2/2，总分 9/10。
- 方法：在输入与输出点云之间构建降采样区域网格，通过多尺度图网络实现时空分辨率适配。
- 数据/物理系统：时变与稳态 PDE 基准；不同几何域。泛化维度：空间分辨率；时间分辨率；不规则几何。
- 核心贡献：提供与点云统一求解范式匹配的多尺度图算子。
- 局限：分辨率泛化并不自动意味着未见方程机制泛化；需比较图构建成本和极端几何稳定性。
- 代码：[仓库](https://github.com/camlab-ethz/rigno)。

### Neural Harmonic Measure Operator

- 作者：Jinjin He；Sinan Wang；Yuchen Sun；Bo Zhu；机构：Georgia Institute of Technology（作者项目页）。
- Venue / publisher：NeurIPS 2026 / NeurIPS；status：accepted；publication_date：null（精确在线日期未核实）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；[arXiv 2609.35752](https://arxiv.org/abs/2609.35752)（正式版本身份匹配）。
- 分类：`operator`；基座级别：`general_pde_solver`；层级：`core`；评分：相关度 3/5，泛化 3/3，创新证据 2/2，总分 8/10。
- 方法：学习只依赖几何的调和测度边界核，使用 Walk-on-Spheres 出口样本监督；Poisson 源项另用学习型提升项处理。
- 数据/物理系统：Laplace；Poisson；MCB-B 三维变形状基准；二维基准。泛化维度：边界值；源项；变化几何。
- 核心贡献：在已拟合几何上更换边界或源项时无需重训；对稳态扩散专家的几何与物理核解耦尤其有价值。
- 局限：当前证据集中于 Dirichlet 椭圆问题；不应外推到任意混合边界、变系数或非线性演化。

## 4. 扩展论文

### Learning the Entropic Relaxation: Stable Coarse-Grid Emulation with Neural Discrete Equilibrium

- 作者：Jose Antonio Lara Benitez；Kareem Hegazy；Anastasis Kratsios；Ivan Dokmanić；Maarten V. de Hoop；Michael W. Mahoney；机构：本轮未逐一核实。
- Venue / publisher：NeurIPS 2026 / NeurIPS；status：accepted；publication_date：null（精确在线日期未核实）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；[arXiv 2611.02458](https://arxiv.org/abs/2611.02458)（正式版本身份匹配）。
- 分类：`surrogate`；基座级别：`surrogate_model`；层级：`extended`；评分：相关度 3/5，泛化 1/3，创新证据 2/2，总分 6/10。
- 方法：在神经离散平衡框架中引入熵松弛稳定化，使粗网格学习预测维持耗散机制。
- 数据/物理系统：高雷诺数湍流。泛化维度：极粗网格；长时滚动。
- 核心贡献：作者报告 Re=100000、最低 16×16 网格和数千步滚动的稳定预测；值得用于极端算子专家的稳定性评测。
- 局限：现有证据以特定湍流系统为主，尚不能断言跨方程或复杂几何通用性。 因证据主要集中于支撑技术、应用或基准而归 extended。

### Infinite Neural Operators: Gaussian processes on functions

- 作者：Daniel Augusto de Souza；Yuchen Zhu；Jake Cunningham；Yuri F. Saporito；Diego Mesquita；Marc Deisenroth；机构：本轮未逐一核实。
- Venue / publisher：NeurIPS 2025 / NeurIPS；status：published；publication_date：null（精确在线日期未核实）；DOI：10.52202/085713-4294。
- 正式证据：[官方页面](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bb74d3d956cc960f693716b3595593d7-Abstract-Conference.html)；[arXiv 2510.16675](https://arxiv.org/abs/2510.16675)（正式版本身份匹配）。
- 分类：`enabling`；基座级别：`enabling_method`；层级：`extended`；评分：相关度 3/5，泛化 1/3，创新证据 2/2，总分 6/10。
- 方法：推导神经算子无限宽极限下的函数值高斯过程条件，并计算包括 FNO 在内的协方差与后验。
- 数据/物理系统：PDE 解算子回归。泛化维度：架构先验；不确定性量化。
- 核心贡献：建立算子学习归纳偏置与概率核之间的理论联系。
- 局限：无限宽结果不是有限宽工程模型的误差或推理成本保证。 因证据主要集中于支撑技术、应用或基准而归 extended。

### Neural Quantum Spectral Operator Learning for Solving Partial Differential Equations

- 作者：Chanyoung Kim；Myeonghwan Seong；Yujin Kim；Daniel K. Park；Youngjoon Hong；机构：本轮未逐一核实。
- Venue / publisher：NeurIPS 2026 / NeurIPS；status：accepted；publication_date：null（精确在线日期未核实）；DOI：null。
- 正式证据：[官方页面](https://neurips.cc/Downloads/2026)；[arXiv 2605.27408](https://arxiv.org/abs/2605.27408)（已有预印本正式状态升级）。
- 分类：`pinn`；基座级别：`enabling_method`；层级：`extended`；评分：相关度 3/5，泛化 1/3，创新证据 1/2，总分 5/10。
- 方法：结合 Legendre–Galerkin 弱形式、变分量子线性求解及神经参数嵌入，开展无监督算子学习。
- 数据/物理系统：一维与二维参数 PDE。泛化维度：变化强迫和系数；不同边界条件。
- 核心贡献：作者解决变分量子线性求解的符号歧义，报告相对代表性经典基线的精度提升。
- 局限：复杂度优势依赖有效态制备假设；未证实真实量子硬件上的大规模端到端优势。 因证据主要集中于支撑技术、应用或基准而归 extended。

### Operator-verified benchmarking of 27 physics-informed extreme learning machine variants across diverse partial differential equations

- 作者：Karol Struniawski；机构：Warsaw University of Life Sciences。
- Venue / publisher：Scientific Reports / Springer Nature；status：published；publication_date：2026-11-29；DOI：10.1038/s41598-026-82031-6。
- 正式证据：[官方页面](https://www.nature.com/articles/s41598-026-82031-6)；arXiv：未匹配，使用正式 DOI 身份。
- 分类：`data`；基座级别：`enabling_method`；层级：`extended`；评分：相关度 3/5，泛化 2/3，创新证据 2/2，总分 7/10。
- 方法：对 27 种物理信息极限学习机采用共同的算子级验证协议，独立规定微分算子与初边值、源项，并用解析解验收。
- 数据/物理系统：39 个 PDE 任务；Darcy flow；Navier–Stokes。泛化维度：跨任务比较；随机实现敏感性；误差及耗时。
- 核心贡献：主比较含 860 次试验、31 个模型、39 项任务；速度提升不能等价于普遍精度提升。
- 局限：多重比较校正后未得到普遍准确率或收敛排序；仍是在线早期版本，非最终排版版本。 因证据主要集中于支撑技术、应用或基准而归 extended。

## 5. 分类总结

| published_category | 核心 | 扩展 |
|---|---:|---:|
| foundation_model | 0 | 0 |
| operator | 4 | 0 |
| surrogate | 0 | 1 |
| data | 0 | 1 |
| pinn | 0 | 1 |
| enabling | 1 | 1 |

## 6. Venue 覆盖与限制

| Venue | 核验与结果 |
|---|---|
| ICML 2026 | PMLR 306；2 篇收录，Origo 待补身份；[卷出版日 2026-09-29](https://proceedings.mlr.press/v306/)。|
| ICLR 2026 | 1 篇正式 proceedings；精确在线出版日期未独立核验。|
| NeurIPS 2025 | 2 篇正式主会 proceedings，DOI 已核对。|
| NeurIPS 2026 | 官方 Downloads 检索结果列出 3 篇，按 accepted；直接页面查找超时，virtual 页面 robots 限制，不声称全面覆盖或已正式出版。|
| Scientific Reports / Nature 期刊 | 1 篇在线正式发表，另 2 篇排除；NOEM 与 Deep neural operator for free boundary problems 已在正式兼容视图，不重复收录。|
| JCP、CMAME、SIAM、AIP/等离子体 | 执行选择性关键词检索，没有足够独立证据的新条目；本轮覆盖不完整。|
| JMLR/TMLR/AAAI/IJCAI、其他科学机器学习、应用数学及数据/仿真 venue | 未逐刊完整覆盖，不能以零入选解释为零发表。|

## 7. 正式发表状态更新

| arXiv | 旧状态 | 新状态 | venue | DOI | publication_date |
|---|---|---|---|---|---|
| 2602.04940 | preprint | published | ICML 2026 | null | 2026-09-29 |
| 2602.18248 | preprint | published | ICML 2026 | null | 2026-09-29 |
| 2602.15184 | preprint | published | ICLR 2026 | null | null |
| 2605.27408 | preprint | accepted | NeurIPS 2026 | null | null |

## 8. 待人工确认与排除

- [Origo](https://proceedings.mlr.press/v306/sun26aa.html)：正式 PMLR 论文已核验；作者 Li Sun 等。其全局谱算子与稀疏局部机制分解非常相关，但本轮未获得可独立核实的 arXiv/DOI，保留待确认，不以标题绕过契约。
- [2606.04366](https://arxiv.org/abs/2606.04366)：MeshTok：仅确认 arXiv 身份；NeurIPS 官方列表精确查找超时，保留 preprint。
- [2606.09806](https://arxiv.org/abs/2606.09806)：Topological Neural Operators：仅确认预印本，未取得正式接收/发表证据。
- 排除：[10.1038/s41598-026-81879-y](https://www.nature.com/articles/s41598-026-81879-y)：HAM-PINN 泡沫排液及 Fokker–Planck：已在线发表，未见足够跨任务推广证据，不收录。
- 排除：[10.1038/s41598-026-80497-y](https://www.nature.com/articles/s41598-026-80497-y)：风速多步预测：正式在线发表，当前摘要未建立明确 PDE 求解价值，不收录。

## 9. 运行记录

结构化记录：[`published-2026-W49.json`](../../metadata/runs/published-2026-W49.json)；证据事件：[`2026-11-30.jsonl`](../../metadata/inbox/2026-11-30.jsonl)。生成视图通过仓库脚本重建；历史已存在冲突不自动修改。查询候选计数按稳定身份记录，标题-only Origo 单列。
