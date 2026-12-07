# PDE 基座模型与 AI for PDE 论文追踪

追踪架构与预训练、数据与评测、下游适配，以及通用 AI 求解 PDE 方法。

[论文目录](docs/PAPER_CATALOG.md) · [重点论文对照](docs/RESEARCH_COMPARISON.md) · [全部日报与周报](docs/DIGEST_INDEX.md) · [操作说明](docs/OPERATIONS.md)

当前注册表 **518** 条；去重集 **407** 个 arXiv ID；**8** 项待核验冲突。历史发表状态为记录中的声明，核验程度见各条目。

## 最新日报

<!-- DIGEST_START -->

| 日期 | 报告 |
|---|---|
| 2026-11-14 | [PDE-FM-日报-20261114.md](digests/PDE-FM-日报-20261114.md) |
| 2026-11-13 | [PDE-FM-日报-20261113.md](digests/PDE-FM-日报-20261113.md) |
| 2026-11-12 | [PDE-FM-日报-20261112.md](digests/PDE-FM-日报-20261112.md) |
| 2026-11-11 | [PDE-FM-日报-20261111.md](digests/PDE-FM-日报-20261111.md) |
| 2026-11-10 | [PDE-FM-日报-20261110.md](digests/PDE-FM-日报-20261110.md) |
| 2026-11-09 | [PDE-FM-日报-20261109.md](digests/PDE-FM-日报-20261109.md) |
| 2026-11-08 | [PDE-FM-日报-20261108.md](digests/PDE-FM-日报-20261108.md) |
| 2026-11-07 | [PDE-FM-日报-20261107.md](digests/PDE-FM-日报-20261107.md) |
| 2026-11-06 | [PDE-FM-日报-20261106.md](digests/PDE-FM-日报-20261106.md) |
| 2026-11-05 | [PDE-FM-日报-20261105.md](digests/PDE-FM-日报-20261105.md) |
| 2026-11-04 | [PDE-FM-日报-20261104.md](digests/PDE-FM-日报-20261104.md) |
| 2026-11-03 | [PDE-FM-日报-20261103.md](digests/PDE-FM-日报-20261103.md) |

<!-- DIGEST_END -->

## 正式发表周报

<!-- PUBLISHED_DIGEST_START -->

- [AI-for-PDE-正式发表周报-2026-W50](digests/published/AI-for-PDE-正式发表周报-2026-W50.md)
- [AI-for-PDE-正式发表周报-2026-W49](digests/published/AI-for-PDE-正式发表周报-2026-W49.md)
- [AI-for-PDE-正式发表周报-2026-W48](digests/published/AI-for-PDE-正式发表周报-2026-W48.md)
- [AI-for-PDE-正式发表周报-2026-W47](digests/published/AI-for-PDE-正式发表周报-2026-W47.md)
- [AI-for-PDE-正式发表周报-2026-W46](digests/published/AI-for-PDE-正式发表周报-2026-W46.md)
- [AI-for-PDE-正式发表周报-2026-W45](digests/published/AI-for-PDE-正式发表周报-2026-W45.md)
- [AI-for-PDE-正式发表周报-2026-W44](digests/published/AI-for-PDE-正式发表周报-2026-W44.md)
- [AI-for-PDE-正式发表周报-2026-W35](digests/published/AI-for-PDE-正式发表周报-2026-W35.md)
- [AI-for-PDE-正式发表周报-2026-W34](digests/published/AI-for-PDE-正式发表周报-2026-W34.md)
- [AI-for-PDE-正式发表周报-2026-W33](digests/published/AI-for-PDE-正式发表周报-2026-W33.md)
- [AI-for-PDE-正式发表周报-2026-W32](digests/published/AI-for-PDE-正式发表周报-2026-W32.md)
- [AI-for-PDE-正式发表周报-2026-W31](digests/published/AI-for-PDE-正式发表周报-2026-W31.md)

<!-- PUBLISHED_DIGEST_END -->

## 运行与数据质量

- [遗漏日报恢复记录](docs/RECOVERY_20260912.md)：保留分支原始正文和提交来源。
- [数据质量与冲突报告](docs/reports/DATA_QUALITY.md)：缺失字段、历史重复入选和待核验信息。
- [历史运行日志](run_log.md)与[正式发表日志](run_log_published.md)：原始声明不重写；新运行使用结构化记录。
- 状态回填尚无独立执行证据；本次离线归并不计作联网状态复查。
- 外部调度器当前配置尚未核验。更新仓库提示词后须按操作说明同步部署，才能对后续定时任务生效。

## 本地命令

```bash
python scripts/papertrack.py build
python scripts/papertrack.py check
python -m unittest discover -s tests -v
python scripts/papertrack.py search "foundation"
python scripts/publish.py audit-branches
```

## 维护约定

新增论文与修正写入 `metadata/inbox/*.jsonl`；主表、去重集和本页由程序生成。
原始快照保存在 `metadata/history/2026-09-12/`，分周原始文件继续保留作证据。
方向与评分见 [TAXONOMY](docs/TAXONOMY.md)，发表判定见 [PUBLISHED_CRITERIA](docs/PUBLISHED_CRITERIA.md)，发布只暂存明确列出的任务文件。
