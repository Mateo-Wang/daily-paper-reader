# 日报 · 2027-01-01

- 最近生成时间：2026-12-31 19:01:16 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：16
- 精读区：16
- 速读区：0

## 今日简报（AI）
今日收录的论文高度聚焦于一个核心追问：**世界模型与仿真环境究竟在多大程度上可信，又该放在哪一环才能真正转化为可靠的闭环控制？**在仿真可信度与评测科学这一主线上，多篇实证研究直接撕开了宏观均值掩盖的真相：LIBERO 上的配对动作回放分析发现，视频奖励判通过的世界模型轨迹原样放回物理仿真有 **27.0%** 会失败，且人类盲评几乎难以肉眼识别，把“单条合成动作能否复用”与“策略重新看真环境能否做成”彻底划清了界限；KITTI 里程计十五年基准审计则揪出雷达方位角、外参偏航与球面投影等五项互相遮掩的系统误差，证明榜单小数点后两位的刷分早已低于噪声地板。顺着“把物理真实性钉死”的方向，**Dual-Sim** 用物理引擎算出的运动学直接给流匹配做带噪播种并与状态专家互锁，兼顾长程动作跟随与跨本体泛化；**TOWER** 与 **RoboMurphy** 则分别从实测静动摩擦对齐的双臂叠叠乐、以及连环物理陷阱配无陷阱孪生对照切入，用进度率、非目标扰动与空转平台期暴露了纯二值成功率掩盖的过程短板。

在自动驾驶方向，今日工作清晰呈现了“未来预测究竟该花在离线、训练还是推理期”的路线对照。**LaGym** 将昂贵的实景重建留在离线造偏轨分支，把在线强化学习（Tree-GRPO）与测试时搜索全搬进冻结 DINOv2 潜空间，打通了无渲染的闭环策略优化；**ESD** 走极致量产轻量路线，在固定 64-token 瓶颈中做单向导航隔离，并把 +0.5 秒动态世界模型完全压进训练期实现零推理开销；**StreetWorld** 作为外部 3DGS 闭环裁判，通过图像与自车状态 2×2 替换及 2/10 Hz 频率扫描，揭示了不同端到端架构的隐蔽过拟合与高频抖动代价；**CodeDrive** 用可执行场景代码解耦 3D 反事实编辑与扩散渲染；而免训练的 **MotionWorld** 仅靠自车位姿变换与历史多锚点刚体外推就在双核 CPU 跑出 265 FPS，叠加 1.58M 残差网即在 4D 占据预测登顶，再次提醒社区必须先把几何基线算清。

在具身策略架构与真实部署一侧，焦点集中在“动作头究竟读到了什么，以及信息送到时是否已经失真或过期”。记忆与数据扩展上，**TideWAM** 将历史视觉锚点、交互细节与未来预测拆给三个独立归一化专家并按去噪步动态门控，让 1B 模型化解长历史稀释；**WeaveWAM** 借助块级非对称因果掩码把 6 万小时开源人类视频织入 31B 稀疏底座，且推理期直接跳过未来视频生成。部署抗退化与系统调度上，**BasisMerge** 通过保护奇异子空间和方向级响应过滤缓解多任务 VLA 持续合并遗忘；**COPC** 靠无关提示探测与目标掩码保护免训练压制桌面常接触物捷径；**CR-VLA** 把 H.265 压缩退化抽成先验直连动作头，在真实限速波动下把真机成功率猛提 32.5 个百分点；**ROCADE** 则将多卡异构 VLA 的阶段并发干扰拆解为施压与受压两项快速标定，显著放大了满足严格 p98 延迟门槛的机群承载上限。

## 精读区
1. [Do Successful World Model Rollouts Survive Action Replay? A Paired Analysis of Vision-Language-Action Policies in LIBERO](/202701/01/2612.47436-do-successful-world-model-rollouts-survive-action-replay-a-paired-analysis-of-vision-language-action) （8.9/10）
2. [LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models](/202701/01/2612.48061-lagym-optimizing-autonomous-driving-through-closed-loop-interaction-with-latent-world-models) （8.8/10）
3. [TideWAM: A Lightweight World-Action Model with Dynamic Memory Routing for Robotic Manipulation](/202701/01/2612.47704-tidewam-a-lightweight-world-action-model-with-dynamic-memory-routing-for-robotic-manipulation) （8.7/10）
4. [Dual-Sim: Interlocked Physical-Generative World Simulator for Robotic Manipulation](/202701/01/2612.48815-dual-sim-interlocked-physical-generative-world-simulator-for-robotic-manipulation) （8.6/10）
5. [When Two Wrongs Almost Make a Right: Systematic Errors in the KITTI Odometry Benchmark](/202701/01/2612.47511-when-two-wrongs-almost-make-a-right-systematic-errors-in-the-kitti-odometry-benchmark) （8.6/10）
6. [CR-VLA: Compression-Robust Vision-Language-Action Models for Remote Deployment](/202701/01/2612.48262-cr-vla-compression-robust-vision-language-action-models-for-remote-deployment) （8.4/10）
7. [Characterizing and Predicting Stage Contention in Heterogeneous Vision-Language-Action Serving](/202701/01/2612.47940-characterizing-and-predicting-stage-contention-in-heterogeneous-vision-language-action-serving) （8.3/10）
8. [StreetWorld: A Photorealistic Closed-Loop Simulator for Benchmarking Autonomous Driving](/202701/01/2612.47804-streetworld-a-photorealistic-closed-loop-simulator-for-benchmarking-autonomous-driving) （8.2/10）
9. [TOWER: A Physically Grounded Benchmark for Contact-Rich, Long-Horizon Bimanual Manipulation](/202701/01/2612.47800-tower-a-physically-grounded-benchmark-for-contact-rich-long-horizon-bimanual-manipulation) （8.2/10）
10. [WeaveWAM: Weaving Public Human and Robotic Data into a Causal World Action Model](/202701/01/2612.48085-weavewam-weaving-public-human-and-robotic-data-into-a-causal-world-action-model) （8.0/10）
11. [RoboMurphy: Benchmarking Closed-Loop Recovery of Robot-Use Agents under Chained Physical Traps](/202701/01/2612.47970-robomurphy-benchmarking-closed-loop-recovery-of-robot-use-agents-under-chained-physical-traps) （7.9/10）
12. [Rethinking 4D Occupancy Forecasting as Structured Scene Evolution](/202701/01/2612.47956-rethinking-4d-occupancy-forecasting-as-structured-scene-evolution) （7.8/10）
13. [BasisMerge: Continual Merging of Vision-Language-Action Policies with Protected Singular Subspaces](/202701/01/2612.47872-basismerge-continual-merging-of-vision-language-action-policies-with-protected-singular-subspaces) （7.8/10）
14. [CodeDrive: An Agentic Code World Model for Autonomous Driving](/202701/01/2612.48247-codedrive-an-agentic-code-world-model-for-autonomous-driving) （7.7/10）
15. [ESD: Beyond Data and Model Scaling for Embodied Self-Driving](/202701/01/2612.48132-esd-beyond-data-and-model-scaling-for-embodied-self-driving) （7.7/10）
16. [When the Robot's Eye is Captured: Diagnosing and Suppressing Object-Anchored Visual Shortcuts in Deployed Robot Foundation Models](/202701/01/2612.48454-when-the-robots-eye-is-captured-diagnosing-and-suppressing-object-anchored-visual-shortcuts-in-deplo) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
