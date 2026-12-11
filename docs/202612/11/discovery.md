# 2026-12-11 多源发现与初筛记录（含全窗口回扫补录）

## 检索与多源覆盖（已固化 `src/daily_fetch.py`）
- **固化三通道全窗口抓取**：`src/daily_fetch.py` 对 `cs.RO` / `cs.CV` / `cs.AI` / `cs.LG` / `eess.SY` 按 `submittedDate` 完整分页回溯 5 天，叠加 3 组跨分类定向主题查询（14 天窗口）及近 5 天 HF Daily Papers（236 篇）并反查缺失 ID，共去重召回 **3,061 篇未见候选，`coverage_gaps = 0`**。
- **修复背景**：首轮临时脚本因固定截断 `max_results=120` 且 `urllib` 遇 `IncompleteRead` 静默丢弃 `cs.LG` 与 12-10 HF Daily，漏掉了 `2612.11222`（Seoul Drive Model）与 `2612.14504`（InteractVLA）等重点论文；固化 `src/daily_fetch.py` 后全量补回。
- **初筛**：`src/daily_triage.py` 在 3,061 篇候选中命中 1,796 篇，生成 250 篇平衡清单（驾驶 88 篇、旧作 0 篇），`2612.11222` 排第 49 名（`triage_score=12.5`，三通道同时命中）。
- **官网与社交线索**：覆盖 Waymo、Wayve、NVIDIA、DeepMind 官方动态（属行业报告动态，留作线索）；X/Twitter 与小红书受限于登录与索引壁垒，未绕过反爬。

## 全文精读与闸门筛选（21 选 10）
- 全部 21 篇候选均下载完整 PDF 并提取 `.txt` 全文核验；三维校准打分中位数 **7.48**，≥8.5 占比 **14.3%**（3/21），≥9.0 为 **0**，零分数通胀警告。
- **入库（10 篇：驾驶 8 篇、具身 2 篇）**：`2612.14504` InteractVLA (8.70)、`2612.15210` GeoAuto (8.68)、`2612.13933` Speculative Rendering (8.56)、`2612.11222` Seoul Drive Model (8.44)、`2612.15277` Steer-S1 (8.42)、`2612.17126` JoLI (8.32)、`2612.13865` HARP (8.32)、`2612.17071` DriveVerse (8.20)、`2612.14180` Out of Nowhere (8.18)、`2612.15093` RoboLive (8.08)。
- **闸门拒绝（11 篇，均低于 7.6 门槛）**：`2612.15177` Atom-0.5 (7.48)、`2612.09138` THING (7.48)、`2612.02825` You Better Be Sure (7.44)、`2612.14646` RoboEscape (7.42)、`2612.16215` ODSE (7.40)、`2612.14682` PACE (7.38)、`2612.16123` IGAC (7.32)、`2612.17181` 3D Coding Survey (7.24)、`2612.15629` OOD-Aware Planning (7.16)、`2612.00190` LLM/VLM World Models Survey (7.02)、`2612.14212` Physical AI Coach (6.84)。
