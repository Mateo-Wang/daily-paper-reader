# 2026-12-27 研究摘要（Research Digest）

今日研究沿着**物理先验驱动的自动驾驶规划与 3DGS 重建生成、视频-动作统一表征与高速合成数据引擎，以及高接触安全控制与长程世界模型系统优化**三条主线纵深展开。在自动驾驶规划与三维仿真底座上，**PhiDrive** 将周围交通参与者建模为各向异性移动风险势能场，先以势能值与空间梯度监督视觉记忆再接条件流专家与 Risk-GRPO，在 NAVSIM v1/v2 分别冲上 92.84 PDMS 与 86.29 EPDMS，1,298 困难场景在 RL 前即暴涨 86.2%；**UniPLM** 则在仅 1B 轻量 VLM 内以世界先验注入与物理量编码器免 RL 拿到 89.7 PDMS 与 6.1 FID 且无灾难性遗忘；三维场景底座方面，**FORA** 按预览误差与跨帧时间支撑动态分配视频窗内前景高斯预算，接入四款前馈模型在 202 个 Waymo 场景全线提分并零样本迁移 nuScenes 插值大涨 4.41 dB，**DriveReGen** 则直接在带度量尺度与视场角的前馈重建空间生成 3D 高斯驾驶场景，较 InfiniCube 将 Waymo FVD 狂降 58.0% 且显著压低 LiDAR 深度误差。

在具身世界-动作模型表征与多源数据缩放上，多篇工作给出极具张力的范式对照。**Act by Drawing** 摒弃外挂动作头，将 6-DoF 末端状态与未来位姿画成视频画布内 3 波段规范化像素动作面板，纯用视频损失微调 Wan2.2-5B 即可达到毫米级精度，在 LIBERO-Plus（88.1%）、真机 Franka（75.8%）与双臂 Galbot（58.3%）大幅领先 OpenWAM 并在 FLUX 3 留出技能上近乎翻倍；**SplatWorlds** 将静态 3DGS 视觉环境与动态物理交互种子解耦，以 3.2 秒/样本（较 Cosmos 3 边际提速 2,076.8 倍）在 1,116 个场景高速离线重组，联合少量真机数据将 π0.5 真机成功率由 72.2% 拉升至 91.1%；**Σ-0** 通过头/根/腕位姿与十指尖达成几何统一遥操、穿戴人动捕与公开数据集，在 Unitree G1 真机混池后将 OOD 成功率由 8.3% 推升至 61.7%；**Pelican-Sim 2.0** 则以可组合移动/操作视频、三流 DiT 与智能体关键帧记忆 AKM 统一导航、驾驶与移动操控仿真并包揽四大公开榜第一。

在世界模型在线强化学习、高接触安全控制与长程推理系统底层，**COSMIC** 借对偶初始噪声构造组内对比并用符号冲突感知优化 SCAN 剔除物理与画质撕裂样本，仅用 1.35K 无目标条件便令 2B 的 Cosmos-Predict2.5 在 PAI-Bench-G 领域分反超官方 14B 版；**PhysBarrier-WM** 将无除法多胞体控制障碍塞进单个 Triton 内核跑出 0.075–0.115 ms p99 的 1 kHz 安全盾并配无状态 4-bit 抖动与保结构接触世界模型，在 ManiSkill3 达 82.3% OOD 安全成功率并将 150 场 GPUDrive_mini 驾驶失败削减 3.0 倍；**TacMimic** 证实训练期向可微世界模型注入局部接触力矢量即可大幅精准化动作雅可比，零样本部署真实 Wuji Hand 2 在无触觉下连续转笔 23 圈；**CadenceKV** 则以免训练多时间尺度预测性 KV 缓存卸载为长程机器人视频世界模型带来 1.90 倍提速与 64% 峰值显存削减。

## 今日入选论文速览（12 篇）
- **PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials** (`2612.32028`, 8.80/10)：把周围交通建模为各向异性风险势能场，先督视觉记忆再做流规划与Risk-GRPO，NAVSIM冲上92.84分。
- **Act by Drawing: Robot Actions as Pixels for World Action Models** (`2612.32223`, 8.72/10)：把6自由度末端动作画成视频画布里的三带像素面板，零外挂动作头即可纯视频生成并登顶多项真机操控。
- **FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction** (`2612.41130`, 8.60/10)：按预览误差与跨帧深度支撑在视频窗内动态分配前景高斯，四款前馈驾驶重建全线提分且零样本跨集涨4.41dB。
- **DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space** (`2612.36641`, 8.52/10)：直接在带度量尺度与视场角的前馈重建空间生成3D高斯驾驶场景，Waymo FVD直降58%且几何布局更准。
- **SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation** (`2612.40948`, 8.44/10)：把3DGS静态环境与物理交互种子解耦离线重组，单样本3.2秒提速Cosmos 3逾两千倍，π0.5真机冲上91.1%。
- **Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration** (`2612.18396`, 8.40/10)：用头根腕位姿与十指尖达成几何统一遥操、人动捕与公开数据，G1真机OOD成功率飙升至61.7%。
- **Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models** (`2612.36557`, 8.24/10)：用对偶初始噪声造对比并过滤物理与画质冲突梯度，仅1.35K条件就让2B世界模型反超官方14B版。
- **UniPLM: Unified Physical Language Model for Autonomous Driving** (`2612.28074`, 8.16/10)：在1B轻量VLM内注入世界先验与物理量编码器，免RL在NAVSIM拿下89.7分且未来帧FID低至6.1。
- **PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models** (`2612.41052`, 8.04/10)：把无除法多胞体DCBF塞进单Triton核跑出0.1ms安全盾，零重训护航扩散策略并让驾驶失败降3倍。
- **TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control** (`2612.30622`, 7.84/10)：仅在训练期给可微世界模型注入局部接触力矢量，零样本部署真实Wuji灵巧手无触觉连转笔23圈。
- **CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading** (`2612.31771`, 7.72/10)：免训练用浅层激活与前块注意力提前预取长历史KV缓存，机器人世界模型提速1.9倍且峰值显存直降64%。
- **Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction** (`2612.28983`, 7.68/10)：用可组合移动与操作视频流配三流DiT和关键帧记忆统一导航驾驶与操作仿真，包揽四大世界模型榜第一。
