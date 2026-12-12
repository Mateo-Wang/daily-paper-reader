# 2026-12-13 多源发现与初筛记录

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类、9 轴跨分类定向查询、v2/v3 更新补扫、5 天 HF Daily + Trending（183 篇）、活跃 Awesome 仓库、6 大实验室官方 RSS 及 Twitter/X 线索合并，共得 **3,596** 篇未读候选，coverage_gaps=0。
- **固定初筛工具**：`daily_triage.py` 命中 2,325 篇，输出 250 篇候选清单（含驾驶 88 篇、旧作 25 篇、HF 复核 172 篇、X 线索 4 篇）。
- **Twitter/X 与多源社交覆盖**：执行 5 条 `site:x.com` 公开索引检索及官方博客/OpenReview/知乎检索，提取 6 条 X 线索 ID（其中 4 篇未读进入 `x_watchlist`，2 篇 `2611.28732`/`2612.14342` 纳入全文核验）。受 X 登录墙与搜索索引延迟限制，仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书精确直链受站内索引限制未命中。
- **全文核验与闸门结果**：下载并提取 22 篇完整 PDF 正文（未在仓库留存 `.pdf`/`.txt`），两两排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **12 篇**（6 篇优先精读 + 6 篇常规精读，0 条分数通胀警告），其余 10 篇高分遗珠连同 16 篇 shortlist 高潜力未精读论文已一并归档至首页「高质量候选」板块。

## 入库精读（12 篇）
- **[2611.15260] Driving World Models Move the Camera, Not the Scene** — 总分 `8.80`（`priority_reading`）
- **[2612.09653] TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models** — 总分 `8.72`（`priority_reading`）
- **[2611.21851] AR-WAM: Efficient Streaming World-Action Modeling for Autonomous Driving** — 总分 `8.64`（`priority_reading`）
- **[2611.39651] DFM-WAM: Discrete Flow Matching World–Action Models from Pretraining to Post-Training** — 总分 `8.60`（`priority_reading`）
- **[2612.07032] NaviDrive: Navigation Reasoning with Intent-Specific Experts for End-to-End Autonomous Driving** — 总分 `8.52`（`priority_reading`）
- **[2612.02742] Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction** — 总分 `8.44`（`priority_reading`）
- **[2611.22691] Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving** — 总分 `8.24`（`regular_intake`）
- **[2612.04759] Nostos: Towards Place Permanence in Interactive World Generation** — 总分 `8.12`（`regular_intake`）
- **[2611.41178] IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction** — 总分 `8.04`（`regular_intake`）
- **[2612.05977] Beyond Joint Generation: Learning Visual–Action Consistency in World Action Models for Cross-Embodiment Navigation** — 总分 `7.98`（`regular_intake`）
- **[2611.28732] Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts** — 总分 `7.88`（`regular_intake`）
- **[2611.36881] WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors** — 总分 `7.70`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2611.32483]` CodeWAM: A Code World Action Model for Autonomous Driving — 复算分 `None`（`below_intake_min_score(7.54<7.6)`）
- `[2611.32029]` Do Occupancy World Models Really Follow Actions? — 复算分 `None`（`below_intake_min_score(7.52<7.6)`）
- `[2612.14342]` RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models — 复算分 `None`（`below_intake_min_score(7.48<7.6)`）
- `[2611.38965]` GenLPO: Generation-Informed Local Preference Optimization for Driving World Models — 复算分 `None`（`below_intake_min_score(7.42<7.6)`）
- `[2612.13006]` HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning — 复算分 `None`（`below_intake_min_score(7.4<7.6)`）
- `[2612.11851]` WorldTruth: Benchmarking Failure Fidelity in Robotic World Models — 复算分 `None`（`below_intake_min_score(7.34<7.6)`）
- `[2612.01352]` CoMeT-VLA: Towards Compact Driving Decisions through Trajectory Feedback — 复算分 `None`（`below_intake_min_score(7.34<7.6)`）
- `[2611.39553]` AWAM-0: Agentic World Action Model for Embodied Intelligence — 复算分 `None`（`below_intake_min_score(7.24<7.6)`）
- `[2611.36798]` SReWAM: JEPA-Written TTT-Memory for One-Step World-Action Models — 复算分 `None`（`below_intake_min_score(7.2<7.6)`）
- `[2612.11458]` ACUC-FM: Anchored Contextual Utility-Calibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction — 复算分 `None`（`below_intake_min_score(6.76<7.6)`）
