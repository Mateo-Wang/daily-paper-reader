# 日报 · 2026-12-26

- 最近生成时间：2026-12-25 18:59:10 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：16
- 精读区：16
- 速读区：0

## 今日简报（AI）
今日研究沿着**无像素/几何原生自动驾驶与物理智能底座、免示范跨仿真器强化学习与实时世界动作系统，以及具身三维接地、循环记忆与力控执行**三条主线纵深展开。在自动驾驶与基础物理模型方向，六篇工作从端到端底座范式、几何规划统一、感知蒸馏、动态重建物理保真与反事实交通交互切入：**ORIGIN-0** 彻底抛弃外部 VLM 与像素重建，以单阶段从零训练的无像素动作中心 JEPA（RAW）和普吕克射线 World Transformer 仅凭 1.3B 参数同时在闭环驾驶（AlpaSim 85.2、WOD-E2E 第一）与双臂操作（RoboTwin 2.0/RoboDojo 第一）反超 3B–8B 模型；**GeoPlan** 抓住刚性相机未来位姿即自车轨迹的物理同构，用未来占位词元将 VGGT-Ω 原生位姿头直接转化为规划器并借 600 小时无标注行车视频免教师特权自蒸馏，在 NavSafe-∞ 与 HUGSIM 闭环大幅领跑；**SpecDrive** 用无跳连走廊轨迹探针从冻结检测与建图专家 BEV 中选择性蒸馏规划关键特征与同路径速度兄弟特征差，仅凭 ResNet-34 刷新 NAVSIM `navhard` 与闭环纪录；**MoDo** 揭穿动态驾驶 3DGS“画质近 30 dB 却仅以真速 1–17% 移动且光度优化反伤初速”的隐蔽失真，借刚体实例与实例门控雷达多普勒损失把因果外推误差压低九成；**DIWM** 与 **TestDrive** 则分别从异构驾驶风格配对反事实推演（杜绝超物理急刹制造的虚假安全）与机动分群对数几率校准的预算化 VLA 闭环验证补齐安全评测拼图。

在跨仿真器强化学习、实时世界动作推理与混合神经仿真主线上，四篇工作集中攻克泛化、延迟与算力杠杆瓶颈。**RUA-R1** 协同设计规范化 RGB-D 三维工具接口、三策略异步离策略算法 DAGPO 与抗 20 倍时长偏斜基础设施，跨 7 套异构仿真器免专家示范训练并完整开源 27B 机器人智能体，彻底消除 LIBERO-PRO 分布外掉点、零损伤通用 VLM 能力并零样本迁移至四台真机；**SwiftRTC** 从理论上证出单向视频→动作注意力下的上下文导数零值定理，以查询行拆分冻结反向传播与双缓冲 CUDA Graph 跨步重叠免重训将五款 WAM 的推理期 RTC 提速 1.7–2.4 倍，并在 30 Hz 真机传送带交接中把成功率从 13.3% 推升至 86.7%；**MoRA-World** 开源融合四级白盒三维引导、3D 视锥重访记忆与 4 步 SGF 蒸馏的实时混合神经仿真器，经单演示 OMP 管线把五项桌面与移动真机成功率从 18% 拉高至 66% 且闭环相关性达 $r=0.980$；**EpiC** 则在通用推理后训练上发现反思标记密度差线性决定自蒸馏精度的“认知对比定律”，指出参考答案反而通过事后捷径扼杀反思，推导出免答案、免验证器的闭式对比自蒸馏目标并开源，在 14 组模型配置上全胜 OPSD。

