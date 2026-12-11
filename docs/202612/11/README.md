# 日报 · 2026-12-11

- 最近生成时间：2026-12-11 07:58:52 UTC
- 今日累计更新：2 次
- 今日累计推荐总数：10
- 精读区：10
- 速读区：0

## 今日简报（AI）
2026-12-11 经多通道全窗口抓取（固化工具 `src/daily_fetch.py` 回扫补齐 3,061 篇未见 arXiv 候选与 236 篇 HF Daily，零覆盖缺口）及 `src/daily_triage.py` 初筛后，累计全文精读 21 篇并经三维锚点校准与代码闸门筛选（中位数 7.48，≥8.5 占比 14.3%，零通胀警告），共入库 10 篇（自动驾驶 8 篇、具身机器人 2 篇；优先精读 5 篇）。今日主线高度聚焦于**驾驶 VLA 想象交互自改进、零推理延迟 3D/LiDAR 几何内化与可编程驾驶世界模型**：InteractVLA（8.70）以非对称动作—转移双 Transformer 闭合多步想象交互 GRPO 并在 Bench2Drive 达 91.13 DS；GeoAuto（8.68）与 JoLI（8.32）分别在驾驶 VLA 与驾驶世界模型中验证了“训练期硬几何监督 + 推理期零开销剥离”的最优性价比；Speculative Rendering（8.56）将生成式闭环 RL 采样成本削减 42%；Seoul Drive Model（8.44）与 DriveVerse（8.20）分别推进了城市级可编程交通世界模型与可解性校验对抗闭环评测；具身方向则由 Steer-S1（8.42）和 RoboLive（8.08）分别突破可引导世界动作模型缩放与冻结 VLM 注意力免解码实时控制。

## 精读区
1. [InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction](/202612/11/2612.14504-interactvla-self-improving-autonomous-driving-through-imagined-interaction) （8.7/10）
2. [GeoAuto: Output-Level Geometry Supervision for Driving VLAs](/202612/11/2612.15210-geoauto-output-level-geometry-supervision-for-driving-vlas) （8.7/10）
3. [Scalable Rollout Generation for Generative Driving Simulators](/202612/11/2612.13933-scalable-rollout-generation-for-generative-driving-simulators) （8.6/10）
4. [Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds](/202612/11/2612.11222-seoul-drive-model-turning-real-world-streets-into-programmable-driving-worlds) （8.4/10）
5. [Steer-S1: Scaling World-Action Models via Steerability Pretraining](/202612/11/2612.15277-steer-s1-scaling-world-action-models-via-steerability-pretraining) （8.4/10）
6. [HARP: Hindsight Reflection Autonomously Improves Robot Policies](/202612/11/2612.13865-harp-hindsight-reflection-autonomously-improves-robot-policies) （8.3/10）
7. [Boosting Driving World Models with LiDAR Supervision](/202612/11/2612.17126-boosting-driving-world-models-with-lidar-supervision) （8.3/10）
8. [DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation](/202612/11/2612.17071-driveverse-agentic-driving-world-modeling-for-generation-simulation-and-evaluation) （8.2/10）
9. [Out of Nowhere: Geometry-Grounded, Training-Free Insertion of Vulnerable Road Users for Stress-Testing Driving Models](/202612/11/2612.14180-out-of-nowhere-geometry-grounded-training-free-insertion-of-vulnerable-road-users-for-stress-testing) （8.2/10）
10. [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](/202612/11/2612.15093-robolive-real-time-robot-manipulation-with-vision-language-models-through-latent-grounding) （8.1/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
