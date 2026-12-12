# 日报 · 2026-12-13

- 最近生成时间：2026-12-12 18:59:55 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：12
- 精读区：12
- 速读区：0

## 今日简报（AI）
今日研究紧密围绕**世界模型从“会画视频”走向“真可控、可交互、可落地的物理底座”**展开三条主线。在世界模型真实性与可控性审计上，**Driving World Models Move the Camera, Not the Scene** 用真实重定时 LiDAR 与双目视差揭穿六大开源驾驶世界模型“相机动了但场景几何没动”的假可控，并定位出规划—几何通道错配；**NaviX-WAM** 则从联合生成内部切入，以 TCAC 稀疏跨模态锚点与 VISTA 轨迹对齐直接缩小视觉与动作脱节鸿沟；**Nostos** 用 0.115% 参数的双槽像素重投影与 Null 槽注意力为流式世界模型补上转身回访的场景持久性。

在高效世界-动作建模与具身规模化上，**AR-WAM** 用无条件因果历史 KV 缓存叠加单步纯噪声未来与 Dr. GRPO，让单前视相机在 NAVSIM 冲上 94.0 PDMS 且延迟压至 133 ms；**DFM-WAM** 证明 2.3B 纯离散流匹配搭配转移核精确相消 PPO 与视觉变化奖励，即可追平乃至反超 5B–8B 连续基线；**TouchWAM** 以统一触觉潜空间、手部槽位与 8,048 小时人机语料并配高频触觉反射全面刷新触觉灵巧操作榜单且全量开源；**Entangle** 则借严格时空对齐的 V2V 人类演示与同任务对比学习打通零微调上下文操作泛化。

在端到端闭环规划与 4D 神经仿真底座上，**NaviDrive** 将 SD 地图长视界导航显式拆解为五类元动作与解码器级隔离专家，配合 3DGS 反事实导航增广在 Odyssey 闭环飙升 20 分；**STRIDE** 与 **IGGLoop** 分别沿着多模态 PTv3 自监督实例分解与 176M 无位姿 Looped Transformer 两条路线推进可编辑前馈 4D 驾驶重建；**Making the World React Realistically** 首次打通视觉闭环 MARL 背景车与 3D 锚定动态车灯，而 **WorldOcc** 反其道而行之，用无参数刚性参考帧算子配 91K 对抗策略跑出 1270 FPS 闭环占据仿真并揭示开闭环脱钩。

## 精读区
1. [Driving World Models Move the Camera, Not the Scene](/202612/13/2611.15260-driving-world-models-move-the-camera-not-the-scene) （8.8/10）
2. [TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models](/202612/13/2612.09653-touchwam-unification-unlocks-scale-for-tactile-dexterous-world-action-models) （8.7/10）
3. [AR-WAM: Efficient Streaming World-Action Modeling for Autonomous Driving](/202612/13/2611.21851-ar-wam-efficient-streaming-world-action-modeling-for-autonomous-driving) （8.6/10）
4. [DFM-WAM: Discrete Flow Matching World–Action Models from Pretraining to Post-Training](/202612/13/2611.39651-dfm-wam-discrete-flow-matching-worldaction-models-from-pretraining-to-post-training) （8.6/10）
5. [NaviDrive: Navigation Reasoning with Intent-Specific Experts for End-to-End Autonomous Driving](/202612/13/2612.07032-navidrive-navigation-reasoning-with-intent-specific-experts-for-end-to-end-autonomous-driving) （8.5/10）
6. [Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction](/202612/13/2612.02742-towards-self-supervised-generalizable-and-decomposable-4d-driving-scene-reconstruction) （8.4/10）
7. [Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving](/202612/13/2611.22691-making-the-world-react-realistically-a-closed-loop-interactive-world-model-for-autonomous-driving) （8.2/10）
8. [Nostos: Towards Place Permanence in Interactive World Generation](/202612/13/2612.04759-nostos-towards-place-permanence-in-interactive-world-generation) （8.1/10）
9. [IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction](/202612/13/2611.41178-iggloop-instance-grounded-gaussian-looped-transformer-for-feed-forward-4d-driving-scene-reconstructi) （8.0/10）
10. [Beyond Joint Generation: Learning Visual–Action Consistency in World Action Models for Cross-Embodiment Navigation](/202612/13/2612.05977-beyond-joint-generation-learning-visualaction-consistency-in-world-action-models-for-cross-embodimen) （8.0/10）
11. [Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts](/202612/13/2611.28732-entangle-scaling-human-video-in-context-world-action-models-across-unseen-tasks-and-contexts) （7.9/10）
12. [WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors](/202612/13/2611.36881-worldocc-a-real-time-occupancy-simulator-towards-closed-loop-evaluation-with-diverse-and-learnable-t) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
