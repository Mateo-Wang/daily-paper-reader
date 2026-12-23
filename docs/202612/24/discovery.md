# 2026-12-24 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、10 条跨分类定向查询、2 条近 3 天更新查询、`cs.RO` 公告补检（505 条）、4 天 HF Daily + Trending（178 篇）、活跃 Awesome 仓库（530 篇）、6 大顶级实验室官方 RSS（36 篇，0 错误）与外部 ID 反查（383/383 全部解析），共获 **3,982** 篇去重未读 arXiv 候选。覆盖缺口两处已如实记录于当日审计：`cs.CV` 公告页 `pastweek` 返回不完整列表（1,305 条与页眉计数不符），以及运行时刻 UTC 仍处 2026-12-23 导致 `huggingface.co/api/daily_papers?date=2026-12-24` 返回 HTTP 400。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/核心研究者账号执行了 6 条 `site:x.com` 公开索引检索，并同步检索小红书、OpenReview 与顶级实验室官网博客；全程严格遵守 X 登录墙、高级 `from:` 检索算子限制与小红书反爬边界，未绕过任何登录墙或验证码。从公开索引提取 4 条 arXiv 线索写入 `x_ids.json`（3 条未见进入 `x_watchlist` 复核，其中 `CoSiT` 经全文核验作为遗珠归档，`Offline Abstract World Model for Autonomous Racing` 亦归档高质量候选；实验室官方博客如 BAIR Population Serving、NVIDIA/HF Microduck 与 LiquidAI LFM3-DFlash2 同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,558 篇，输出 355 篇初筛清单（含新增复核 105 篇、待核线索 21 篇、驾驶 90 篇、旧作 25 篇、HF 复核 167 篇、X 线索 3 篇，并核对了 `revisions.json` 中的 1 篇修订 `2611.35684v2`）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表、待核线索与实验室 RSS 后选出 25 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **25/25** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **15 篇**（6 篇优先精读 + 9 篇常规入库，0 条分数通胀警告；全 25 篇中位数 **7.80**、≥8.5 占比 **20.0%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 35 篇当日高价值候选（含实验室官方技术博客）共 **45 篇**归档至首页「高质量候选」板块。

## 入库精读（15 篇）
- **[2612.36909] Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation** — 总分 `8.80`（`priority_reading`）
- **[2612.35592] Scaling Reinforcement Learning in World Models for Generalist Embodied Agents** — 总分 `8.74`（`priority_reading`）
- **[2612.36925] CoRe-WAM: Condition-Aligned Distillation and Recurrent Action Refinement for Efficient World-Action Models** — 总分 `8.66`（`priority_reading`）
- **[2612.35528] Atlas: Persistent Spatial Memory for Map-Grounded World Generation** — 总分 `8.58`（`priority_reading`）
- **[2612.37752] CoWTracker2: Motion-Aware Sparse Point Tracking by Warping** — 总分 `8.50`（`priority_reading`）
- **[2612.37685] Frontier Models are Strong Closed-Loop Drivers** — 总分 `8.44`（`priority_reading`）
- **[2612.35707] RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs** — 总分 `8.32`（`regular_intake`）
- **[2612.36469] DARS: Risk-Calibrated Trajectory Switching for Frozen Scorers in End-to-End Autonomous Driving** — 总分 `8.20`（`regular_intake`）
- **[2612.36837] WhereMoves: Informative and Efficient Point Trajectory WAMs by Anticipating Where Motion Will Occur** — 总分 `8.14`（`regular_intake`）
- **[2612.35234] Keep Moving, Robot** — 总分 `8.10`（`regular_intake`）
- **[2612.36461] FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning** — 总分 `7.92`（`regular_intake`）
- **[2612.36440] PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations** — 总分 `7.88`（`regular_intake`）
- **[2612.20349] UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation** — 总分 `7.80`（`regular_intake`）
- **[2612.18975] Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2** — 总分 `7.74`（`regular_intake`）
- **[2612.37691] Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video** — 总分 `7.74`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.34071]` CoSiT: Construct, Simulate, and Transfer for Real-to-Sim-to-Real Robot Manipulation — 复算分 `7.58`（`below_intake_min_score(7.58<7.6)`）
- `[2612.36341]` Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2612.36153]` Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.29683]` When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.36753]` HA-WAM: Hierarchical and Asymmetric Representation Supervision for V-JEPA World-Action Models — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.36206]` PlanSpan: Learning Adaptive Execution Horizons for Vision-Language-Action Models — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.36946]` VSAP: Visual Servoing as Policies -- Agentic Design for Real-Time Manipulation — 复算分 `7.40`（`below_intake_min_score(7.4<7.6)`）
- `[2612.36972]` JEPA Dots 2: Toward General Physical Intelligence — 复算分 `7.30`（`below_intake_min_score(7.3<7.6)`）
- `[2612.36166]` MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs — 复算分 `7.28`（`below_intake_min_score(7.28<7.6)`）
- `[2612.30103]` DriveDiffuse: Iterative Multi-Camera Diffusion Feedback for Structured Driving Scene Reconstruction — 复算分 `7.12`（`below_intake_min_score(7.12<7.6)`）
