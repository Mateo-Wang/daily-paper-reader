# 2026-12-20 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整抓取 6 大核心分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY` 及扩展 `cs.GR`/`eess.IV`/`cs.MA`）、9 轴跨分类定向查询、近 3 天更新补扫、5 天 HF Daily/Trending、活跃 Awesome 仓库、6 大顶级实验室官方 RSS 与 Twitter/X 线索反查，共获 **3,609** 篇去重未读 arXiv 候选、`hf_daily.json` 173 篇、活跃 Awesome 仓库 421 篇、6 大实验室 RSS 59 篇与 X/多源线索 6 条。唯一覆盖缺口为 `huggingface.co/api/daily_papers?date=2026-12-20` 返回 HTTP 400（运行时刻 UTC 为 2026-12-19 19:15，且 12 月 20 日为周日尚未发布当日榜单），其余全部通道 0 错误。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/研究者账号执行了多条 `site:x.com` 公开索引检索及小红书站内检索、顶级实验室官网检索；受 X 登录墙、高级检索算子限制与小红书反爬边界影响，全程未绕过登录墙或验证码，公开索引提取到的 6 条 arXiv 线索已写入 `x_ids.json`（其中 4 条未见论文进入 `x_watchlist` 复核，`Sage-DexMan` 与 `LARO` 经全文精读入库，`DriveVLA-W0` 与 `DexLaWAM` 归档高质量候选；NVIDIA GEAR 官网发布的 `SuperSONIC` 人形感知控制策略及多篇实验室官方技术文章同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,365 篇，输出 318 篇初筛清单（含驾驶 90 篇、旧作 25 篇、HF 复核 158 篇、X 线索 4 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 55、9 轴 Top-10、X 复核表、HF 复核表与实验室 RSS 后选出 24 篇高潜力候选（避开近两日已复核落选条目），调用 `src/daily_fulltext.py` 在内存中并行提取 **24/24** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **14 篇**（6 篇优先精读 + 8 篇常规入库，0 条分数通胀警告；全 24 篇中位数 **7.77**、≥8.5 占比 **20.8%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 35 篇当日高价值候选（含 NVIDIA GEAR `SuperSONIC` 及实验室官方技术博客）共 **45 篇**归档至首页「高质量候选」板块。

## 入库精读（14 篇）
- **[2612.17766] Rethinking Exploration in Online RL with Diffusion-Based Robot Policies** — 总分 `8.84`（`priority_reading`）
- **[2612.28604] Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation** — 总分 `8.76`（`priority_reading`）
- **[2612.28093] End-to-End Driving via Decoupled Camera-LiDAR World Modeling** — 总分 `8.66`（`priority_reading`）
- **[2612.24777] Predicting Semantic Latents for Robust and Efficient World-Action Models** — 总分 `8.60`（`priority_reading`）
- **[2612.24998] Grounding Dexterous World Action Models in Physical Representations** — 总分 `8.52`（`priority_reading`）
- **[2612.27229] Cardea: Learning How Much Robot Policies Should Rely on Imagination** — 总分 `8.44`（`priority_reading`）
- **[2612.12897] What Does It Cost to Go Online? Depth-Scale Consistency in Causal 3D Point Tracking** — 总分 `8.30`（`regular_intake`）
- **[2612.27404] COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks** — 总分 `8.22`（`regular_intake`）
- **[2612.27871] Outcome or Process? Rethinking Supervision for Flow-Matching VLA Policies** — 总分 `8.14`（`regular_intake`）
- **[2612.17955] Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving** — 总分 `8.04`（`regular_intake`）
- **[2612.20218] EgoShift: Bounding the Action-Only Shortcut in Egocentric Spatial Updating for Vision-Language Models** — 总分 `7.96`（`regular_intake`）
- **[2612.26008] LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation** — 总分 `7.84`（`regular_intake`）
- **[2612.10747] How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance** — 总分 `7.70`（`regular_intake`）
- **[2612.29442] DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language** — 总分 `7.64`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.20349]` UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation — 复算分 `7.54`（`recommendation_not_admitted`）
- `[2611.41523]` Interpreting Driving World Models with Spatial Block-Sparse Features — 复算分 `7.46`（`recommendation_not_admitted`）
- `[2612.05243]` StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting — 复算分 `7.44`（`recommendation_not_admitted`）
- `[2612.27471]` Scaling Unattended Evolution of Robot-Use Agents in the Real World — 复算分 `7.4`（`recommendation_not_admitted`）
- `[2612.22378]` MRAS-WM: Test-Time Adaptation of Frozen World Models for Predictive Action Selection — 复算分 `7.38`（`recommendation_not_admitted`）
- `[2612.23828]` Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation — 复算分 `7.36`（`recommendation_not_admitted`）
- `[2612.29096]` Count the constraints, not the tests: verifier diversity in reinforcement learning from execution feedback — 复算分 `7.36`（`recommendation_not_admitted`）
- `[2612.28461]` GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving — 复算分 `7.26`（`recommendation_not_admitted`）
- `[2612.19314]` Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy — 复算分 `7.2`（`recommendation_not_admitted`）
- `[2612.21380]` DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models — 复算分 `7.08`（`recommendation_not_admitted`）
