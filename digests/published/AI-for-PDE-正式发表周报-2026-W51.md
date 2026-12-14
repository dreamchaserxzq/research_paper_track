# AI for PDE 正式发表论文追踪周报 · 2026-W51

> 检索时间 UTC：2026-12-14T01:05:06Z 至 2026-12-14T01:08:50.944Z。常规覆盖 2026-10-31 至 2026-12-14；三年回溯窗口 2023-12-14 至 2026-12-14，历史预印本复查不受时间限制。选择性检索，状态 degraded，不推进 W45 成功终点。

## 1. 本期概览

| 指标 | 数量 |
|---|---:|
| 原始逐题候选 / 去重后 | 16 / 16 |
| 正式状态明确（含已入库 PILNO、无稳定 ID 的 Origo） | 13 |
| 核心 / 扩展 | 6 / 2 |
| 正式发表 / 接收（入选） | 2 / 6 |
| 既有预印本状态升级 / 新身份 | 5 / 3 |
| 待确认 / 排除 | 5 / 3 |

原始候选为实际逐题整理的候选，不是引擎返回总数；正式明确与 pending 有交集（正式论文身份/元数据尚待确认）。NeurIPS 会议结束不自动等同 proceedings 出版；六篇暂记 accepted，日期和 DOI 均留空。

## 2. 趋势与研究判断

本次主要体现四条路线：三维自编码表征与在线生成；无需注意力的多算子上下文条件化；求解器监督的后训练和动力学稳定性审计；高分辨率非规则湍流与随机 PDE 评测。复杂几何方面，GeoTransolver 的跨层几何上下文可与共享专家适配对照。PINN、ROM 和新生成式求解器本次未获得足够新证据入选，不代表这些方向没有进展。对于 UPFM，应分别测试算子专家的局部响应、组合后的长时误差和跨几何/分辨率行为；SaT 的自回归训练结果不能直接作为非自回归连续查询的证据。

## 3. 核心论文

