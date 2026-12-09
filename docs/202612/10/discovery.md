# 2026-12-10 多源发现与初筛记录

- **arXiv 抓取与去重**：`cs.RO` / `cs.CV` / `cs.LG` / `cs.AI` 共 499 篇，与既有库去重后 498 篇未读；同步抓取 Hugging Face Daily Papers 50 篇。
- **固定初筛工具**：`daily_triage.py` 命中 300 篇，输出 250 篇候选清单（含驾驶 24 篇，旧作 0 篇）。
- **多源与社交雷达**：在线检索覆盖 arXiv、Hugging Face Daily Papers、X/Twitter 站内线索与小红书站内检索（小红书 2026-12 精确论文直链受站内索引限制未命中，已如实记录，未绕过反爬）。
- **全文核验与闸门结果**：下载并提取 16 篇完整 PDF 正文，两两排序并按锚点打分后经 `codex_daily.assign_daily_tiers` 复算入库 **7 篇**，拒绝 **9 篇**（0 条分数通胀警告）。

## 入库论文（7 篇）
- **[2612.12009] Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving** — 总分 `8.76`（`strong`）
- **[2612.12541] DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling** — 总分 `8.64`（`strong`）
- **[2612.12774] Forget-Me-Not: Long-horizon Visual Memory for Humanoid Control with Large-Scale Reinforcement Learning** — 总分 `8.58`（`strong`）
- **[2612.13438] LeapBot-CE: Learning Cloud-Edge Interfaces for Asynchronous World Action Models** — 总分 `8.36`（`worth_reading`）
- **[2612.13296] Knowing Where It Matters: Branching Off Demonstrations for On-Policy and Corrective Preferences in VLA Post-Training** — 总分 `8.24`（`worth_reading`）
- **[2612.11204] Learn to Drive, Then Drive to Learn: Re-Querying World-Model Experts for One Closed-Loop Policy** — 总分 `8.12`（`worth_reading`）
- **[2612.13518] OverDrive: Fast and Fresh Serving of Vision-Language Driving Programs on Camera Streams** — 总分 `8.06`（`worth_reading`）

## 未过闸门但值得留意的线索（9 篇）
- `[2612.12567]` Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study — 复算分 `7.82`（原因：`below_intake_min_score(7.82<8.0)`）
- `[2612.13257]` BATPriors: Learning Behavior-Aware Trajectory Priors for End-to-End Autonomous Driving — 复算分 `7.72`（原因：`below_intake_min_score(7.72<8.0)`）
- `[2612.12668]` RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation — 复算分 `7.68`（原因：`below_intake_min_score(7.68<8.0)`）
- `[2612.11069]` RoboWorld100: Learning and Evaluating Robot World Models from Diverse Play — 复算分 `7.56`（原因：`below_intake_min_score(7.56<8.0)`）
- `[2612.12919]` PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies — 复算分 `7.52`（原因：`below_intake_min_score(7.52<8.0)`）
- `[2612.13599]` EventPilot: Event Cameras for Dynamic Driving Reasoning and Planning — 复算分 `7.48`（原因：`below_intake_min_score(7.48<8.0)`）
- `[2612.13613]` VLA-HIL: Hardware-Aware Closed-Loop Evaluation of VLA Policies on Embedded Platforms — 复算分 `7.36`（原因：`below_intake_min_score(7.36<8.0)`）
- `[2612.12293]` RAPID: Route-Conditioned Diffusion for Controllable Motion Generation — 复算分 `7.36`（原因：`below_intake_min_score(7.36<8.0)`）
- `[2612.11135]` AnyWM: One World Model Reads Any VLA's Trajectory to Anticipate Hidden Motion — 复算分 `7.32`（原因：`below_intake_min_score(7.32<8.0)`）
