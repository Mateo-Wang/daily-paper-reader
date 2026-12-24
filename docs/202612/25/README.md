# 日报 · 2026-12-25

- 最近生成时间：2026-12-24 18:51:47 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：15
- 精读区：15
- 速读区：0

## 今日简报（AI）
今日研究沿着**自动驾驶闭环强化学习与规划后训练、通用空间记忆与高频实时流匹配控制，以及具身智能体自改进与高接触物理动力学**三条主线纵深展开。在自动驾驶方向，五篇工作从闭环训练范式、转移一致性、互补专长蒸馏、前馈四维重建与运动预判切入：**AutoSandbox** 将标注驾驶日志编译为冻结感知特征空间内的免渲染闭环沙盒，并提出带理论偏差界的 DMR-PPO，首次在不依赖模仿学习的前提下从零强化学习打平顶尖端到端模型且大幅压低算力成本；**ReTranDrive** 把驾驶 VLA 的优化目标从孤立单帧转向连续规划转移一致性，以模仿平滑铰链、仿真可验证二值奖励与冻结参考止梯度归因将 NAVSIM 推至人类表现的 99.58% 并完整开源；**Driving-OPD** 揭示 GRPO 组内方差缩放天然诱发安全（Dr.GRPO）与效率（VGS-GRPO）两类互补专长，经胜差筛选与双教师对称 JSD 在策略蒸馏让纯自回归无 CoT 策略刷新双榜；**GoForward** 将局部表面几何锚定与查询时零参数源帧纹理复用结合，以极低延迟开销打破前馈 4DGS 纹理模糊瓶颈；**FlowGuide** 则以严密控制变量消融证伪观测光流增益，用预测未来光流变化无框监督单目空间注意力并触发提前制动，大幅削减移动目标碰撞。

在基础空间表征、实时动作加速与保多样性 RLVR 主线上，四篇工作直击物理智能体的底层算力、泛化与探索瓶颈。**Memor** 证明仅凭相机位姿与度量几何预训练扩展至 6B 参数即可涌现跨任务通用场景记忆，在高达 2,048 视角免平差重建上超越传统 SfM 且支持流式回环校正，冻结主干仅训轻量解码器即可在 4D 追踪、3D 语言定位、机器人导航与动态新视点合成上全面领先；**OneFlow / OneFlow+** 巧妙将流匹配多步串行去噪改排为跨重规划步的对角线并行滚动流水线，辅以流式对齐、下三角并行重构与静态图执行引擎，免训练将 GR00T N1.7 与 Fast-WAM 压入 9.77–16.62 毫秒实时线并在真机打冰球等动态任务中成倍提分；**Intuit-WAM** 在冻结世界动作模型前置轻量直觉记忆集成与免 rollout 校准的三态知觉门控，按任务容忍度、自身无知度与夹爪歧义度动态分流，将经验直接转化为算力节省；**βBPO** 则从梯度流理论证出 GRPO 的“富者愈富”过锐化病因，基于 β-Bregman 信息投影提出组内保多样性更新，稳居 KL—精度帕累托前沿并与跨查询加权方法正交互补。

在人形全身控制、机器人智能体与接触动力学方向，六篇工作共同推动具身系统走向高可靠、低试错与力觉接地。**SIMON** 让编程智能体直接编写 50 Hz 全身运动代码并借里程计感知全局追踪器 HERO-S 诊断物理失配，通过纯语言递归自改进沉淀经验与技能库，免权重更新打通仿真、真机迁移与无仿真在线学习；**WorldRUA** 为零样本机器人使用智能体引入按规划充分性生长的中心凹 3D 世界模型，先演练认证再动臂、仅在不确定时主动近看并持久化场景记忆，把真机试错转化为内部思考并跨任务提速 1.7 倍；**LatentBFM** 用弱正交非对称双前向在线 TD-JEPA 与共享参考度量取代强正交 FB 约束，以 8.37M 冻结策略在真机 Unitree G1 上实现 50 Hz 零样本全身控制；**Litchi** 按空间尺度与控制频率分层打造多尺度智能体仿真器并锁定人类与真机不可篡改检验边界，验证三项零样本真机迁移；**BDM** 在 25 万次真机仓格推挤周期上用单一流匹配速度场联合预测力/力矩、轨迹与接触后视觉，证实预测力矩是压低运动误差的决定性杠杆；**Touch-AoE** 则以共享手部网格与双向裸手/手套编辑统一接近几何与触觉响应，借助 2,000 小时人类视频标注赋能三套真机灵巧手。

## 精读区
1. [AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving](/202612/25/2612.38555-autosandbox-driving-logs-as-sandboxes-for-efficient-reinforcement-learning-of-end-to-end-d) （8.8/10）
2. [Memor: Scaling Flexible Memory Decoding for Spatial Intelligence](/202612/25/2612.38632-memor-scaling-flexible-memory-decoding-for-spatial-intelligence) （8.8/10）
3. [Parallelizing Flows for One-Pass Action Generation](/202612/25/2612.37079-parallelizing-flows-for-one-pass-action-generation) （8.7/10）
4. [ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving](/202612/25/2612.38559-retrandrive-a-reinforced-transition-aware-framework-for-vision-language-action-autonomous) （8.6/10）
5. [Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation](/202612/25/2612.38396-driving-opd-learning-complementary-driving-experts-with-reward-variance-aware-rl-and-on-po) （8.5/10）
6. [Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](/202612/25/2612.35514-do-as-simon-says-agentic-self-improving-motion-synthesis-for-humanoid-robots) （8.4/10）
7. [WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model](/202612/25/2612.38306-worldrua-zero-shot-robot-use-agents-with-a-built-in-world-model) （8.3/10）
8. [LatentBFM: A Latent-Predictive Behavioral Foundation Model for Zero-Shot Humanoid Whole-Body Control](/202612/25/2612.39159-latentbfm-a-latent-predictive-behavioral-foundation-model-for-zero-shot-humanoid-whole-bod) （8.2/10）
9. [GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving](/202612/25/2612.38685-goforward-geometry-and-observation-grounded-feed-forward-4d-gaussian-reconstruction-for-au) （8.1/10）
10. [Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks](/202612/25/2612.39582-intuit-wam-an-intuition-first-world-action-model-that-predicts-only-what-its-memory-lacks) （8.0/10）
11. [Diversity-Preserving RLVR via Information Projection](/202612/25/2612.38168-diversity-preserving-rlvr-via-information-projection) （8.0/10）
12. [Litchi: A Multiscale Agentic Simulator for Physical AI](/202612/25/2612.38163-litchi-a-multiscale-agentic-simulator-for-physical-ai) （7.9/10）
13. [I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation](/202612/25/2612.31969-i-feel-how-you-see-a-dynamics-model-for-predicting-forces-and-kinematics-for-high-touch-ro) （7.8/10）
14. [FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving](/202612/25/2612.27577-flowguide-future-motion-aware-attention-with-hazard-anticipation-for-monocular-end-to-end) （7.7/10）
15. [Touch-AoE: Joint Tactile and Geometric Modeling of Egocentric Hand Manipulation](/202612/25/2612.37032-touch-aoe-joint-tactile-and-geometric-modeling-of-egocentric-hand-manipulation) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
