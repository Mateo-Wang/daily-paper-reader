# 日报 · 2026-12-22

- 最近生成时间：2026-12-21 19:05:17 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：15
- 精读区：15
- 速读区：0

## 今日简报（AI）
今日研究聚焦**世界动作模型（WAM）的底层设计标尺、实时推理极限与安全边界，端到端自动驾驶的低成本闭环演化与跨车型泛化，以及高可扩展流式与批处理三维几何重建**三条主线。在世界动作模型与具身智能方向，**WAMology** 以超过两百个受控策略、三百万次闭环评估与一百六十次真机试验，系统拆解了视频预训练、耦合拓扑、冻结 VLM 先验、空间压缩与稀疏历史六大设计轴，证明真正决定泛化的并非耦合微调而是视觉先验与高分辨率空间 token，从而以少十五倍的训练算力在零样本仿真与真机上击败更大规模底座；**Drift-WAM** 揭示单步控制的成败与像素级 FVD 负相关而与隐空间未来特征对齐高度正相关，用未来特征对齐与逐维漂移损失无需教师蒸馏即在 45.5 ms 下追平十步基线；**CueKernel** 从底层 GPU 算子与静态任务图出发，将延迟 RMSNorm、帧移位打包与 SM 感知切分编入单一持久化 Megakernel，实现三视角 25 FPS 零超时与 50/50 比特级闭环复现；**Solis** 通过对观测、动作与任务进度价值三模态执行流式滚动扩散，在单次前向 9.1 Hz 下显著拉升双臂真机成功率；而两篇犀利的诊断研究则直击隐藏隐患——**Can Action-Free Vision Mislead World-Action Models?** 证出即便所有动作标签完全正确，仅篡改无动作视频的未来视觉监督就足以让 WAM 在特定视觉条件下静默瘫痪，**Executable but Not Composable** 则通过四级反事实审计定位出 VLA 原子技能可执行却无法组合泛化的三大根因，并用层级执行大幅挽回未见组合成功率。

在自动驾驶决策、闭环训练与评测科学方向，六篇工作覆盖了从表征修复、无渲染闭环到跨平台部署与评测审计的完整链条。**R²-VLA** 跳出高成本强化学习后训练范式，在完全冻结 VLM 与动作头的前提下从失败样本中提炼对比表征平移算子库并配以轻量三步预览路由器，以不到十分之一的训练开销在 NAVSIM v2 上大涨 4.74 分并零重训迁移至 Navhard 与 HUGSIM；**SkipDreaming** 用单步流匹配直接从矢量物理模拟器状态合成与预训练感知编码器对齐的隐特征，彻底绕开图像渲染与视觉重编码瓶颈，以 500 SPS 吞吐将 HUGSIM Extreme 场景得分从 0.236 推至 0.423；**KART** 量化了 Alpamayo 2 Edge 跨乘用车、厢式车、卡车与客车相机支架时的严重闭环退化，揭露常规微调“开环误差大降但闭环暴跌”的陷阱，仅凭 4.1M KV 缓存适配器与自采样 Best-of-N 在 26 分钟内实现跨车型闭环恢复；**Progressive Sparse Forcing (PSF)** 揭穿动作 DiT 深层的视觉注意力汇现象，用无额外损失的可微渐进稀疏路由在机器人 OOD 操作与 100K 自动驾驶规划上同步提准并提速近三倍；**DriveTutor** 借助前沿多模态大模型在失败驱动下自动演化十项闭环驾驶技能，将带推理轨迹蒸馏进 2B 学生并在 AlpaSim 超越 34B 底座；**Measuring the Model, Not the Drive** 则以严格配对统计审计敲响警钟，证明相机退化下的开环位移与闭环驾驶得分几乎零相关（r=+0.041），且单次闭环运行底噪高达 64 分，呼吁行业以物理单位、强交互多种子与分项违章重塑评测规范。

