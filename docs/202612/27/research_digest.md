# 2026-12-27 研究摘要（Research Digest）

今天收录的研究共同指向一个愈发清晰的分水岭：物理智能正在从“模型能不能在理想条件跑通”转向“**未来视觉信号该落在哪一层、反馈迟到时由谁兜底、训练与评测信号本身到底可不可信**”。在具身策略底座的正面交锋中，**WAM Beats VLA** 通过锁死同构 638M 动作专家与数据日程的受控对照，证实训练期未来视频预测监督才是世界动作模型在 114 项任务与数据扩展上稳胜 VLA 的关键，且推理期免去视频生成即可拿到绝大多数收益；**WAMU** 进一步解剖九种视频-动作耦合机制，揭示共享 softmax 归一化、复用视频主干 KV 与打通动作梯度才是决定域外泛化的隐蔽瓶颈；**Motion World Models（MWMs）** 则把稠密像素运动与相对深度拼进视频主干做训练期辅助监督，部署时单次前向直出动作，与早前的 **Act by Drawing** 等动作接口探索形成呼应。

当模型走下理想实验台进入实时闭环，观测变旧、计算排队与控制截止时间成为决定成败的真正接口。**DR-JEPA** 用仅 30M 参数把航位推算滤波引入潜空间世界模型，在丢帧、延迟与损坏画面下沿真实执行回执维护信念状态；**WM-Horizon** 直接复用世界动作模型内部实测与想象注意力的对数比，免训练动态决定何时停下来重看画面；**PipeKV** 通过逐层渐进刷新混合 KV 将视觉编码与流匹配去噪流水线重叠（与早前的 **CadenceKV** 分别聚焦跨周期条件更新与长时世界模型缓存）；而 **EmbodiedPerf** 则从整机系统视角指出共享 GPU 争抢会引爆底层控制 P99 尾延迟，用同域高优先级流与整图单次提交把人形仿真落地救回高位。与此同时，**DreamTamer**、**FastWhirl** 与 **MF-OPD** 分别从视频世界模型奖励作弊、可微接触动力学双模型悲观优化以及多任务流策略教师置信加权三条路径，直面训练反馈信号本身的失真问题（与早前 **Not All Rollouts Teach** 的样本筛选视角相互映照）。

在自动驾驶方向，今天的几篇核心工作不约而同地拆解了长期被忽视的评测混淆与可靠性隐患，与早前的 **PhiDrive**、**UniPLM**、**FORA** 与 **DriveReGen** 共同拼出高可信驾驶闭环的拼图。**CooperTrace** 指出 V2X 协同预测若只算已匹配轨迹误差会变相奖励漏检难车，将显式受噪跟踪历史、查询门控与延迟注入结合，同时把伙伴特征压至千分之一带宽；**RoboGeo** 用同场景重渲染构建四因子矩阵，戳破“仅改外参矩阵”的鲁棒性假象，揭示不同 BEV 视图变换在跨车型重标定后的巨大几何鸿沟；**DiffScenario** 则借助潜在世界模型度量反事实交互强度来微调扩散场景生成，并在剔除他车无理撞击等伪碰撞后揭露更多真实决策失效。

