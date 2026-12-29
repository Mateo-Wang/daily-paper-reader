# 日报 · 2026-12-30

- 最近生成时间：2026-12-29 19:03:25 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：17
- 精读区：17
- 速读区：0

## 今日简报（AI）
今日收录的 17 篇研究清晰地围绕两条核心主线展开交锋：一是**把纠偏监督精确打到失误源头，不再靠堆参数硬扛**。在端到端自动驾驶侧，**RePairDrive** 拒绝只修评分器，直接把违规轨迹绑定回原生成查询并在安全边界两侧手搓正负近邻，从源头把危险候选池洗掉四成；**DAP-R2** 则证明 84M 轻量离散自回归策略接上真实 LQR 跟踪奖励与逐 token 风险预览，就能以 70 FPS 刷新 NAVSIM 闭环分。在未来表征如何服务驾驶规划的路线对照上，三篇同日工作拉开了清晰光谱：**ReSightDrive** 锁住学生去噪状态单换真实未来做特权蒸馏，并靠同场景采样分歧挑场强化；**ST-JEPA** 把规划查询提前塞进视觉主干并用在线瓶颈 JEPA 叠加密闭驾驶视频特征；**JEWAM** 则借单向掩码把 V-JEPA 未来监督全留在训练侧，凭单目单次前向 34 ms 直出规划；而博世的 **GeoAct** 及时泼来一盆冷水，用同检查点分叉实证提醒社区：上游深度或运动精度提升在冻结迁移下未必传导为规划收益。

二是**世界动作模型（WAM）与空间感知从「会画画面」走向「真懂物理、能复用经验、经得起防捷径审计」**。**Inverse Forcing** 用遮挡近帧的远期未来和中间动作倒推当前画面并截断梯度，仅多花 3% 训练算力、零推理开销就在五大 WAM 架构上大幅拉升分布外泛化；**Gamma-Zero** 强制视觉流先经过可监督的交互专家再驱动全身运动，借 1.1 万小时人类第一视角视频打通人形移动操作；**Mochi 2** 则代表纯视频规模化的另一极，用 45B 稀疏 MoE 冻结中层隐态免像素渲染直读动作；**WARM** 把经验复用拆成「需求预测—效果重排—共享拒绝门」三步，在多历史任务上拉开对纯回合记忆的差距。在感知底座上，**PointmapVLA** 用对照实验证明把点图统一到机器人基座系（而非相机系）才是视角泛化的决定性抓手，但同时暴露了外参漂移 7° 即崩塌的边界；**TouchOrPose** 更用十万同姿异力帧对加动捕查表，直接拆穿部分视觉预测触觉模型其实主要在读手部姿态的假象。

最后，在真机在线进化与毫秒级闭环执行上，五篇工作把具身智能体推向实战化。**CAPO** 将人类干预拆成已执行 TD 与同状态偏好排序，并用末半段伴随梯度局部微调流策略，把六项真机成功率拉到 93.3%；**η0-RL** 零人工示范、纯靠多仿真器 RLVR 与工具异常重分训出能跨本体自调试的代码代理；**OmniRUA** 以中层早退配后台 CUDA 流 KV 补算和已播边界回滚，让单卡多模态代理做到 27–35 Hz 全双工监测与 57–85 ms 急停；面向底层高频动作执行，**RRTC** 通过 SE(3) 实测位姿重锚和显式跟踪误差注入治好了相对动作策略异步分块时的漂移抖动，而 **60 Hz π0.5** 则用 FP8 量化、Rust 全图回放与单时钟相机排程把端到端往返压进 9.64 ms，在两万余次高速抛接中拿出了硬实时工程样板。

## 精读区
1. [RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving](/202612/30/2612.44827-repairdrive-contrastive-supervision-from-generator-failures-for-safer-trajectory-proposals-in-end-to) （8.9/10）
2. [Inverse Forcing for World Action Modeling](/202612/30/2612.44619-inverse-forcing-for-world-action-modeling) （8.9/10）
3. [CAPO: Real-World Reinforcement Learning for VLA via Corrective Adjoint Policy Optimization](/202612/30/2612.44465-capo-real-world-reinforcement-learning-for-vla-via-corrective-adjoint-policy-optimization) （8.8/10）
4. [Gamma-Zero ($γ_0$): A Coarse-to-Fine World-Action Model for Humanoid Loco-Manipulation](/202612/30/2612.44265-gamma-zero-0-a-coarse-to-fine-world-action-model-for-humanoid-loco-manipulation) （8.7/10）
5. [ReSightDrive:Learning from Privileged Futures and Sample Disagreement in World-Action Models](/202612/30/2612.43213-resightdrivelearning-from-privileged-futures-and-sample-disagreement-in-world-action-models) （8.6/10）
6. [PointmapVLA: Scaling Robot Learning with Robot-Centric Pointmaps](/202612/30/2612.43639-pointmapvla-scaling-robot-learning-with-robot-centric-pointmaps) （8.6/10）
7. [OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents](/202612/30/2612.45239-omnirua-a-unified-model-for-real-time-and-full-duplex-robot-use-agents) （8.5/10）
8. [Learning Which Experiences to Reuse in World Action Models](/202612/30/2612.45018-learning-which-experiences-to-reuse-in-world-action-models) （8.4/10）
9. [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](/202612/30/2612.43249-dap-r2-autoregressive-driving-policies-via-reinforcement-learning-and-test-time-reflection) （8.4/10）
10. [ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving](/202612/30/2612.45081-st-jepa-jepa-enhanced-temporal-scene-trajectory-representation-learning-for-end-to-end-autonomous-dr) （8.3/10）
11. [Real-Time Action Chunking for Relative-Action Robot Policies](/202612/30/2612.44153-real-time-action-chunking-for-relative-action-robot-policies) （8.3/10）
12. [Bringing $π_{0.5}$ to 60 Hz: Real-Time Inference for Dynamic Dexterous Manipulation](/202612/30/2612.42549-bringing-05-to-60-hz-real-time-inference-for-dynamic-dexterous-manipulation) （8.2/10）
13. [$η_0$-RL Towards General Embodied Intelligence](/202612/30/2612.45317-0-rl-towards-general-embodied-intelligence) （8.2/10）
14. [TouchOrPose: Auditing Whether Vision-to-Touch Models See Force or Only Hand Pose](/202612/30/2612.44071-touchorpose-auditing-whether-vision-to-touch-models-see-force-or-only-hand-pose) （8.0/10）
15. [Mochi 2: Scaling Next-Frame Prediction for Generalist Robot Intelligence](/202612/30/2612.44398-mochi-2-scaling-next-frame-prediction-for-generalist-robot-intelligence) （7.8/10）
16. [GeoAct: Queryable Geometric Representations for Autonomous Driving](/202612/30/2612.44652-geoact-queryable-geometric-representations-for-autonomous-driving) （7.8/10）
17. [Learning to Drive from the Future, Planning Trajectories in One Forward Pass](/202612/30/2612.45006-learning-to-drive-from-the-future-planning-trajectories-in-one-forward-pass) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
