# 日报 · 2026-12-20

- 最近生成时间：2026-12-19 19:31:01 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：14
- 精读区：14
- 速读区：0

## 今日简报（AI）
今日研究聚焦**具身扩散/流匹配策略后训练与世界动作模型效率突破、自动驾驶安全捷径清除与闭环交通仿真、以及在线三维感知与多模态空间评测防作弊**三条清晰主线。在机器人策略后训练与世界动作模型方向，**PACE-GRPO** 通过实证测出链内去噪扰动在抵达执行端时衰减至不足 1% 的根因，改以输出空间持久窗口探索与末步梯度代理，横跨 Cosmos Policy 与 π0.5 在多套仿真与真机上实现全面跃升；**PVD** 在严格受控单因素对照中证实，对流匹配 VLA 蒸馏而言“监督教师中间求解器速度场”显著优于“监督最终动作块（DAgger）”，并诚实划定了极少步数与跨步数网格的崩溃边界。围绕世界动作模型的鲁棒性与推理开销，**SLAP** 提出“像素适于预训练、语义潜变量单步回归适于后训练”的范式，裁去 Wan2.2 后半层并缓存 KV 使推理提速 4 倍且在零机器人预训练下大幅拉升 OOD 表现；**Sage-DexMan** 将灵巧手 WAM 物理分解为视频、3D 手物点流、URDF 正运动学手部拓扑与关节动作四元链，在双臂 20 自由度真机上大幅拉开与 Cosmos 3 的差距；**Cardea** 以零额外主干参数的注意力对数门控自发学会按阶段动态权衡“看眼前”与“信想象”；**LARO** 则借同一座 4 层潜空间 Transformer 兼任前瞻起草与批推演打分，在四足真机机载 10 Hz 跑出 86.7% 零样本导航成功率；**Smooth-RTC** 更用雅可比特征谱揭露 RTC 存在无法调平滑的真机安全硬下界，证明极简无雅可比凸混合即可安全部署。

在自动驾驶闭环仿真、安全鲁棒与显式建景上，多篇工作直击被主流过滤榜单掩盖的真实短板。**ACF + FR Credit** 以仅 14.7M 参数的物理空间智能体中心流在场景初始化上击败 6 亿参数潜空间模型，并借评测指标直方图可加性给出零重仿真闭式反事实信用分配，登顶 2025 Waymo Sim Agents 总榜第一与 Waymo 场景生成闭环第一；**ClearDrive** 揭露仅调暗前车刹车灯（占画面 0.24% 像素）即可令主流相机-激光雷达规划器碰撞暴增 5.8 倍的 2D 捷径，通过 4 帧纯雷达隔离静态分支与训练期可剪除动态占据头守住安全底线；**TD-SRFT** 将专家接管监督与伪仿真 GRPO 融进单阶段并引入能力感知双重控流，以更少算力反超序贯 SFT→RL 刷新 Bench2Drive VLA 榜单；**DriveMirror** 则推出首个面向动态驾驶场景的可执行 Blender 代码构建基准，系统揭示前沿多模态编码智能体“前视逼真但鸟瞰三维度量严重失真”的共性瓶颈。

在三维基础感知与具身评测科学上，三篇高含金量诊断工作共同抬高了领域的实证标尺。**WASO** 经 Oracle 误差拆解锁定每帧深度尺度漂移是因果在线 3D 点追踪的核心代价，以训练无关的世界锚定 PnP 尺度优化让单帧深度基础模型在双向模式下反超离线 3D 追踪 SOTA 并外溢赋能视频深度与位姿估计；**COOK-E** 将自适应人类伙伴、精细双臂操作、自然语言通信与真实墙钟延迟融进仿真与真机厨房协作，证明在 80 组前沿 Agent 与 VLA 配置中有 79 组因高延迟阻塞与失误而拖累人类单干；**EgoShift** 用相机视场几何解析钉死第一人称空间更新的纯动作捷径上限，揭穿全部前沿 VLM 在 90°/180° 旋转中几乎不看图、仅靠“正前方先验”作答且加长推理预算反而倒退的深层缺陷。

## 精读区
1. [Rethinking Exploration in Online RL with Diffusion-Based Robot Policies](/202612/20/2612.17766-rethinking-exploration-in-online-rl-with-diffusion-based-robot-policies) （8.8/10）
2. [Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation](/202612/20/2612.28604-agent-centric-scene-initialization-and-future-replacement-policy-optimization-for-realistic-traffic) （8.8/10）
3. [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](/202612/20/2612.28093-end-to-end-driving-via-decoupled-camera-lidar-world-modeling) （8.7/10）
4. [Predicting Semantic Latents for Robust and Efficient World-Action Models](/202612/20/2612.24777-predicting-semantic-latents-for-robust-and-efficient-world-action-models) （8.6/10）
5. [Grounding Dexterous World Action Models in Physical Representations](/202612/20/2612.24998-grounding-dexterous-world-action-models-in-physical-representations) （8.5/10）
6. [Cardea: Learning How Much Robot Policies Should Rely on Imagination](/202612/20/2612.27229-cardea-learning-how-much-robot-policies-should-rely-on-imagination) （8.4/10）
7. [What Does It Cost to Go Online? Depth-Scale Consistency in Causal 3D Point Tracking](/202612/20/2612.12897-what-does-it-cost-to-go-online-depth-scale-consistency-in-causal-3d-point-tracking) （8.3/10）
8. [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks](/202612/20/2612.27404-cook-e-beyond-solo-tasks-towards-human-robot-collaboration-in-long-horizon-kitchen-tasks) （8.2/10）
9. [Outcome or Process? Rethinking Supervision for Flow-Matching VLA Policies](/202612/20/2612.27871-outcome-or-process-rethinking-supervision-for-flow-matching-vla-policies) （8.1/10）
10. [Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving](/202612/20/2612.17955-learning-from-expert-takeovers-adaptive-single-stage-post-training-for-closed-loop-autonomous-drivin) （8.0/10）
11. [EgoShift: Bounding the Action-Only Shortcut in Egocentric Spatial Updating for Vision-Language Models](/202612/20/2612.20218-egoshift-bounding-the-action-only-shortcut-in-egocentric-spatial-updating-for-vision-language-models) （8.0/10）
12. [LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation](/202612/20/2612.26008-laro-look-ahead-and-roll-out-with-a-dual-mode-world-action-model-for-visual-navigation) （7.8/10）
13. [How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance](/202612/20/2612.10747-how-smooth-can-real-time-action-chunking-be-success--smoothness-trade-offs-of-inference-time-guidanc) （7.7/10）
14. [DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language](/202612/20/2612.29442-drivemirror-benchmarking-executable-driving-scene-construction-from-video-and-language) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