在具身三维接地、流式空间理解、循环记忆与精细力控方向，六篇工作共同推动机器人从“看得见”迈向“拿得准、记得住、控得稳”。**GRAM** 用特征互换因果证出预测视觉目标 VLA 即使拼接双目点图也几乎完全忽略几何，通过主体-目标解耦、成对关系枚举与三维动作提议横扫 RoboCasa-Geom 全部八项空间泛化并将 IRON 真机人形高度推理成功率翻倍；**Uspace** 在原生多模态大模型 ViT 补丁合并前植入零初始化流式时序缓存 StreamLink，免外挂三维骨干实现近五倍提速的在线三维重建与流式空间问答并开源；**VoxWAM** 在纯多视角 RGB 重建的 2 cm 四维语义占据场上结合欧拉流与拉格朗日位移双重监督及 pre-RoPE 记忆防火墙，以 0.8B 参数登顶视角扰动 OOD；**SteerWBC** 用百万参数掩码 Transformer 与角色分级奖励实现 8 模式 7 mm 仿真与毫米级真机人形手腕追踪，仅换底层控制器就把相同 GR00T N1.7 的闭环操作拉升逾三十分；**R3M-WAM** 证实非去噪潜动作与未来特征预测才是驱动循环记忆的关键监督，零子任务标注将真机计数抽纸推至 98.2%；**FORTE** 则把接触力从虚拟目标位姿中正交解耦并配以积分导纳闭环，在真实 UR3e 上以 15/15 全胜未见重物与易碎品翻转并实现 0.4 N 级精准控力。

## 精读区
1. [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](/202612/26/2612.40796-origin-0-embracing-action-centric-physical-ai-pretraining) （8.9/10）
2. [GeoPlan: Geometric Foundation Model as a Planner](/202612/26/2612.41410-geoplan-geometric-foundation-model-as-a-planner) （8.8/10）
3. [RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents](/202612/26/2612.41437-rua-r1-scaling-reinforcement-learning-across-heterogeneous-simulators-for-robot-use-agents) （8.7/10）
4. [SwiftRTC: Accelerating Real-Time Chunking in World Action Models Without Retraining](/202612/26/2612.39884-swiftrtc-accelerating-real-time-chunking-in-world-action-models-without-retraining) （8.6/10）
5. [GRAM: Geometric Relational Action Model for Robotic Manipulation](/202612/26/2612.40603-gram-geometric-relational-action-model-for-robotic-manipulation) （8.6/10）
6. [Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes](/202612/26/2612.40339-motion-from-doppler-evaluating-and-correcting-vehicle-motion-in-dynamic-gaussian-splatting-of-drivin) （8.4/10）
7. [MoRA-World: A World Robots Can Practice In](/202612/26/2612.40964-mora-world-a-world-robots-can-practice-in) （8.4/10）
8. [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](/202612/26/2612.40291-specdrive-selective-distillation-from-perception-specialists-for-end-to-end-driving) （8.2/10）
9. [SteerWBC: Precise and Steerable Whole-Body Control for Humanoids](/202612/26/2612.40660-steerwbc-precise-and-steerable-whole-body-control-for-humanoids) （8.2/10）
10. [What Drives On-Policy Self-Distillation? From Privileged Information to Epistemic Contrast](/202612/26/2612.40749-what-drives-on-policy-self-distillation-from-privileged-information-to-epistemic-contrast) （8.2/10）
11. [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](/202612/26/2612.41456-one-native-mllm-to-unify-streaming-spatial-reasoning-and-reconstruction) （8.0/10）
12. [VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB](/202612/26/2612.40194-voxwam-4d-semantic-occupancy-fields-for-world-action-manipulation-from-multi-view-rgb) （7.9/10）
13. [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](/202612/26/2612.40652-inferring-counterfactual-traffic-worlds-under-heterogeneous-driving-styles-a-diverse-interactive-wor) （7.9/10）
14. [R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation](/202612/26/2612.40741-r3m-wam-rethinking-end-to-end-memory-supervision-for-history-dependent-robotic-manipulation) （7.7/10）
15. [Contact Force on Demand: A Factored Diffusion Policy with Closed-Loop Compliant Execution](/202612/26/2612.40440-contact-force-on-demand-a-factored-diffusion-policy-with-closed-loop-compliant-execution) （7.6/10）
16. [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](/202612/26/2612.41273-self-evolving-agentic-verification-of-driving-vlas-via-action-level-prior-corrections) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
