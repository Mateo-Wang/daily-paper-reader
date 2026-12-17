# 日报 · 2026-12-18

- 最近生成时间：2026-12-17 18:57:25 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：14
- 精读区：14
- 速读区：0

## 今日简报（AI）
今日研究沿着**世界模型潜空间与去视频化提速、实时交互接口与多时间尺度闭环控制，以及驾驶闭环评测与多传感器仿真可信度**三条主线形成高度呼应。在世界动作模型最核心的“表征选择与推理延迟”分歧上，**ReWAM** 在统一 698M 流匹配骨架下控制变量横评九种世界表征，揭示了动作恢复、世界-动作一致性与规划得分间的强相关律，确立自监督视觉特征（DINOv3）全面领先像素 VAE 与 BEV，并通过 **ETI-cache** 反转因果掩码实现训练期世界监督直传动作专家、推理期 59 ms 纯动作执行；在机器人侧，**Cosmos-Latent-Policy** 给出了异曲同工的突破——用仅 1.05M 参数的潜空间查询网关从冻结 16B 视频生成器榨取运动先验，策略阶段彻底卸掉视频生成器实现五倍提速，在四大仿真与 UR7e 真机全面反超原百亿底座；表征底层方面，**360°-JEPA** 则证明沿球面旋转精确物理射线做潜空间对齐，仅需 1.5 卡时零推理开销即可让普通平面 ViT 几乎抹平 360° 极区塌陷并单调扩展至 6.7B。

在具身操控与实时控制范式上，多篇工作从接口、触觉、记忆与数据四个切口合力突破泛化与延迟瓶颈。**Lento 1.0** 揭示智能体-机器人接口（ARI）的偏差-方差倒 U 律，以五原语极简完备接口配合无思维链纯仿真闭环微调与 RUAInfer 云边重叠加速，让开源 27B 模型在八大仿真均分反超闭源旗舰并将真机延迟压至 0.89 秒；**TouchCompass（Touch in the Loop）** 携 3.2 万条含恢复轨迹的 TouchAtlas 数据集，用中层流式交互调制在多步去噪途中注入实时触觉与执行残差，根治异步动作块边界跳变并在接触密集真机任务大幅领先；**HERM-VLA** 以零额外编码器的单视角键值检索与循环工作记忆，仅增 16 ms 即让长程非马尔可夫操作跃升近 16 个百分点；**Web-VLA** 从 150 万小时野生视频提炼 8.5 万小时三维手部动作，证实第三视角多样性在近万小时第一视角与真机数据之上仍带来决定性泛化增量；在强化学习与抗扰侧，**TrustIntervene** 让掩码深度世界模型在执行前认证自动恢复动作将真机人工接管率大降四成，**STAR** 则通过“先学控制再离线对齐表征”零交互大幅拉升视觉 RL 与扩散策略的抗扰上限。

在自动驾驶推理、底盘安全与闭环仿真评测上，五项工作共同把研究推向更贴近真实物理与长尾交互的深水区。**LaVLA** 拆穿隐式思维链中大容量解码器绕过隐变量与梯度浪费的症结，以证据-动作链路监督、0.8B 无旁路解码器与失配加权刷新规划表现；**ChassisHarness** 在亚毫秒级确定性四支柱控制内核与异步大模型间建立向上物理能力包络合约，在低附着幻觉与推理卡顿下彻底消除甩尾；**RigSplat** 首次在动态高斯仿真器中统一异步共享刚体位姿、外参精修与相机/激光雷达/毫米波三模态渲染，令零微调下游 3D 检测器大幅回血；而 **ReCast（Do Occupancy World Models Really Follow Actions?）** 与 **Scene2Flow** 分别从“反事实轨迹动作忠实度”与“端到端策略对周边车流的振荡与拥堵外溢”切入，前者用相对位姿绑定可变形注意力大幅修复分布外失控，后者用碰撞分期与暴露归一化协议戳破了自车中心评测与粗放统计口径的盲区。

## 精读区
1. [ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling](/202612/18/2612.22746-rewam-a-unified-framework-for-representation-centric-analysis-of-world-action-modeling) （8.8/10）
2. [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](/202612/18/2612.23913-cosmos-latent-policy-video-foundation-model-is-action-policy-learner-in-latent-space) （8.8/10）
3. [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](/202612/18/2612.18627-lento-10-unlocking-real-time-generalist-robot-use-agents-via-minimal-complete-interfaces) （8.7/10）
4. [Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation](/202612/18/2612.13532-touch-in-the-loop-hierarchical-visuo-tactile-world-action-models-for-contact-rich-manipulation) （8.5/10）
5. [RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation](/202612/18/2612.17894-rigsplat-joint-scene-and-rig-refinement-for-multi-sensor-driving-simulation) （8.4/10）
6. [360°-JEPA: Latent Prediction Is All You Need](/202612/18/2612.22573-360-jepa-latent-prediction-is-all-you-need) （8.4/10）
7. [LaVLA: Learning Latent Reasoning from Evidence-Action Links in Autonomous Driving](/202612/18/2612.21471-lavla-learning-latent-reasoning-from-evidence-action-links-in-autonomous-driving) （8.2/10）
8. [Hybrid Episodic-Recurrent Memory-Augmented Vision-Language-Action Models for Long-Horizon Manipulation](/202612/18/2612.14495-hybrid-episodic-recurrent-memory-augmented-vision-language-action-models-for-long-horizon-manipulati) （8.2/10）
9. [Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos](/202612/18/2612.25745-web-vla-pretraining-generalist-vision-language-action-models-on-in-the-wild-internet-videos) （8.0/10）
10. [Do Occupancy World Models Really Follow Actions?](/202612/18/2611.32029-do-occupancy-world-models-really-follow-actions) （8.0/10）
11. [Scene2Flow: Evaluating End-to-End Autonomous Driving Beyond the Ego Vehicle](/202612/18/2612.24753-scene2flow-evaluating-end-to-end-autonomous-driving-beyond-the-ego-vehicle) （7.8/10）
12. [ChassisHarness: Physics-Aware Safe Coordination of Autonomous Driving and Intelligent Chassis](/202612/18/2612.19520-chassisharness-physics-aware-safe-coordination-of-autonomous-driving-and-intelligent-chassis) （7.8/10）
13. [TrustIntervene: Certified Interventions via World Modeling for Real-Robot Agentic Reinforcement Learning](/202612/18/2612.26920-trustintervene-certified-interventions-via-world-modeling-for-real-robot-agentic-reinforcement-learn) （7.7/10）
14. [Control First, Robustness Next: Decoupled Representation Learning for Visual RL Generalization](/202612/18/2612.23883-control-first-robustness-next-decoupled-representation-learning-for-visual-rl-generalization) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
