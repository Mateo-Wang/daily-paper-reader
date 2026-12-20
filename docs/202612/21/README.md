# 日报 · 2026-12-21

- 最近生成时间：2026-12-20 18:58:00 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：15
- 精读区：15
- 速读区：0

## 今日简报（AI）
今日研究聚焦**自动驾驶高能效世界动作模型与安全控制、具身长程原生记忆与流匹配单步加速、以及双系统接口与传感器底层的实证审计**三条清晰主线。在自动驾驶决策、安全与基础标定方向，**GaLaDrive** 摆脱了传统视频型世界动作模型对像素纹理与外观的沉重负担，在压缩三维语义高斯潜空间中以单向世界到动作混合 Transformer 仅凭 421M 参数与 140 ms 延迟拿下 NAVSIM v2 Navtest 90.0 与 Navhard 36.7；**Distributional Neural CBF** 精准揭示随机交通下期望障碍函数漏检 1% 尾部碰撞的盲区，通过分布预测消除自举悲观偏置，在 WOSAC 上仅以 0.78% 干预率将车车碰撞压降 98.5% 并零样本迁移至 CAT-K；**Agent-Guided Ensemble Planning** 证出多模型差异化集成适合同模态平均、带工具编码智能体适合在几何分叉处跨模态裁决，夺得 nuReasoning 2026 三项第一；**Sampling-Based Motion Replanning** 与 **KKT-Inspired Learning** 则分别从 2 ms 并行控制空间 MPPI 零曲率违规精修和 KKT 边界敏感安全梯度两路提升端到端规划质量；而 **The Bend Is in the Data** 仅凭录制数据自带的加速度计重力方向，无需真值即揪出六大公开激光雷达数据集 0.075°–0.24° 的系统光束俯仰角误差，修正后垂直漂移直接腰斩。

在具身世界动作模型、长程记忆与流匹配实时控制方向，多篇工作直面“如何记住过去”与“如何又快又稳地动起来”两大瓶颈。**WorldMemory** 让同一座 World DiT 在训练期以 128 个固定门控记忆 token 同时承担历史视频片段回忆与未来预测，在 $O(1)$ 恒定推理开销下把 16 步间隔回忆准确率从 3.3% 拉升至 100%，并在四项双臂真机长程任务上领先 $\pi_{0.6}$-Mem 30 个百分点；**GoWAM** 将子目标完成态预测与阶段记忆自蒸馏进无记忆学生，在 20 子任务柔性装包上大幅超越 $\pi_{0.5}$；**$\sigma$-Shift** 在理论上揭露流匹配满噪端点 $\sigma=1$ 存在有效监督归零与源信息抹除的终端奇点，提出免训练内部噪声起跳与动作结构化先验，在单步推理下击败 $\Delta$-Flow；**DynaFlow+** 把可微物理动力学嵌入流匹配终点重建，以流时间单阶段统一全身动作追踪与稀疏遥操生成并零样本落地 Unitree G1；**RoboPRM** 则通过仿真中间态反事实分叉补齐测试时引导的局部选向能力，同时诚实暴露现有 WAM 想象推演在细粒度接触保真度上的短板。

在三维基础先验与具身评测科学上，三篇高密度受控研究为下一代架构划定了明确标尺。**GenMap** 在严格同数据同监督的缩放对比中证实，1.3B–14B 视频扩散主干在前馈三维重建上拥有远陡峭于 DINO 自蒸馏与 V-JEPA 2.1 的几何缩放斜率，以直接几何解码将点图误差较 MapAnything (Apache) 大降逾 30% 并超越 VGGT-$\Omega$ 与 Depth Anything 3；**Context Conditioning in VLAs** 横评六大 VLA 家族与三套基准，确立“只传策略看不见的最小信息、严防冗余文本锁死格式依赖、用规划器真实输出对齐闭环训练”四条双系统文本接口铁律；**LIBERO-Belt** 将传送带运动、无计数重复与实测推理延迟计费引入桌面操控，证明延迟足以直接翻转 VLA 榜单排名并以极简双帧差分通道 $\pi_\Delta$ 领跑仿真与真机；**Control-Aware Tokenization** 则通过通道 ZCA 白化与等预算解码对照证明静态像素重建精度与世界模型推演可预测性相互解耦，为世界模型分词器适配立下无混淆评测标杆。

## 精读区
1. [GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space](/202612/21/2612.22137-galadrive-an-efficient-world-action-model-in-semantic-gaussian-latent-space) （8.8/10）
2. [WorldMemory: Unifying Recall and Prediction in World Action Models](/202612/21/2612.18403-worldmemory-unifying-recall-and-prediction-in-world-action-models) （8.7/10）
3. [Distributional Safety for Autonomous Driving via Neural Control Barrier Functions](/202612/21/2612.23407-distributional-safety-for-autonomous-driving-via-neural-control-barrier-functions) （8.6/10）
4. [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](/202612/21/2612.23105-what-should-a-planner-tell-an-action-model-an-empirical-study-of-context-conditioning-in-vis) （8.5/10）
5. [σ-Shift: Rethinking Flow Initialization for One-Step Action Generation in World-Action Models](/202612/21/2612.18007-shift-rethinking-flow-initialization-for-one-step-action-generation-in-world-action-models) （8.5/10）
6. [GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors](/202612/21/2612.22925-genmap-scaling-feed-forward-3d-reconstruction-with-video-generative-priors) （8.4/10）
7. [The Bend Is in the Data: LiDAR Beam Elevation Errors in Six Public Datasets, Estimated from Gravity](/202612/21/2612.28101-the-bend-is-in-the-data-lidar-beam-elevation-errors-in-six-public-datasets-estimated-from-gr) （8.3/10）
8. [LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving](/202612/21/2612.25945-libero-belt-benchmarking-vision-language-action-models-when-the-world-keeps-moving) （8.2/10）
9. [DynaFlow+: Unifying Humanoid Motion Tracking and Generation via Dynamics-Embedded Flow Matching](/202612/21/2612.22298-dynaflow-unifying-humanoid-motion-tracking-and-generation-via-dynamics-embedded-flow-matchin) （8.1/10）
10. [Control-Aware Tokenization for Video World Models of Physical Interaction](/202612/21/2612.28335-control-aware-tokenization-for-video-world-models-of-physical-interaction) （8.0/10）
11. [Agent-Guided Ensemble Planning: nuReasoning Challenge 2026 1st Place Solution](/202612/21/2612.24279-agent-guided-ensemble-planning-nureasoning-challenge-2026-1st-place-solution) （8.0/10）
12. [Sampling-Based Motion Replanning for End-to-End Autonomous Driving](/202612/21/2612.26754-sampling-based-motion-replanning-for-end-to-end-autonomous-driving) （7.8/10）
13. [Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering](/202612/21/2612.23627-knowing-how-far-is-not-knowing-which-way-robotics-progress-ranking-model-for-test-time-steer) （7.7/10）
14. [GoWAM: World Action Models with Subgoal Imagination](/202612/21/2612.28160-gowam-world-action-models-with-subgoal-imagination) （7.7/10）
15. [KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners](/202612/21/2612.22782-kkt-inspired-learning-for-balancing-safety-and-progress-in-driving-planners) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
