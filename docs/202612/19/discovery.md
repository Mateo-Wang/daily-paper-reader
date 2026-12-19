# 2026-12-19 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整抓取 6 大核心分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`）、9 轴跨分类定向查询、近 3 天更新补扫、5 天 HF Daily/Trending、活跃 Awesome 仓库、6 大顶级实验室官方 RSS 与 Twitter/X 线索反查，共获 **3,857** 篇去重未读 arXiv 候选、`hf_daily.json` 219 篇、活跃 Awesome 仓库 421 篇、6 大实验室 RSS 60 篇与 X/多源线索 8 条，**覆盖缺口为 0**。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/研究者账号执行了 6 条 `site:x.com` 公开索引检索及小红书站内检索、顶级实验室官网检索；受 X 与小红书登录墙及搜索引擎收录边界限制，全程未绕过登录墙或反爬，公开索引提取到的 8 条 arXiv 线索已写入 `x_ids.json`（其中 7 条未见论文进入 `x_watchlist` 复核，1 篇 `APEX` 入选精读、3 篇 `TOSS`/`TimeResGS`/`Parity Replay`/`Noise Schedule Tuning` 等归档高质量候选；Physical Intelligence 官网发布的 `π1` 技术博客同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,482 篇，输出 250 篇初筛清单（含驾驶 88 篇、旧作 25 篇、HF 复核 204 篇、X 线索 7 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表与实验室 RSS 后选出 24 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **24/24** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **14 篇**（6 篇优先精读 + 8 篇常规入库，0 条分数通胀警告；全 24 篇中位数 **7.74**、≥8.5 占比 **20.8%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 32 篇当日高价值候选（含 Physical Intelligence `π1` 及实验室官方技术博客）共 **42 篇**归档至首页「高质量候选」板块。

## 入库精读（14 篇）
- **[2612.29249] Closed-Loop Post-Training of Flow-Matching Policies for Autonomous Driving** — 总分 `8.88`（`priority_reading`）
- **[2612.27831] JEPA-SIM: Render-Free Closed-Loop Driving Simulation** — 总分 `8.76`（`priority_reading`）
- **[2612.28405] Counterfactual Value-Guided Adversarial Training in Self-Play for Robust Autonomous Driving** — 总分 `8.68`（`priority_reading`）
- **[2612.29342] SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation** — 总分 `8.60`（`priority_reading`）
- **[2612.28250] PhotoDAgger: On-Policy Distillation of Self-Play Driving Policies into End-to-End Planners via Render-to-Photo Feature Translation** — 总分 `8.52`（`priority_reading`）
- **[2612.28879] Native-RUA: Learning to Use Robots Beyond Action Policies** — 总分 `8.44`（`priority_reading`）
- **[2612.29037] DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising** — 总分 `8.24`（`regular_intake`）
- **[2612.24836] Mind the Cache: Agentic KV Memory Control for World Action Models** — 总分 `8.14`（`regular_intake`）
- **[2612.29367] DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies** — 总分 `8.02`（`regular_intake`）
- **[2612.25979] SeamPrune: One Visual-Token Pruner for Any Driving VLA** — 总分 `7.94`（`regular_intake`）
- **[2612.28864] APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR** — 总分 `7.90`（`regular_intake`）
- **[2612.24126] NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation** — 总分 `7.80`（`regular_intake`）
- **[2612.29238] WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence** — 总分 `7.68`（`regular_intake`）
- **[2612.26898] WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models** — 总分 `7.64`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.28003]` KART: Key-Value Adapter for Rig Transfer to Generalize a Driving VLA Across Vehicle Platforms — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.25962]` TOSS: Test-Time On-Policy Self-Distillation for Continual Self-Improvement — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.27727]` RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig — 复算分 `7.38`（`below_intake_min_score(7.38<7.6)`）
- `[2612.29072]` PEAR-Go: Learning to Use Robots Efficiently — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.28387]` GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.28074]` UniPLM: Unified Physical Language Model for Autonomous Driving — 复算分 `7.3`（`below_intake_min_score(7.3<7.6)`）
- `[2612.28983]` Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction — 复算分 `7.18`（`below_intake_min_score(7.18<7.6)`）
- `[2612.28172]` CrossViewReasoner: Spatial Reasoning for Active Perception — 复算分 `7.06`（`below_intake_min_score(7.06<7.6)`）
- `[2612.28590]` RoboForcing: Streaming Action-Conditioned World Models across Embodiments — 复算分 `7.06`（`below_intake_min_score(7.06<7.6)`）
- `[2612.26856]` GigaBrain-R0: Recursive Self-Improvement-Empowered Online RL for Precise Robotic Manipulation — 复算分 `6.82`（`below_intake_min_score(6.82<7.6)`）
