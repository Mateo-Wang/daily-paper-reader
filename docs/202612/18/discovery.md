# 2026-12-18 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整抓取 6 大核心分类、9 轴定向查询、近 3 天更新补扫、5 天 HF Daily/Trending、活跃 Awesome 仓库、6 大顶级实验室官方 RSS 与 Twitter/X 线索反查，共获 **3,581** 篇去重未读 arXiv 候选、`hf_daily.json` 211 篇、活跃 Awesome 仓库 321 篇、6 大实验室 RSS 50 篇与 X/多源线索 10 条，**覆盖缺口为 0**。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/研究者账号执行了 6 条 `site:x.com` 公开索引检索及小红书站内检索；受 X 与小红书登录墙及搜索引擎索引边界限制，未绕过登录墙或反爬，公开索引提取到的 10 条 arXiv 线索已写入 `x_ids.json`（其中 5 条未见论文进入 `x_watchlist` 复核，2 篇入选精读、2 篇归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,322 篇，输出 250 篇初筛清单（含驾驶 88 篇、旧作 25 篇、HF 复核 204 篇、X 线索 5 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表与实验室 RSS 后选出 24 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **24/24** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **14 篇**（6 篇优先精读 + 8 篇常规入库，0 条分数通胀警告；全 24 篇中位数 **7.73**、闸门位中位数 **7.76**、≥8.5 占比 **16.7%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 30 篇当日高价值候选（含实验室官方技术博客）共 **40 篇**归档至首页「高质量候选」板块。

## 入库精读（14 篇）
- **[2612.22746] ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling** — 总分 `8.84`（`priority_reading`）
- **[2612.23913] Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space** — 总分 `8.80`（`priority_reading`）
- **[2612.18627] Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces** — 总分 `8.66`（`priority_reading`）
- **[2612.13532] Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation** — 总分 `8.52`（`priority_reading`）
- **[2612.22573] 360°-JEPA: Latent Prediction Is All You Need** — 总分 `8.40`（`priority_reading`）
- **[2612.17894] RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation** — 总分 `8.40`（`priority_reading`）
- **[2612.21471] LaVLA: Learning Latent Reasoning from Evidence-Action Links in Autonomous Driving** — 总分 `8.22`（`regular_intake`）
- **[2612.14495] Hybrid Episodic-Recurrent Memory-Augmented Vision-Language-Action Models for Long-Horizon Manipulation** — 总分 `8.16`（`regular_intake`）
- **[2612.25745] Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos** — 总分 `8.02`（`regular_intake`）
- **[2611.32029] Do Occupancy World Models Really Follow Actions?** — 总分 `7.96`（`regular_intake`）
- **[2612.24753] Scene2Flow: Evaluating End-to-End Autonomous Driving Beyond the Ego Vehicle** — 总分 `7.80`（`regular_intake`）
- **[2612.19520] ChassisHarness: Physics-Aware Safe Coordination of Autonomous Driving and Intelligent Chassis** — 总分 `7.76`（`regular_intake`）
- **[2612.26920] TrustIntervene: Certified Interventions via World Modeling for Real-Robot Agentic Reinforcement Learning** — 总分 `7.70`（`regular_intake`）
- **[2612.23883] Control First, Robustness Next: Decoupled Representation Learning for Visual RL Generalization** — 总分 `7.62`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.21487]` Thanks for Failing: Better Test-Time Search from Wrong Attempts — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2611.38965]` GenLPO: Generation-Informed Local Preference Optimization for Driving World Models — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.07348]` Multi-Evidence Attention for Autonomous Driving Planners — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.11851]` WorldTruth: Benchmarking Failure Fidelity in Robotic World Models — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.22443]` Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2611.36798]` SReWAM: JEPA-Written TTT-Memory for One-Step World-Action Models — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2611.32483]` CodeWAM: A Code World Action Model for End-to-End Autonomous Driving — 复算分 `7.22`（`below_intake_min_score(7.22<7.6)`）
- `[2612.18668]` Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot — 复算分 `7.16`（`below_intake_min_score(7.16<7.6)`）
- `[2612.11458]` ACUC-FM: Anchored Contextual UtilityCalibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction — 复算分 `6.9`（`below_intake_min_score(6.9<7.6)`）
- `[2612.24283]` Orderbench: A Unified Benchmark for Temporal and Causal Reasoning Across Multimodal, World-Model, and Embodied AI Systems — 复算分 `6.68`（`below_intake_min_score(6.68<7.6)`）
