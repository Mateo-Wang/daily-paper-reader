# 日报 · 2026-12-27

- 最近生成时间：2026-12-27 13:24:55 UTC
- 今日累计更新：2 次
- 今日累计推荐总数：25
- 精读区：25
- 速读区：0

## 今日简报（AI）
今天收录的研究共同指向一个愈发清晰的分水岭：物理智能正在从“模型能不能在理想条件跑通”转向“**未来视觉信号该落在哪一层、反馈迟到时由谁兜底、训练与评测信号本身到底可不可信**”。在具身策略底座的正面交锋中，**WAM Beats VLA** 通过锁死同构 638M 动作专家与数据日程的受控对照，证实训练期未来视频预测监督才是世界动作模型在 114 项任务与数据扩展上稳胜 VLA 的关键，且推理期免去视频生成即可拿到绝大多数收益；**WAMU** 进一步解剖九种视频-动作耦合机制，揭示共享 softmax 归一化、复用视频主干 KV 与打通动作梯度才是决定域外泛化的隐蔽瓶颈；**Motion World Models（MWMs）** 则把稠密像素运动与相对深度拼进视频主干做训练期辅助监督，部署时单次前向直出动作，与早前的 **Act by Drawing** 等动作接口探索形成呼应。

当模型走下理想实验台进入实时闭环，观测变旧、计算排队与控制截止时间成为决定成败的真正接口。**DR-JEPA** 用仅 30M 参数把航位推算滤波引入潜空间世界模型，在丢帧、延迟与损坏画面下沿真实执行回执维护信念状态；**WM-Horizon** 直接复用世界动作模型内部实测与想象注意力的对数比，免训练动态决定何时停下来重看画面；**PipeKV** 通过逐层渐进刷新混合 KV 将视觉编码与流匹配去噪流水线重叠（与早前的 **CadenceKV** 分别聚焦跨周期条件更新与长时世界模型缓存）；而 **EmbodiedPerf** 则从整机系统视角指出共享 GPU 争抢会引爆底层控制 P99 尾延迟，用同域高优先级流与整图单次提交把人形仿真落地救回高位。与此同时，**DreamTamer**、**FastWhirl** 与 **MF-OPD** 分别从视频世界模型奖励作弊、可微接触动力学双模型悲观优化以及多任务流策略教师置信加权三条路径，直面训练反馈信号本身的失真问题（与早前 **Not All Rollouts Teach** 的样本筛选视角相互映照）。

在自动驾驶方向，今天的几篇核心工作不约而同地拆解了长期被忽视的评测混淆与可靠性隐患，与早前的 **PhiDrive**、**UniPLM**、**FORA** 与 **DriveReGen** 共同拼出高可信驾驶闭环的拼图。**CooperTrace** 指出 V2X 协同预测若只算已匹配轨迹误差会变相奖励漏检难车，将显式受噪跟踪历史、查询门控与延迟注入结合，同时把伙伴特征压至千分之一带宽；**RoboGeo** 用同场景重渲染构建四因子矩阵，戳破“仅改外参矩阵”的鲁棒性假象，揭示不同 BEV 视图变换在跨车型重标定后的巨大几何鸿沟；**DiffScenario** 则借助潜在世界模型度量反事实交互强度来微调扩散场景生成，并在剔除他车无理撞击等伪碰撞后揭露更多真实决策失效。

## 精读区
1. [PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials](/202612/27/2612.32028-phidrive-learning-to-drive-with-physics-inspired-risk-potentials) （8.8/10）
2. [Act by Drawing: Robot Actions as Pixels for World Action Models](/202612/27/2612.32223-act-by-drawing-robot-actions-as-pixels-for-world-action-models) （8.7/10）
3. [WAM Beats VLA on Most Tasks in a Controlled Comparison](/202612/27/2612.41454-wam-beats-vla-on-most-tasks-in-a-controlled-comparison) （8.7/10）
4. [FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction](/202612/27/2612.41130-fora-allocating-gaussians-across-time-for-feed-forward-driving-scene-reconstruction) （8.6/10）
5. [DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision](/202612/27/2612.35193-dr-jepa-dead-reckoning-with-jepa-world-models-for-long-horizon-manipulation-under-unreliable-vision) （8.6/10）
6. [DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space](/202612/27/2612.36641-driveregen-generating-driving-scenes-as-gaussians-in-reconstruction-space) （8.5/10）
7. [From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf](/202612/27/2612.40954-from-policies-to-systems-characterizing-and-optimizing-embodied-ai-execution-with-embodiedperf) （8.5/10）
8. [DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models](/202612/27/2612.39173-dreamtamer-from-lucky-samples-to-reliable-futures-in-action-conditioned-world-models) （8.5/10）
9. [SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation](/202612/27/2612.40948-splatworlds-scaling-visual-environment-diversity-with-3d-gaussian-splatting-world-model-for-generali) （8.4/10）
10. [FastWhirl: Accelerating and Stabilizing Policy Learning for In-Hand Manipulation](/202612/27/2612.39492-fastwhirl-accelerating-and-stabilizing-policy-learning-for-in-hand-manipulation) （8.4/10）
11. [Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration](/202612/27/2612.18396--0-learning-humanoid-dexterous-whole-body-manipulation-from-any-demonstration) （8.4/10）
12. [PipeKV: Low-Latency Inference for Flow-Matching Robot Policies via Progressive KV Refresh](/202612/27/2612.37657-pipekv-low-latency-inference-for-flow-matching-robot-policies-via-progressive-kv-refresh) （8.3/10）
13. [Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models](/202612/27/2612.36557-not-all-rollouts-teach-contrast-and-consensus-in-online-rl-for-video-world-models) （8.2/10）
14. [When to Observe Again: Adaptive Execution Horizons for World Action Models](/202612/27/2612.24268-when-to-observe-again-adaptive-execution-horizons-for-world-action-models) （8.2/10）
15. [WAMU: Understanding How World Action Models Use Video Representations to Generalize](/202612/27/2612.21654-wamu-understanding-how-world-action-models-use-video-representations-to-generalize) （8.2/10）
16. [UniPLM: Unified Physical Language Model for Autonomous Driving](/202612/27/2612.28074-uniplm-unified-physical-language-model-for-autonomous-driving) （8.2/10）
17. [Motion World Models for Robot Control](/202612/27/2612.41448-motion-world-models-for-robot-control) （8.2/10）
18. [PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models](/202612/27/2612.41052-physbarrier-wm-division-free-polytope-control-barriers-stateless-antithetic-dithering-and-structure) （8.0/10）
19. [CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication](/202612/27/2612.37560-coopertrace-cooperative-multi-modal-end-to-end-motion-prediction-via-v2x-communication) （7.9/10）
20. [TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control](/202612/27/2612.30622-tacmimic-tactile-aware-world-model-is-all-you-need-for-dexterous-hand-object-tracking-control) （7.8/10）
21. [RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception](/202612/27/2612.38470-robogeo-benchmarking-camera-geometry-robustness-in-multi-camera-bev-perception) （7.8/10）
22. [CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading](/202612/27/2612.31771-cadencekv-efficient-long-horizon-robotic-world-modeling-via-predictive-kv-cache-offloading) （7.7/10）
23. [Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models](/202612/27/2612.36025-interaction-aware-diffusion-for-safety-critical-scenario-generation-via-latent-world-models) （7.7/10）
24. [Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction](/202612/27/2612.28983-pelican-sim-20-a-unified-world-model-simulator-for-open-world-embodied-interaction) （7.7/10）
25. [MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs](/202612/27/2612.41128-mf-opd-on-policy-distillation-for-multi-task-flow-vlas) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
