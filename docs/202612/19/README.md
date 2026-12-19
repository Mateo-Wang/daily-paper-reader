# 日报 · 2026-12-19

- 最近生成时间：2026-12-19 14:36:37 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：14
- 精读区：14
- 速读区：0

## 今日简报（AI）
今日研究围绕**自动驾驶闭环后训练与无渲染仿真、实时化具身世界动作模型与智能体接口，以及强化学习与世界生成的可信评测**三条主线形成紧密呼应。在自动驾驶闭环能力突破上，**R-CSD（AlpaGym）**绕开流匹配策略难以计算动作似然的障碍，以噪声配对自蒸馏与可微伯恩斯坦轨迹修复在 512 卡闭环仿真中实现违规间隔里程 2.6 倍提升与停车标志 6 倍适配跃迁；**JEPA-SIM** 则从仿真器底层切入，在融合前多相机特征空间直接预测时序演化并保留宿主模型原生时空融合与记忆，在两大公开基准与 60 个实车路测闭环中做到 8–26 倍加速且误差低于主流 3DGS 渲染器；与此同时，**CoVa** 用单批评家反事实遮蔽价值差与探针自适应难度预算，在舒适性动力学约束下将自博弈策略对外部交通流的责碰撞率从 34.5% 压至 9.5%，**PhotoDAgger** 则将特征对齐反转为仅训练期生效的渲染到实拍翻译器，配以来源词元与打分式规划器解耦大幅拉升分布外闭环得分。

在自动驾驶长尾安全、端侧部署与具身操控实时化上，多篇工作直面工程落地与架构精简的真问题。**DangerWorld** 与 **NavHumans** 分别走生成式三阶段危险世界模型与 3DGS 动态行人运动学验证两条互补路线，将多类驾驶策略的碰撞率大幅压低并暴露出端到端模型“看见却不制动”的感知-动作脱节；**SeamPrune** 则证明在解码器前用 1.8 万参数宽无关统计剪掉 70% 视觉词元即可实测提速 1.45 倍且零掉点，并点破 3D mRoPE 重建位置索引暴跌 31.1 个百分点的隐蔽陷阱。在机器人侧，**SwiftWAM** 以免训练条件互信息探针选定近远时域槽位，从零训练出单卡 4090 上 30 Hz 运行的滚动潜空间世界动作模型；**DirectAct** 跨 WAM 与 VLA 两大架构及 200 次真机实验证实单步零嵌入回归可将动作专家提速逾 9 倍，并用多路径配方划定了去噪的必要边界；**Native-RUA** 以 9B 开源模型统一二维网格指点、闭式多视角三角化与受保护递归强化学习刷新 OOD 操控，**AMiND** 让智能体直接读写世界动作模型原生 KV 缓存破除语言接口精度瓶颈，**WAIM** 则借高斯平滑三维动作图像证实跨本体数据从千小时扩展到七千小时的零样本迁移收益。

在通用基础方法与评测科学上，**APEX** 为离线可验证奖励强化学习确立了零温度准确率投影目标，仅靠两行 KL 坐标伯努利损失就在数学推理与多轮搜索问答上全面击败离线基线并反超在线 GRPO，同时给出群组正负例配比的统计诊断；**WorldAtlas** 则以逾万资产、44 个模型与 200 人盲评统一四大世界生成范式，系统揭示了时空一致性与物理合理性负相关（ρ=-0.43）、30 秒至 60 秒长时序动作与记忆塌陷等关键盲区，为后续驾驶与具身世界模型提供了更严格的诊断标尺。

## 精读区
1. [Closed-Loop Post-Training of Flow-Matching Policies for Autonomous Driving](/202612/19/2612.29249-closed-loop-post-training-of-flow-matching-policies-for-autonomous-driving) （8.9/10）
2. [JEPA-SIM: Render-Free Closed-Loop Driving Simulation](/202612/19/2612.27831-jepa-sim-render-free-closed-loop-driving-simulation) （8.8/10）
3. [Counterfactual Value-Guided Adversarial Training in Self-Play for Robust Autonomous Driving](/202612/19/2612.28405-counterfactual-value-guided-adversarial-training-in-self-play-for-robust-autonomous-driving) （8.7/10）
4. [SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation](/202612/19/2612.29342-swiftwam-rolling-multi-horizon-latent-world-action-models-from-scratch-for-real-time-manipulation) （8.6/10）
5. [PhotoDAgger: On-Policy Distillation of Self-Play Driving Policies into End-to-End Planners via Render-to-Photo Feature Translation](/202612/19/2612.28250-photodagger-on-policy-distillation-of-self-play-driving-policies-into-end-to-end-planners-via-render) （8.5/10）
6. [Native-RUA: Learning to Use Robots Beyond Action Policies](/202612/19/2612.28879-native-rua-learning-to-use-robots-beyond-action-policies) （8.4/10）
7. [DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising](/202612/19/2612.29037-directact-action-experts-can-just-predict-the-action-chunk-without-denoising) （8.2/10）
8. [Mind the Cache: Agentic KV Memory Control for World Action Models](/202612/19/2612.24836-mind-the-cache-agentic-kv-memory-control-for-world-action-models) （8.1/10）
9. [DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies](/202612/19/2612.29367-dangerworld-for-safer-policy-learning-safety-critical-world-models-for-safer-autonomous-driving-poli) （8.0/10）
10. [SeamPrune: One Visual-Token Pruner for Any Driving VLA](/202612/19/2612.25979-seamprune-one-visual-token-pruner-for-any-driving-vla) （7.9/10）
11. [APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR](/202612/19/2612.28864-apex-accuracy-projection-from-verifier-labeled-experience-for-offline-rlvr) （7.9/10）
12. [NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation](/202612/19/2612.24126-navhumans-safety-critical-pedestrian-scenarios-for-post-training-and-closed-loop-evaluation) （7.8/10）
13. [WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence](/202612/19/2612.29238-worldatlas-a-unified-large-scale-benchmark-for-world-generation-toward-world-intelligence) （7.7/10）
14. [WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models](/202612/19/2612.26898-waim-scaling-cross-embodiment-manipulation-with-world-action-image-models) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
