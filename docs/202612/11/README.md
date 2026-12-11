# 日报 · 2026-12-11

- 最近生成时间：2026-12-11 07:58:52 UTC
- 今日累计更新：2 次
- 今日累计推荐总数：10
- 精读区：10
- 速读区：0

## 今日简报（AI）
今日研究聚焦于**端到端自动驾驶 VLA 的闭环自改进、零推理开销的三维几何内化，以及高可控驾驶世界模型与闭环压测**三条主线。在策略自我进化方面，**InteractVLA** 以非对称动作—转移双 Transformer 把潜空间多步想象交互直接转化为 GRPO 训练经验并在推理期零开销剥离；**HARP** 则通过在线事后反思与测试时前瞻验证，推动策略在困难长尾子集上持续纠偏。

在三维空间感知与仿真加速方面，**GeoAuto** 与 **JoLI** 分别在驾驶 VLA 和 RGB+360° LiDAR 双流驾驶世界模型中验证了“训练期硬几何监督、推理期无损剥离”的高性价比范式；**Speculative Rendering** 将投机解码引入生成式闭环 RL 采样以大幅压缩渲染等待与算力开销，**Seoul Drive Model**、**DriveVerse** 与 **Out of Nowhere** 则从城市级可编程交通世界、可解性校验对抗闭环到免训练弱势道路使用者注入，系统推进了真实感仿真与安全压力测试。

具身机器人方向同步呼应了“高效缩放与实时推理”主题：**Steer-S1** 通过可引导预训练显著拉高世界-动作模型的缩放效率并压低 VLM 调用成本，**RoboLive** 则绕开自回归文本解码、直接从冻结 VLM 的 prefill 潜空间注意力读取连续目标，实现高频实时抓取与操控。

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
