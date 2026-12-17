# 2026-12-17 多源发现与初筛记录

- **全量抓取与去重**：复用 `run_20261217` 抓取产物（`arxiv_unseen_merged.json` 共 **2,544** 篇去重未读候选；`hf_daily.json` 190 篇、活跃 Awesome 仓库 321 篇、6 大实验室官方 RSS 47 篇及 Twitter/X 公开索引线索 6 条）。
- **覆盖边界与缺口如实记录**：`fetch_manifest.json` 记录了 **16** 项 arXiv API 限流（HTTP 429）与 45 s 超时缺口（涉及 `cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`、部分 9 轴定向查询与外部 ID 补采分片 100–356）；`cs.RO`、`cs.CV`、HF Daily/Trending、Awesome 仓库与 6 大实验室 RSS 均正常完成，且已合并 `arxiv_unseen_merged.json` 补齐。Twitter/X 受登录墙与索引延迟限制，仅记录公开线索（6 条 arXiv ID），未绕过登录墙或反爬。
- **固定初筛工具**：`daily_triage.py` 命中 1,983 篇，输出 250 篇初筛清单（含驾驶 88 篇、旧作 25 篇、HF 复核 161 篇、X 线索 6 篇）。
- **全文核验与闸门结果**：直接复用 `.local-runs/gemini-daily/run_20261217/selected_ids.json`（24 篇），调用固定入口 `src/daily_fulltext.py` 在内存中并行提取 **24/24** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **13 篇**（6 篇优先精读 + 7 篇常规精读，0 条分数通胀警告；全 24 篇中位数 **7.73**、闸门位中位数 **7.78**、≥8.5 占比 **20.8%**、≥9.0 为 **0** 篇）。其余 **11 篇**遗珠连同 36 篇当日未精读高潜力候选（含 X 线索 `SageVLA-A2`、HF 热榜 `360°-JEPA`/`Just-in-Time Worlds`/`Thanks for Failing` 及 NVIDIA Jetson 官方博客）共 **47 篇**归档至首页「高质量候选」板块。

## 入库精读（13 篇）
- **[2612.25437] LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models** — 总分 `8.76`（`priority_reading`）
- **[2612.22941] Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment** — 总分 `8.70`（`priority_reading`）
- **[2612.17896] MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models** — 总分 `8.60`（`priority_reading`）
- **[2612.22942] Track Action Model: Repurposing a 3D Point Tracker as a Generalizable Manipulation Policy** — 总分 `8.56`（`priority_reading`）
- **[2612.26425] Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators** — 总分 `8.50`（`priority_reading`）
- **[2612.22840] Reins: Agentic Autonomous Driving** — 总分 `8.42`（`priority_reading`）
- **[2612.26675] Leaping Beyond the Teacher via Reinforced On-Policy Distillation for Robotic Manipulation** — 总分 `8.26`（`regular_intake`）
- **[2612.20678] Can a Driving World Model Take Both Exits? Shortcut Certificates, Interaction Thresholds, and Observer Error** — 总分 `8.20`（`regular_intake`）
- **[2612.25011] BADAS-3-Edge: A Driving World Model That Runs on the Dashcam** — 总分 `8.10`（`regular_intake`）
- **[2612.22650] WindowWorld0: The Interface Between Video Prediction and Robot Control** — 总分 `8.00`（`regular_intake`）
- **[2612.22613] DriveRSI: Recursive Self-Improvement of World Action Models for End-to-end Autonomous Driving** — 总分 `7.90`（`regular_intake`）
- **[2612.24933] HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling** — 总分 `7.78`（`regular_intake`）
- **[2612.20459] MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation** — 总分 `7.68`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（11 篇）
- `[2612.24126]` NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation — 复算分 `7.58`（`below_intake_min_score(7.58<7.6)`）
- `[2612.21728]` AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2612.25979]` SeamPrune: One Visual-Token Pruner for Any Driving VLA — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2612.26488]` CoLa-WAM: Learning Compact Task-Aware Latents for Real-Time World Action Models — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.24271]` From States to Transitions: Revisiting Representation Alignment in World-Action Models — 复算分 `7.44`（`below_intake_min_score(7.44<7.6)`）
- `[2612.22962]` SuperSafe: Safe Humanoid Whole-Body Control via Constrained Reinforcement Learning — 复算分 `7.44`（`below_intake_min_score(7.44<7.6)`）
- `[2612.17955]` Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.24939]` RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation — 复算分 `7.28`（`below_intake_min_score(7.28<7.6)`）
- `[2612.19314]` Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy — 复算分 `7.16`（`below_intake_min_score(7.16<7.6)`）
- `[2612.26856]` GigaBrain-R0: Recursive Self-Improvement-Empowered Online RL for Precise Robotic Manipulation — 复算分 `6.98`（`below_intake_min_score(6.98<7.6)`）
- `[2612.21380]` DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models — 复算分 `6.88`（`below_intake_min_score(6.88<7.6)`）
