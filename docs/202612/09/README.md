# 日报 · 2026-12-09

- 最近生成时间：2026-12-08 18:40:22 UTC
- 今日累计更新：4 次
- 今日累计推荐总数：10
- 精读区：10
- 速读区：0

## 今日简报（AI）
今日（2026-12-09）经多源检索与 `daily_triage.py` 初筛（570→407→250），共对 22 篇全文提取候选完成两两比较与锚点校准打分，经 `daily_scoring.py` 闸门筛选入库 10 篇（其中优先精读 4 篇、驾驶方向 5 篇）。主线聚焦四大突破：一是测试时适应与几何接地（ActionTTT 以单步 4D 几何切线核元更新刷新 NAVSIM 94.8 PDMS 与 Bench2Drive 97.07 DS，Self-Regulated Online Adaptation 补齐在线更新缩放与提交门控）；二是世界模型表征与效率范式重构（HiDi 证明 768 维未压缩 DINOv2 空间可稳定生成 16s 驾驶视频，DPC 用 context-only 梯度截断统一去噪生成与端到端 JEPA，LinearEWM 与 WE-Dream 分别用线性射线适配器与混合路由将机器人世界仿真与 16B 人形 WAM 推入秒级/30Hz 实时运行）；三是反事实纯视觉奖励与 3D 空间接口（RELACS 以 50M 模型实现真车风险零样本排序并将训练数据砍半，Despa 以 GPE+尾部 DoPE 解决 VLM 空间坍塌，StereoViT 用纯 ViT 双目单次前向登顶五大榜单）；四是实时异步闭环评测（RAMACoBench 打破同步锁步假象，暴露重型驾驶模型在物理时间流逝下的排名反转）。

## 精读区
1. [ActionTTT: Geometry-Grounded Test-Time Training for Driving Action Models](/202612/09/2612.11112v1-actionttt-geometry-grounded-test-time-training-for-driving-action-models) （8.6/10）
2. [HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space](/202612/09/2612.04834v1-hidi-long-horizon-world-model-pretraining-in-high-dimensional-semantic-space) （8.6/10）
3. [Counterfactual Reward Learning for Autonomous Driving](/202612/09/2612.10382v1-counterfactual-reward-learning-for-autonomous-driving) （8.5/10）
4. [Denoising Predictive Coding: End-to-End Generative World Models](/202612/09/2612.07941v1-denoising-predictive-coding-end-to-end-generative-world-models) （8.4/10）
5. [RAMACoBench: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints](/202612/09/2612.10347v1-ramacobench-a-real-time-asynchronous-closed-loop-benchmark-for-autonomous-driving-under-realistic-te) （8.4/10）
6. [LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator](/202612/09/2612.10559v1-linearewm-linear-time-action-conditioned-embodied-world-model-as-robot-simulator) （8.3/10）
7. [StereoViT: Stereo Vision Transformer for Robust Robot Manipulation](/202612/09/2612.07985v1-stereovit-stereo-vision-transformer-for-robust-robot-manipulation) （8.2/10）
8. [WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention](/202612/09/2612.10741v1-we-dream-generalizable-humanoid-world-action-models-with-latent-action-pretraining-and-routed-attent) （8.2/10）
9. [Self-Regulated Online Adaptation for End-to-End Driving](/202612/09/2612.09568v1-self-regulated-online-adaptation-for-end-to-end-driving) （8.1/10）
10. [Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry](/202612/09/2612.09691v1-despa-resolving-spatial-collapse-in-vlms-via-depth-grounded-geometry) （8.0/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。


[查看检索覆盖、来源限制与待核验线索](#/202612/09/discovery)

[宏观脉络、正反证据与盲区反查](#/202612/09/research_digest)
