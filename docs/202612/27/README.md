# 日报 · 2026-12-27

- 最近生成时间：2026-12-26 18:45:17 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：12
- 精读区：12
- 速读区：0

## 今日简报（AI）
今日研究沿着**物理先验驱动的自动驾驶规划与 3DGS 重建生成、视频-动作统一表征与高速合成数据引擎，以及高接触安全控制与长程世界模型系统优化**三条主线纵深展开。在自动驾驶规划与三维仿真底座上，**PhiDrive** 将周围交通参与者建模为各向异性移动风险势能场，先以势能值与空间梯度监督视觉记忆再接条件流专家与 Risk-GRPO，在 NAVSIM v1/v2 分别冲上 92.84 PDMS 与 86.29 EPDMS，1,298 困难场景在 RL 前即暴涨 86.2%；**UniPLM** 则在仅 1B 轻量 VLM 内以世界先验注入与物理量编码器免 RL 拿到 89.7 PDMS 与 6.1 FID 且无灾难性遗忘；三维场景底座方面，**FORA** 按预览误差与跨帧时间支撑动态分配视频窗内前景高斯预算，接入四款前馈模型在 202 个 Waymo 场景全线提分并零样本迁移 nuScenes 插值大涨 4.41 dB，**DriveReGen** 则直接在带度量尺度与视场角的前馈重建空间生成 3D 高斯驾驶场景，较 InfiniCube 将 Waymo FVD 狂降 58.0% 且显著压低 LiDAR 深度误差。

在具身世界-动作模型表征与多源数据缩放上，多篇工作给出极具张力的范式对照。**Act by Drawing** 摒弃外挂动作头，将 6-DoF 末端状态与未来位姿画成视频画布内 3 波段规范化像素动作面板，纯用视频损失微调 Wan2.2-5B 即可达到毫米级精度，在 LIBERO-Plus（88.1%）、真机 Franka（75.8%）与双臂 Galbot（58.3%）大幅领先 OpenWAM 并在 FLUX 3 留出技能上近乎翻倍；**SplatWorlds** 将静态 3DGS 视觉环境与动态物理交互种子解耦，以 3.2 秒/样本（较 Cosmos 3 边际提速 2,076.8 倍）在 1,116 个场景高速离线重组，联合少量真机数据将 π0.5 真机成功率由 72.2% 拉升至 91.1%；**Σ-0** 通过头/根/腕位姿与十指尖达成几何统一遥操、穿戴人动捕与公开数据集，在 Unitree G1 真机混池后将 OOD 成功率由 8.3% 推升至 61.7%；**Pelican-Sim 2.0** 则以可组合移动/操作视频、三流 DiT 与智能体关键帧记忆 AKM 统一导航、驾驶与移动操控仿真并包揽四大公开榜第一。

在世界模型在线强化学习、高接触安全控制与长程推理系统底层，**COSMIC** 借对偶初始噪声构造组内对比并用符号冲突感知优化 SCAN 剔除物理与画质撕裂样本，仅用 1.35K 无目标条件便令 2B 的 Cosmos-Predict2.5 在 PAI-Bench-G 领域分反超官方 14B 版；**PhysBarrier-WM** 将无除法多胞体控制障碍塞进单个 Triton 内核跑出 0.075–0.115 ms p99 的 1 kHz 安全盾并配无状态 4-bit 抖动与保结构接触世界模型，在 ManiSkill3 达 82.3% OOD 安全成功率并将 150 场 GPUDrive_mini 驾驶失败削减 3.0 倍；**TacMimic** 证实训练期向可微世界模型注入局部接触力矢量即可大幅精准化动作雅可比，零样本部署真实 Wuji Hand 2 在无触觉下连续转笔 23 圈；**CadenceKV** 则以免训练多时间尺度预测性 KV 缓存卸载为长程机器人视频世界模型带来 1.90 倍提速与 64% 峰值显存削减。

## 精读区
1. [PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials](/202612/27/2612.32028-phidrive-learning-to-drive-with-physics-inspired-risk-potentials) （8.8/10）
2. [Act by Drawing: Robot Actions as Pixels for World Action Models](/202612/27/2612.32223-act-by-drawing-robot-actions-as-pixels-for-world-action-models) （8.7/10）
3. [FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction](/202612/27/2612.41130-fora-allocating-gaussians-across-time-for-feed-forward-driving-scene-reconstruction) （8.6/10）
4. [DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space](/202612/27/2612.36641-driveregen-generating-driving-scenes-as-gaussians-in-reconstruction-space) （8.5/10）
5. [SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation](/202612/27/2612.40948-splatworlds-scaling-visual-environment-diversity-with-3d-gaussian-splatting-world-model-for-generali) （8.4/10）
6. [Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration](/202612/27/2612.18396--0-learning-humanoid-dexterous-whole-body-manipulation-from-any-demonstration) （8.4/10）
7. [Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models](/202612/27/2612.36557-not-all-rollouts-teach-contrast-and-consensus-in-online-rl-for-video-world-models) （8.2/10）
8. [UniPLM: Unified Physical Language Model for Autonomous Driving](/202612/27/2612.28074-uniplm-unified-physical-language-model-for-autonomous-driving) （8.2/10）
9. [PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models](/202612/27/2612.41052-physbarrier-wm-division-free-polytope-control-barriers-stateless-antithetic-dithering-and-structure) （8.0/10）
10. [TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control](/202612/27/2612.30622-tacmimic-tactile-aware-world-model-is-all-you-need-for-dexterous-hand-object-tracking-control) （7.8/10）
11. [CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading](/202612/27/2612.31771-cadencekv-efficient-long-horizon-robotic-world-modeling-via-predictive-kv-cache-offloading) （7.7/10）
12. [Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction](/202612/27/2612.28983-pelican-sim-20-a-unified-world-model-simulator-for-open-world-embodied-interaction) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