在三维与四维几何重建基础设施上，三篇工作分别推进了流式在线、离线大规模与无位姿动态城市三大场景。**Delta3R** 将线性注意力的 Delta 规则改造为帧内双向、帧间因果的帧级 Delta 注意力并配以块级 UT 并行求解，在 100 至 10,000 帧超长视频流上以恒定 11.91 GiB 显存全面领先 SpatialBench Dense；**WorldMirror 3** 依据网络深度三阶段几何涌现规律，以早期 Register、中期 Global 与深层 Hilbert 曲线 3D 稀疏注意力（7R+10G+7S）将前馈多视角重建扩展到单张 80GB 显卡支持 2,000 视角且较 VGGT 提速 4.5 倍；**RigiTree** 则依托多相机共享刚体车身轨迹约束、自车运动补偿场景流与速度外推跨相机缝合，在无需外部定位、激光雷达与 3D 框的前提下将 Argoverse 2 位姿误差压低 63 倍并实现动态城市 4D 高斯重建。

## 精读区
1. [WAMology: What Matters in World Action Modeling](/202612/22/2612.29375-wamology-what-matters-in-world-action-modeling) （8.8/10）
2. [R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs](/202612/22/2612.30211-r2-vla-from-post-training-to-representation-repair-for-driving-vlas) （8.7/10）
3. [Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models](/202612/22/2612.29867-drift-wam-tailoring-video-and-action-objectives-for-one-step-world-action-models) （8.6/10）
4. [CueKernel: Ahead-of-Time Scheduling for Real-Time Action-Conditioned World Models](/202612/22/2612.30404-cuekernel-ahead-of-time-scheduling-for-real-time-action-conditioned-world-models) （8.6/10）
5. [Can Action-Free Vision Mislead World-Action Models?](/202612/22/2612.30659-can-action-free-vision-mislead-world-action-models) （8.5/10）
6. [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](/202612/22/2612.29704-skipdreaming-renderless-closed-loop-training-for-end-to-end-driving) （8.5/10）
7. [KART: Key-Value Adapter for Rig Transfer to Generalize a Driving VLA Across Vehicle Platforms](/202612/22/2612.28003-kart-key-value-adapter-for-rig-transfer-to-generalize-a-driving-vla-across-vehicle-platforms) （8.4/10）
8. [Do World-Action Models Need Dense World Context? Progressive Sparse Forcing for Action DiTs](/202612/22/2612.30683-do-world-action-models-need-dense-world-context-progressive-sparse-forcing-for-action-dits) （8.3/10）
9. [Measuring the Model, Not the Drive: How Well Do Open-Loop Metrics Predict Closed-Loop Driving Robustness under Visual Degradations?](/202612/22/2612.29585-measuring-the-model-not-the-drive-how-well-do-open-loop-metrics-predict-closed-loop-driving-robustne) （8.3/10）
10. [Delta3R: Delta Memory for Streaming 3D Reconstruction](/202612/22/2612.31363-delta3r-delta-memory-for-streaming-3d-reconstruction) （8.2/10）
11. [Executable but Not Composable: Diagnosing Compositional Generalization Failures in Vision-Language-Action Models](/202612/22/2612.30380-executable-but-not-composable-diagnosing-compositional-generalization-failures-in-vision-language-ac) （7.9/10）
12. [Harnessing Frontier Models for Closed-Loop Driving](/202612/22/2612.30158-harnessing-frontier-models-for-closed-loop-driving) （7.9/10）
13. [RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig](/202612/22/2612.27727-rigitree-pose-free-4d-reconstruction-of-dynamic-urban-scenes-from-a-moving-camera-rig) （7.8/10）
14. [Solis: Streaming Unified World Models for Robotic Interaction](/202612/22/2612.30630-solis-streaming-unified-world-models-for-robotic-interaction) （7.7/10）
15. [WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention](/202612/22/2612.30758-worldmirror-3-scalable-feed-forward-3d-reconstruction-with-geometry-aware-sparse-attention) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
