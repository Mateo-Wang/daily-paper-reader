# 2026-12-13 研究摘要（Research Digest）

今日研究紧密围绕**世界模型从“会画视频”走向“真可控、可交互、可落地的物理底座”**展开三条主线。在世界模型真实性与可控性审计上，**Driving World Models Move the Camera, Not the Scene** 用真实重定时 LiDAR 与双目视差揭穿六大开源驾驶世界模型“相机动了但场景几何没动”的假可控，并定位出规划—几何通道错配；**NaviX-WAM** 则从联合生成内部切入，以 TCAC 稀疏跨模态锚点与 VISTA 轨迹对齐直接缩小视觉与动作脱节鸿沟；**Nostos** 用 0.115% 参数的双槽像素重投影与 Null 槽注意力为流式世界模型补上转身回访的场景持久性。

在高效世界-动作建模与具身规模化上，**AR-WAM** 用无条件因果历史 KV 缓存叠加单步纯噪声未来与 Dr. GRPO，让单前视相机在 NAVSIM 冲上 94.0 PDMS 且延迟压至 133 ms；**DFM-WAM** 证明 2.3B 纯离散流匹配搭配转移核精确相消 PPO 与视觉变化奖励，即可追平乃至反超 5B–8B 连续基线；**TouchWAM** 以统一触觉潜空间、手部槽位与 8,048 小时人机语料并配高频触觉反射全面刷新触觉灵巧操作榜单且全量开源；**Entangle** 则借严格时空对齐的 V2V 人类演示与同任务对比学习打通零微调上下文操作泛化。

在端到端闭环规划与 4D 神经仿真底座上，**NaviDrive** 将 SD 地图长视界导航显式拆解为五类元动作与解码器级隔离专家，配合 3DGS 反事实导航增广在 Odyssey 闭环飙升 20 分；**STRIDE** 与 **IGGLoop** 分别沿着多模态 PTv3 自监督实例分解与 176M 无位姿 Looped Transformer 两条路线推进可编辑前馈 4D 驾驶重建；**Making the World React Realistically** 首次打通视觉闭环 MARL 背景车与 3D 锚定动态车灯，而 **WorldOcc** 反其道而行之，用无参数刚性参考帧算子配 91K 对抗策略跑出 1270 FPS 闭环占据仿真并揭示开闭环脱钩。

## 今日入选论文速览（12 篇）
- **[Driving World Models Move the Camera, Not the Scene](#/202612/13/2611.15260-driving-world-models-move-the-camera-not-the-scene)**（8.80）：揭穿驾驶世界模型只动相机不动场景的假可控，用免训练几何重定时合成显著修复。
- **[TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models](#/202612/13/2612.09653-touchwam-unification-unlocks-scale-for-tactile-dexterous-world-action-models)**（8.72）：统一触觉灵巧手数据格式并引入触觉反射，八千小时预训练登顶多项基准并全量开源。
- **[AR-WAM: Efficient Streaming World-Action Modeling for Autonomous Driving](#/202612/13/2611.21851-ar-wam-efficient-streaming-world-action-modeling-for-autonomous-driving)**（8.64）：把因果历史缓存配单步未来预测引入驾驶世界动作模型，单摄更快且NAVSIM冲上94分。
- **[DFM-WAM: Discrete Flow Matching World–Action Models from Pretraining to Post-Training](#/202612/13/2611.39651-dfm-wam-discrete-flow-matching-worldaction-models-from-pretraining-to-post-training)**（8.60）：纯离散流匹配打造小体积世界动作模型，精确消除转移核并联合视觉变化奖励在线强化学习。
- **[NaviDrive: Navigation Reasoning with Intent-Specific Experts for End-to-End Autonomous Driving](#/202612/13/2612.07032-navidrive-navigation-reasoning-with-intent-specific-experts-for-end-to-end-autonomous-driving)**（8.52）：先推理五类导航元动作再路由专用规划专家，配合3DGS反事实增广令闭环导航分暴涨20点。
- **[Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction](#/202612/13/2612.02742-towards-self-supervised-generalizable-and-decomposable-4d-driving-scene-reconstruction)**（8.44）：Waabi提出自监督前馈4D重建模型STRIDE，用点云Transformer无标注分解动态目标。
- **[Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving](#/202612/13/2611.22691-making-the-world-react-realistically-a-closed-loop-interactive-world-model-for-autonomous-driving)**（8.24）：把闭环视觉强化学习、补缺高斯与意图车灯融入驾驶仿真，背景车交互与画质双升。
- **[Nostos: Towards Place Permanence in Interactive World Generation](#/202612/13/2612.04759-nostos-towards-place-permanence-in-interactive-world-generation)**（8.12）：仅增0.115%参数为流式世界模型挂上3D投影记忆与空槽注意力，转身回访不失真。
- **[IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction](#/202612/13/2611.41178-iggloop-instance-grounded-gaussian-looped-transformer-for-feed-forward-4d-driving-scene-reconstructi)**（8.04）：用循环Transformer和三类实例查询统一无位姿4D重建，提速3.45倍且支持实例资产编辑。
- **[Beyond Joint Generation: Learning Visual–Action Consistency in World Action Models for Cross-Embodiment Navigation](#/202612/13/2612.05977-beyond-joint-generation-learning-visualaction-consistency-in-world-action-models-for-cross-embodimen)**（7.98）：揭示世界动作模型视觉与动作脱节鸿沟，用锚点补全和轨迹对齐拉齐跨本体导航。
- **[Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts](#/202612/13/2611.28732-entangle-scaling-human-video-in-context-world-action-models-across-unseen-tasks-and-contexts)**（7.88）：视频转译造时空对齐人类演示，配合同任务对比学习让世界动作模型零样本泛化新任务与新工具。
- **[WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors](#/202612/13/2611.36881-worldocc-a-real-time-occupancy-simulator-towards-closed-loop-evaluation-with-diverse-and-learnable-t)**（7.70）：甩开重型神经世界模型，靠刚性参考帧变换与轻量对抗策略跑出千帧级闭环占据仿真。