## 今日入选论文速览（25 篇）
- **PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials** (`2612.32028`, 8.80/10)：把周围交通建模为各向异性风险势能场，先督视觉记忆再做流规划与Risk-GRPO，NAVSIM冲上92.84分。
- **Act by Drawing: Robot Actions as Pixels for World Action Models** (`2612.32223`, 8.72/10)：把6自由度末端动作画成视频画布里的三带像素面板，零外挂动作头即可纯视频生成并登顶多项真机操控。
- **WAM Beats VLA on Most Tasks in a Controlled Comparison** (`2612.41454`, 8.68/10)：把同构动作专家分别接到视频与多模态主干，证实训练期视频监督是 WAM 稳胜 VLA 的关键。
- **FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction** (`2612.41130`, 8.60/10)：按预览误差与跨帧深度支撑在视频窗内动态分配前景高斯，四款前馈驾驶重建全线提分且零样本跨集涨4.41dB。
- **DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision** (`2612.35193`, 8.60/10)：把航位推算滤波引入轻量 JEPA 世界模型，在丢帧延迟和画面损坏下稳控长程操作。
- **DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space** (`2612.36641`, 8.52/10)：直接在带度量尺度与视场角的前馈重建空间生成3D高斯驾驶场景，Waymo FVD直降58%且几何布局更准。
- **From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf** (`2612.40954`, 8.52/10)：把共享 GPU 干扰纳入具身系统评测并用流优先级和整图提交，控制尾延迟降 5.8 倍。
- **DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models** (`2612.39173`, 8.52/10)：聚焦早期去噪步并引入运动奖励与下尾惩罚，解决世界模型换种子就改写交互结果的顽疾。
- **SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation** (`2612.40948`, 8.44/10)：把3DGS静态环境与物理交互种子解耦离线重组，单样本3.2秒提速Cosmos 3逾两千倍，π0.5真机冲上91.1%。
- **FastWhirl: Accelerating and Stabilizing Policy Learning for In-Hand Manipulation** (`2612.39492`, 8.42/10)：把物体局部几何与双模型回报悲观优化引入可微世界模型，3 小时训出零样本真机转物手。
- **Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration** (`2612.18396`, 8.40/10)：用头根腕位姿与十指尖达成几何统一遥操、人动捕与公开数据，G1真机OOD成功率飙升至61.7%。
- **PipeKV: Low-Latency Inference for Flow-Matching Robot Policies via Progressive KV Refresh** (`2612.37657`, 8.28/10)：把历史与当前帧 KV 缓存按层渐进融合进动作去噪，流匹配策略延迟降近三成且动态真机大涨。
- **Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models** (`2612.36557`, 8.24/10)：用对偶初始噪声造对比并过滤物理与画质冲突梯度，仅1.35K条件就让2B世界模型反超官方14B版。
- **When to Observe Again: Adaptive Execution Horizons for World Action Models** (`2612.24268`, 8.24/10)：复用世界动作模型内部实测与想象注意力对数比，免训练动态决定何时停下来重看画面。
- **WAMU: Understanding How World Action Models Use Video Representations to Generalize** (`2612.21654`, 8.18/10)：解剖九种视频-动作耦合机制，揭示共享归一化与复用视频 KV 是决定 WAM 域外泛化的关键。
- **UniPLM: Unified Physical Language Model for Autonomous Driving** (`2612.28074`, 8.16/10)：在1B轻量VLM内注入世界先验与物理量编码器，免RL在NAVSIM拿下89.7分且未来帧FID低至6.1。
- **Motion World Models for Robot Control** (`2612.41448`, 8.16/10)：把未来 RGB、稠密运动和相对深度拼图塞进视频世界模型，单次前向直出动作免视频解码。
- **PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models** (`2612.41052`, 8.04/10)：把无除法多胞体DCBF塞进单Triton核跑出0.1ms安全盾，零重训护航扩散策略并让驾驶失败降3倍。
- **CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication** (`2612.37560`, 7.90/10)：把显式受噪跟踪历史和延迟模拟接入多模态 V2X 端到端预测，大幅压低轨迹误差并省千倍带宽。
- **TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control** (`2612.30622`, 7.84/10)：仅在训练期给可微世界模型注入局部接触力矢量，零样本部署真实Wuji灵巧手无触觉连转笔23圈。
- **RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception** (`2612.38470`, 7.78/10)：构建同场景重渲染多相机 BEV 基准，拆清仅改外参假象与跨车型重标定的真实几何鸿沟。
- **CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading** (`2612.31771`, 7.72/10)：免训练用浅层激活与前块注意力提前预取长历史KV缓存，机器人世界模型提速1.9倍且峰值显存直降64%。
- **Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models** (`2612.36025`, 7.70/10)：用潜在世界模型量化自车反事实交互响应来微调扩散场景生成，剔除伪碰撞后揭露更多有效失效。
- **Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction** (`2612.28983`, 7.68/10)：用可组合移动与操作视频流配三流DiT和关键帧记忆统一导航驾驶与操作仿真，包揽四大世界模型榜第一。
- **MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs** (`2612.41128`, 7.68/10)：把随机流解析 KL、学生状态缓存和教师置信加权引入多任务蒸馏，真机成功率暴涨 36.7 点。
