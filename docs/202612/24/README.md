# 日报 · 2026-12-24

- 最近生成时间：2026-12-23 19:01:16 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：15
- 精读区：15
- 速读区：0

## 今日简报（AI）
今日研究沿着**自动驾驶 VLA 的知行对齐与实时落地、世界动作模型（WAM）的大规模强化学习与持久空间记忆，以及具身实时推理控制与基础三维动态感知**三条主线纵深展开。在自动驾驶方向，五篇工作分别从安全决策对齐、通用底座泛化、实时推理调度、部署后风险校准与多模态几何仿真切入：**RAWD** 揭示 Qwen-Drive 与 DriveVLA-W0 内部时空表征已编码碰撞风险却未被动作专家读取的知行鸿沟，以能量自检锚定与可合并 Q/K LoRA 自蒸馏实现零推理开销降碰撞近三成；**Frontier Models are Strong Closed-Loop Drivers** 首次系统证实零微调通用前沿 VLM 在 Bench2Drive 与 Fail2Drive 连续闭环中匹敌并反超专有模型，且对 BEV、鱼眼与模态偏移极具韧性，并用反事实速度-路径互换锁定纵向控速为核心安全来源；**RT-Glance** 将轨迹走廊视角预选、GBDT 刷新与有界陈旧 KV 缓存叠加单步流匹配，把 Alpamayo 压进 81–82 ms 的 10 Hz 实时线，却也坦诚暴露无条件跳过推理在闭环中推高碰撞的代价；**DARS** 面向已发布冻结词表评分器提出多输出岭回归风险校准弃权切换，免重训即带来 +0.72 至 +1.13 EPDMS 并大幅削减安全损失；**UniDriveDreamer2** 则以深度门控双向几何桥与表面-射线解码对齐原生视频与激光雷达双流扩散，全面刷新 nuScenes 联合生成指标。

在世界动作模型（WAM）与物理动力学主线上，六篇工作密集攻克了真机扩展律、推理加速、长程重访遗忘、稀疏运动先验、接触保真与潜空间拓扑操控六大核心关口。**Scaling RL in World Models** 依托含失败轨迹的多视角 Omni 世界模型与动力学保真度前置过滤流水线，将任务池扩展至 1,024 项并在 228 个未见真机任务上实现 41.58% 到 70.70% 的单调扩展，同时诚实标出插接技能的负相关边界；**CoRe-WAM** 从联合 KL 分解出发提出条件对齐分布匹配蒸馏与 RMS 校准 VJP 动作反传，配合免训练循环动作精修将序列 WAM 提速 19.35 倍且在 LIBERO-Plus Long 反超多步教师；**Atlas** 打破按时间检索帧的惯性，让世界模型自生成俯视地图并借用地图键与 RoPE 实现坐标索引的硬门控空间记忆，在 12,000 帧超长推演中以恒定延迟将重访保持率拉升至 77%；**WhereMoves** 把点轨迹世界模型改造成“先预测哪里会动、再按对比运动组广播位移”，仅生成 1/64 轨迹即大幅超越超采样基线并降低 6 倍以上算力；**Keep-In-Touch (KIT)** 把生成人类视频的接触记录贯穿重定向与可微多物体接触载荷世界模型，2.7 GPU 小时即可训出严格抓稳推车的人形策略并戳破单看交付率的假象；**Topology Governs Steerability** 则在 V-JEPA 2 上严谨证出 S1 闭环拓扑导致的“幽灵态”与自注意力旋转，单层周期样条流形引导闭合 89.4% 预测器差距。

在具身实时控制系统、过程奖励与基础三维追踪方向，四篇工作直击执行流畅度与几何底座瓶颈。**Keep Moving, Robot (AsyncRUA)** 为冻结单步原生机器人智能体打通推测预测、滑动窗口重对齐推测解码、字段级早刹与动作混合，把等待空闲压降 95% 并整体提速 1.45 倍；**FlashRobo** 完整开源“成功门控相对长度 GRPO + 轨迹微调 DFlash2 草稿模型 + 双 B300 NVFP4 持久化巨核”三层加速栈，将 27B 推理 VLM 策略推至 1.37 Hz；**PIVOT** 仅凭单条成功演示从冻结 VLA 中间层融合归一化相位与未归一化对数匹配度，并经留一锚点 CRPS 凸校准，零训练超越重训专用过程奖励模型；**CoWTracker2** 则通过共享网格局部支撑点将特征扭曲引入稀疏点追踪，并利用保留的 VGGT 几何特征以单层线性头直接判别真实世界运动，仅凭合成训练即在 2D/3D 追踪、DriveTrack 与动态光束法平差上全面刷新纪录。

## 精读区
1. [Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation](/202612/24/2612.36909-knowing-is-not-doing-reducing-the-knowing-doing-gap-of-driving-vlas-with-attention-guided-distillati) （8.8/10）
2. [Scaling Reinforcement Learning in World Models for Generalist Embodied Agents](/202612/24/2612.35592-scaling-reinforcement-learning-in-world-models-for-generalist-embodied-agents) （8.7/10）
3. [CoRe-WAM: Condition-Aligned Distillation and Recurrent Action Refinement for Efficient World-Action Models](/202612/24/2612.36925-core-wam-condition-aligned-distillation-and-recurrent-action-refinement-for-efficient-world-action-m) （8.7/10）
4. [Atlas: Persistent Spatial Memory for Map-Grounded World Generation](/202612/24/2612.35528-atlas-persistent-spatial-memory-for-map-grounded-world-generation) （8.6/10）
5. [CoWTracker2: Motion-Aware Sparse Point Tracking by Warping](/202612/24/2612.37752-cowtracker2-motion-aware-sparse-point-tracking-by-warping) （8.5/10）
6. [Frontier Models are Strong Closed-Loop Drivers](/202612/24/2612.37685-frontier-models-are-strong-closed-loop-drivers) （8.4/10）
7. [RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs](/202612/24/2612.35707-rt-glance-context-aware-adaptive-reasoning-for-driving-vlas) （8.3/10）
8. [DARS: Risk-Calibrated Trajectory Switching for Frozen Scorers in End-to-End Autonomous Driving](/202612/24/2612.36469-dars-risk-calibrated-trajectory-switching-for-frozen-scorers-in-end-to-end-autonomous-driving) （8.2/10）
9. [WhereMoves: Informative and Efficient Point Trajectory WAMs by Anticipating Where Motion Will Occur](/202612/24/2612.36837-wheremoves-informative-and-efficient-point-trajectory-wams-by-anticipating-where-motion-will-occur) （8.1/10）
10. [Keep Moving, Robot](/202612/24/2612.35234-keep-moving-robot) （8.1/10）
11. [FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning](/202612/24/2612.36461-flashrobo-your-vlm-is-a-robot-policy-via-real-time-reasoning) （7.9/10）
12. [PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations](/202612/24/2612.36440-pivot-reference-calibrated-progress-from-vision-language-action-representations) （7.9/10）
13. [UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation](/202612/24/2612.20349-unidrivedreamer2-geometry-guided-dual-stream-diffusion-for-joint-driving-video-and-lidar-generation) （7.8/10）
14. [Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2](/202612/24/2612.18975-topology-governs-steerability-geometry-and-causal-control-of-physical-variables-in-v-jepa-2) （7.7/10）
15. [Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video](/202612/24/2612.37691-keep-in-touch-kit-preserving-task-critical-contact-in-humanoid-loco-manipulation-using-generated-hum) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