### Tadpole: Autoencoders as Foundation Models for 3D PDEs with Online Learning

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：Qiang Liu；Felix Koehler；Benjamin Holzschuh；Nils Thuerey；机构：TUM。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2605.15284](https://arxiv.org/abs/2605.15284) · [代码](https://github.com/tum-pbs/tadpole)；原库状态：preprint。
- 分类：`foundation_model`；基座层级：`true_foundation_model`；层级：`core`；评分（相关度/泛化/价值）：5+3+2=10/10。
- 方法：合成三维 PDE 场在线生成；单通道空间块自编码预训练，LoRA、潜变量映射与跳连适配动力学。
- 数据、实验和贡献：多物理场表示、重建、动力学与生成任务；在线生成减少存储/I/O，论文报告等效数百 TB 数据规模。
- 泛化轴：多物理、分辨率、下游任务。
- 局限：预训练目标是重建而非直接求解；新动力学仍需适配，不能据此认定任意 PDE 零样本预测。

### In-Context Multi-Operator Learning with DeepOSets

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：Shao-Ting Chiu；Aditya Nambiar；Ali Syed；Jonathan W. Siegel；Ulisses Braga-Neto；机构：Texas A&M University。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2512.16074](https://arxiv.org/abs/2512.16074)；原库状态：preprint。
- 分类：`operator`；基座层级：`general_pde_solver`；层级：`core`；评分（相关度/泛化/价值）：4+3+2=9/10。
- 方法：DeepSets 与 DeepONet 结合，使用无序输入—输出样例集合条件化算子，无注意力、非自回归。
- 数据、实验和贡献：证明特定连续算子族的上下文通用逼近；Burgers、Darcy 和初边值问题检验多算子学习。
- 泛化轴：跨算子、上下文样例。
- 局限：需要上下文样例；理论存在性不代表任意物理零样本或有限预算误差保证。

### SPDEBench: An Extensive Benchmark for Learning Stochastic PDEs

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：Yuantu Zhu；Zheyan Li；Dai Shi；Luke Thompson；Oliver Nash；Jose Miguel Lara Rangel；Siran Li；Bingguang Chen；Rongchan Zhu；Qi Meng；Hao Ni；机构：未独立核实。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2505.18511](https://arxiv.org/abs/2505.18511) · [代码](https://github.com/DeepIntoStreams/SPDEBench)；原库状态：preprint。
- 分类：`data`；基座层级：`enabling_method`；层级：`core`；评分（相关度/泛化/价值）：3+3+2=8/10。
- 方法：统一常规与奇异随机 PDE 数据、数值离散及重整化处理，对比神经算子与数值基线。
- 数据、实验和贡献：早期预印本包含随机波动、Navier–Stokes、KdV、Phi^4 等；作者正式版仓库报告 1–3D 与周期/Dirichlet 边界。
- 泛化轴：跨随机 PDE、维度、边界、噪声。
- 局限：随机噪声采样及重整化影响可比性；不能只用逐点误差评价随机解。正式标题和作者相对早期预印本有变化，作者代码页直接链接同一 arXiv。

### Solver-as-Teacher: Solver-Guided On-Policy Post-Training Framework for PDE Foundation Models

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：Hao Wei；Shangzhe Li；Nils Thuerey；机构：TUM / UNC Chapel Hill / MCML。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2611.37497](https://arxiv.org/abs/2611.37497) · [代码](https://github.com/tum-pbs/Solver-as-Teacher)；原库状态：未入库。
- 分类：`enabling`；基座层级：`enabling_method`；层级：`core`；评分（相关度/泛化/价值）：3+3+2=8/10。
- 方法：学生自回归访问状态后，数值求解器从该状态生成多步纠正目标，在线策略后训练以减轻分布偏移。
- 数据、实验和贡献：七个 2D/3D PDE 基准、六种基座；作者报告 24 个分布内模型任务对中 23 个最优，七个参数偏移基准均最优；相对 SFT 最大 RMSE 降幅 90%。
- 泛化轴：跨基座、跨 PDE、参数偏移。
- 局限：训练需要数值教师，成本不能忽略；结果针对自回归，不等价于任意时刻直接查询。

### TurtLES: A Large-Scale Benchmark for Turbulent 3D Neural PDE Surrogates

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：Jarno Platenburg；Armand Kassaï Koupaï；Paola Cinnella；Patrick Gallinari；机构：未独立核实。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2611.09567](https://arxiv.org/abs/2611.09567)；原库状态：未入库。
- 分类：`data`；基座层级：`enabling_method`；层级：`core`；评分（相关度/泛化/价值）：3+2+2=7/10。
- 方法：隐式 LES 生成三维圆柱尾流数据；论文报告约 14 TB、400 条轨迹，每条 400 帧，每帧 300–1100 万点。
- 数据、实验和贡献：覆盖几何、Reynolds 数和攻角变化；评估长时稳定性、小尺度能量衰减及大规模非规则网格。
- 泛化轴：几何、Reynolds 数、攻角、长时。
- 局限：主要局限于尾流与剪切层转捩，不是跨所有 PDE 的基准；原始数据体量大。

### GeoTransolver: Learning Physics on Irregular Domains using Multi-scale Geometry Aware Physics Attention Transformer

- 正式状态：accepted；Venue：NeurIPS 2026；Publisher：未核实；publication_date：null（未确认正式出版）；DOI：null。
- 作者：正式作者列表待核验；早期 arXiv 首作者 Corey Adams；机构：未独立核实。
- [正式证据](https://neurips.cc/Downloads/2026) · [arXiv 2512.20399](https://arxiv.org/abs/2512.20399)；原库状态：未入库。
- 分类：`operator`；基座层级：`general_pde_solver`；层级：`core`；评分（相关度/泛化/价值）：4+2+2=8/10。
- 方法：GALE 把物理切片自注意力与几何/全局/边界上下文交叉注意力结合，多尺度球查询提取上下文并跨层复用。
- 数据、实验和贡献：早期预印本报告 DrivAerML、SHIFT-SUV、SHIFT-Wing 的几何与工况泛化；PhysicsNeMo 实现。
- 泛化轴：复杂几何、工况、数据效率。
- 局限：正式作者列表与早期版本存在扩充，OpenReview 验证页受限，本期作者字段留空；身份由相同标题正文、首作者和方法匹配。跨物理证据不充分。

## 4. 扩展论文

### A neural operator framework for data-driven discovery of stability and receptivity in physical systems

- 正式状态：published；Venue：PNAS；Publisher：National Academy of Sciences；publication_date：2026-10-16；DOI：10.1073/pnas.2526451123。
- 作者：Chengyun Wang；Liwei Chen；Nils Thuerey；机构：TUM / Beijing Institute of Astronautical Systems Engineering。
- [正式证据](https://www.pnas.org/doi/10.1073/pnas.2526451123) · [arXiv 2604.19465](https://arxiv.org/abs/2604.19465)；原库状态：preprint。
- 分类：`enabling`；基座层级：`enabling_method`；层级：`extended`；评分（相关度/泛化/价值）：3+2+2=7/10。
- 方法：训练动力学代理并自动微分 Jacobian，从观测轨迹提取平衡点、周期轨道不稳定模态与最优受迫响应。
- 数据、实验和贡献：典型动力系统、高维流动、真实气候数据；无需显式控制方程，适合检查专家学习的响应机制。
- 泛化轴：不同动力系统、稳定性、受迫响应。
- 局限：不是通用 PDE 前向求解器；可靠性依赖代理导数精度与数据覆盖。
- 入选 extended 原因：高价值支撑/特定物理代理，不是独立跨物理通用求解器。

### Neural operator transformers capture bifurcating drift-wave turbulence in fusion plasma simulations

- 正式状态：published；Venue：Physics of Plasmas；Publisher：AIP Publishing；publication_date：2026-07-20；DOI：10.1063/5.0333446。
- 作者：Johannes J. van de Wetering；Ben Zhu；机构：LLNL / Columbia University。
- [正式证据](https://pubs.aip.org/pop/collection/844091/Papers-from-the-2026-Sherwood-Fusion-Theory) · [arXiv 2603.05730](https://arxiv.org/abs/2603.05730)；原库状态：preprint。
- 分类：`surrogate`；基座层级：`surrogate_model`；层级：`extended`；评分（相关度/泛化/价值）：2+1+2=5/10。
- 方法：以改进 Hasegawa–Wakatani 双场模型研究漂移波湍流与带状流耦合分岔，微调 Transformer 神经算子。
- 数据、实验和贡献：统一代理覆盖准稳态湍流、非线性饱和、湍流抑制及带状流出现等罕见动力学。
- 泛化轴：罕见动力学、参数工况。
- 局限：仅约化等离子体模型，不能外推至全装置回旋动理学；出版商单篇页面受限，AIP 专刊目录核实 DOI 和作者，日期来自出版商版式转载。
- 入选 extended 原因：高价值支撑/特定物理代理，不是独立跨物理通用求解器。

补充证据：[SPDEBench 作者仓库](https://github.com/DeepIntoStreams/SPDEBench)（连接正式题名与早期 arXiv）；[SaT 作者项目](https://tum-pbs.github.io/Solver-as-Teacher/)；[AIP 正式专刊](https://pubs.aip.org/pop/collection/844091/Papers-from-the-2026-Sherwood-Fusion-Theory) 与 [出版商版式转载](https://www.researchgate.net/publication/410608395_Neural_operator_transformers_capture_bifurcating_drift-wave_turbulence_in_fusion_plasma_simulations)（在线 2026-07-20，单篇 DOI 页面暂未直读）。

## 5. 分类总结

| 类别 | 入选 |
|---|---:|
| foundation_model | 1 |
| operator | 2 |
| data | 2 |
| enabling | 2 |
| surrogate | 1 |

## 6. Venue 覆盖

| 层级 / 来源 | 本期执行与结果 |
|---|---|
| AI/ML | NeurIPS 2026 官方 Downloads 定向确认 6 篇；ICML 2026 PMLR 复查 Origo；未完整扫描 ICLR/JMLR/TMLR/AAAI/IJCAI。 |
| 科学机器学习 | PNAS 1 篇补录；Nature 近期定向检索发现工作台论文，专用任务排除；Nature MI/NCS、Science Advances、MLST、APL ML 未系统覆盖。 |
| 计算科学 | JCP 与 Neural Networks DOI 页面访问受限；未全面覆盖 CMAME/CPC/SISC/JSC/Computational Mechanics。 |
| 应用数学与物理 | Physics of Fluids 两篇排除；JFM/PRF/PRE/PRR/Chaos 未完整覆盖。 |
| 数据与仿真 | Physics of Plasmas 1 篇补录；GMD/JAMES/Nuclear Fusion/Computational Materials Science 未完整覆盖。 |

## 7. 正式发表状态更新

| arXiv | 原状态 → 当前 | Venue | DOI / 正式日期 |
|---|---|---|---|
| 2605.15284 | preprint → accepted | NeurIPS 2026 | null / null |
| 2512.16074 | preprint → accepted | NeurIPS 2026 | null / null |
| 2505.18511 | preprint → accepted | NeurIPS 2026 | null / null |
| 2611.37497 | 新增身份 → accepted | NeurIPS 2026 | null / null |
| 2611.09567 | 新增身份 → accepted | NeurIPS 2026 | null / null |
| 2512.20399 | 新增身份 → accepted | NeurIPS 2026 | null / null |
| 2604.19465 | preprint → published | PNAS | 10.1073/pnas.2526451123 / 2026-10-16 |
| 2603.05730 | preprint → published | Physics of Plasmas | 10.1063/5.0333446 / 2026-07-20 |

## 8. 待人工确认和排除

- **MeshTok**（2606.04366）：官方 Downloads 无准确标题；不推断拒稿。
- **Topological Neural Operators**（2606.09806）：官方 Downloads 未找到准确完整标题；不推断拒稿。
- **Physics-Informed Laplace Neural Operator**（2602.12706）：已在正式视图，JCP DOI 一致；出版商 DOI 页面访问失败，日期暂不补填，待查正式 online 日期。
- **Physics-encoded convolutional neural operators**（10.1016/j.neunet.2026.109309）：PubMed 有期刊元数据，出版商 DOI 直达失败；待查证官方详情及去重身份。
- **Origo**：[PMLR 正式页面](https://proceedings.mlr.press/v306/sun26aa.html)已确认，尚无符合当前 inbox 契约的 arXiv/DOI；不创建标题-only 事件。

排除：

- [Physics-guided hybrid Fourier neural operator for force-response field prediction of a machine-tool worktable](https://doi.org/10.1038/s41598-026-83590-4)：2026-12-09 出版商在线页面；专用工作台任务，通用贡献证据不足。
- [A physics-informed neural network framework with thermochemical modeling for rapid prediction of multicomponent rocket plume flows in the continuum regime](https://doi.org/10.1063/5.0361124)：2026-12-02 AIP；专用非反应羽流，跨物理/几何能力未证实。
- [DeepONet-assisted DeepMMnet for full-field reconstruction of Rayleigh–Taylor and tilted-rig turbulent mixing](https://doi.org/10.1063/5.0344306)：2026-11-04 AIP；本次作为特定重建应用排除，可作后续领域资料。

## 9. 覆盖与可复现性

真实查询与候选保存于 `metadata/runs/published-2026-W51.json`。官方接收名单与正式期刊页面的证据分别保存；来源失败和未覆盖 venue 不能视为零新增。原有冲突不覆盖。本期采用 inbox → build → check，不直接修改生成视图。
