# 日报 · 2027-01-02

- 最近生成时间：2027-01-01 19:04:14 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：16
- 精读区：16
- 速读区：0

## 今日简报（AI）
今日收录的研究共同把矛头指向了一个容易被常规基准掩盖的底层命题：**模型表面上的“预测准”和“注意力高”，到底有没有转化为真实闭环里的正确因果控制**。在自动驾驶世界模型侧，**Reversed Action Effects** 用同状态动作分叉证明，纯专家日志下的隐速度混杂会让模型把刹车彻底学成拉近车距，即便靠多帧历史加连续强噪声把单步符号掰正，多步滚动规划仍可能碰撞飙升；**Wildfire Smoke** 在晴空与野火烟雾的配对闭环里补上了另一记警钟——隐层探针强行拉正车道曲率虽让横向漂移骤降，却会把偏离车道直接转成正面追尾。而在具身世界动作模型侧，**Where Do World Action Models Read Language?** 跨三套模型用逐层遮蔽与同噪声视频换态实证，平均注意力图往往指错楼层，语言指令其实先写进中层视频表征再由视频状态牵引动作。

围绕闭环后训练与数据提纯，今日工作清晰呈现出从“全量硬训”走向“精准切分探索空间与监督边界”的范式转向。自动驾驶规划与仿真端，**PolarFlow** 放弃对初始高斯噪声碰运气，转而在纵向加速度与横摆角速度的物理控制空间里用世界寄存器引导吸斥式单步流蒸馏；**RePT** 查出全量后训练梯度被简单场景吸干的症结，只瞄准最难四分位并引入带真实度底线的多车联合轨迹簇多样性奖励；**DriveOPD** 则把多目标冲突拆给按失效模式分工的专家，再在学生亲历的闭环环境状态与中间流状态上做双对齐在线蒸馏。具身操作端同样紧扣“哪些片段配算损失”：**FlowTether** 用折线连续速度对齐配同噪声整链对齐及因果超时截断稳住流匹配蒸馏；**RoboITT** 将失败回放拆为出错前预防与出错时补救双接管并把前缀与局部瑕疵损失置零；**DreamOne** 借助统一世界动作模型自评梦境视频做动作损失置零的测试时微调；**PiVLA** 则按接触揭示载荷的时刻动态拆分触觉安全分布监督，破开同外观异重量抓取的视觉盲区。

在实时闭环节拍与遮挡空间记忆两条工程命脉上，今日研究把时间与空间的架构取舍拉到了台前。时间尺度上，**Ora** 在统一自回归词表内把双臂 30 Hz 动作压成定长五码并对齐训练掩码与部署 KV 逐出，让 9B 模型在 6 Hz 节拍内自主切换思考与执行；**L²WAM** 靠 0.2B 循环潜空间与相对关节状态重定基暖启动，大幅压低中途扰动后的重规划抖动；**Aeveon-VOCA** 则把片上千赫兹编码运动向量经边缘相干过滤后连乘为先验，让 20 fps 视觉里程计在单核 CPU 上追平百帧基线。空间与遮挡记忆上，**StateKV** 的固定视角格点缓存生命周期管理、**MemoWrist** 的单腕预扫静态三维网格重渲以及 **KineBridge-WAM** 的正运动学夹爪三维位移桥接三条路线形成鲜明对照，分别划清了固定相机假设、物体动态挪移与深度来源差异的真实边界。

## 精读区
1. [Reversed Action Effects in Driving World Models](/202701/02/2612.50937-reversed-action-effects-in-driving-world-models) （8.9/10）
2. [Where Do World Action Models Read Language? Instructions Reach the Action Through Video Tokens](/202701/02/2612.51037-where-do-world-action-models-read-language-instructions-reach-the-action-through-video-tokens) （8.8/10）
3. [It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers](/202701/02/2612.51119-it-takes-two-learning-from-replayed-robot-failures-via-proactive-and-reactive-takeovers) （8.7/10）
4. [PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies](/202701/02/2612.50734-polarflow-world-guided-reinforcement-learning-via-attraction-and-repulsion-for-one-step-driving-poli) （8.7/10）
5. [FlowTether: Online Policy Distillation for Flow-Matching Vision-Language-Action Models under Nested Drift](/202701/02/2612.50536-flowtether-online-policy-distillation-for-flow-matching-vision-language-action-models-under-nested-d) （8.6/10）
6. [Ora: Real-Time, Long-Context Robot Intelligence](/202701/02/2612.49210-ora-real-time-long-context-robot-intelligence) （8.4/10）
7. [RePT: Re-targeted Post-Training for Multi-Agent Traffic Simulation](/202701/02/2612.49958-rept-re-targeted-post-training-for-multi-agent-traffic-simulation) （8.3/10）
8. [DriveOPD: Multi-Teacher On-Policy Distillation for Closed-Loop Autonomous Driving](/202701/02/2612.49845-driveopd-multi-teacher-on-policy-distillation-for-closed-loop-autonomous-driving) （8.3/10）
9. [StateKV: Visibility-Aware KV Cache Management for Vision-Language-Action Policies](/202701/02/2612.50662-statekv-visibility-aware-kv-cache-management-for-vision-language-action-policies) （8.2/10）
10. [PiVLA: Physical-Interaction-aware Vision-Language-Action Policy for Force-Sensitive Manipulation](/202701/02/2612.49205-pivla-physical-interaction-aware-vision-language-action-policy-for-force-sensitive-manipulation) （8.2/10）
11. [MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera](/202701/02/2612.49995-memowrist-spatial-memory-for-real-time-robot-manipulation-with-a-single-wrist-camera) （8.0/10）
12. [DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models](/202701/02/2612.51192-dreamone-video-only-dreaming-enables-self-improving-unified-world-action-models) （7.8/10）
13. [Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving](/202701/02/2612.49912-driving-through-wildfire-smoke-closed-loop-benchmarking-and-failure-diagnosis-of-vision-language-act) （7.8/10）
14. [L$^2$WAM: Looped Latent World Action Models with Warm-Start Replanning for Manipulation](/202701/02/2612.50474-l2wam-looped-latent-world-action-models-with-warm-start-replanning-for-manipulation) （7.7/10）
15. [Tracking Between Frames: High-Rate On-Chip Motion Priors for Visual Odometry](/202701/02/2612.50785-tracking-between-frames-high-rate-on-chip-motion-priors-for-visual-odometry) （7.7/10）
16. [KineBridge-WAM: Bridging 3D Scene Geometry with Robot Actions via Kinematic 3D Velocity for Occlusion-Robust World Action Models](/202701/02/2612.49933-kinebridge-wam-bridging-3d-scene-geometry-with-robot-actions-via-kinematic-3d-velocity-for-occlusion) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
