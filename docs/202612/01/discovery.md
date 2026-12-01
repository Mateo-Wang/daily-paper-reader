# 2026-12-01 检索覆盖与研究线索

本轮（2026-12-01，Asia/Shanghai）通过代理在线检索与 export.arxiv.org 实时接口完成全部 8 个来源族与 9 条研究轴的多源发现，并与现有 docs/ 及 archive/codex_daily/state.json 严格去重。arXiv API 核验确认 2026-11-28 至 12-02 在 cs.RO / cs.CV / cs.LG / cs.AI / eess.SY 均无新提交（0 篇），最新未读批次为 2026-11-27（2611.36089–2611.37956，319 篇）叠加 11 月前序未读强工作，去重后共获得 702 篇未读候选并初筛出 146 篇高相关短名单。随后下载并完整提取 83 篇 PDF 全文（83/83 成功，0 失败），按三维反通胀标尺逐篇页码核验后正式入库 55 篇全文本精读与常规推荐论文（4 篇 priority_reading 8.90–9.14：ARGUS、CamCanvas、Temporal Grounding Video Reasoning、Self-Regression-Test；51 篇 regular_intake 8.24–8.82），淘汰 28 篇全文本核验存在数据口径、实验漏洞、算力/延迟回避或边界薄弱的候选，其余未下载全文的 63 篇候选严格保留在待续线索中，不冒充精读入库。社交平台 X/Twitter 与小红书仅覆盖免登录搜索引擎公开索引，受登录墙与反爬限制无法直接抓取动态与笔记正文，已如实标注且未绕过。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## 九轴主查询轮询

本轮计划：driving, robotics, representation_geometry, generative_dynamics。
实际核验：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。

- **driving**：export.arxiv.org cat:cs.RO OR cat:cs.CV autonomous driving closed-loop RL world model 2611.36..37；site:arxiv.org/abs/2611 autonomous driving AlpaSim nuPlan NAVSIM world action model（此前连续 1 天未分配）
- **robotics**：export.arxiv.org cat:cs.RO VLA manipulation tactile force humanoid loco-manipulation 2611.36..37；site:arxiv.org/abs/2611 CogACT2 Metric-VLA RALLY COMPASS M-WAM humanoid manipulation（此前连续 1 天未分配）
- **representation_geometry**：site:arxiv.org/abs/2611 VGGT 3D geometry point tracking event vision spatial representation；export.arxiv.org cat:cs.CV 3D reconstruction camera pose tracking recurrent event vision 2611.36..37（此前连续 1 天未分配）
- **generative_dynamics**：site:arxiv.org/abs/2611 world model video generation panorama memory MatNWM GroundedDream LeWAM；export.arxiv.org cat:cs.CV OR cat:cs.RO world action model diffusion planning 2611.36..37（此前连续 1 天未分配）
- **action_realtime**：site:arxiv.org/abs/2611 quantization DiT ViT Hadamard diffusion caching MPC real-time；export.arxiv.org cat:cs.RO OR cat:cs.LG speculative decoding quantization diffusion control 2611.36..37（此前连续 1 天未分配）
- **reasoning_causality**：site:arxiv.org/abs/2611 temporal grounding video reasoning causal world model code world；export.arxiv.org cat:cs.CV OR cat:cs.AI video reasoning temporal grounding multi-turn conversation（此前连续 1 天未分配）
- **memory_adaptation_agents**：site:arxiv.org/abs/2611 self-regression test skill repair memory test-time adaptation VLA VLN；export.arxiv.org cat:cs.AI OR cat:cs.LG agent memory test-time adaptation latent dynamics（此前连续 1 天未分配）
- **rl_data_rewards**：site:arxiv.org/abs/2611 robotic reward model RL post-training flow policy generalist robot；export.arxiv.org cat:cs.RO OR cat:cs.LG reinforcement learning flow matching reward model（此前连续 1 天未分配）
- **evaluation_science**：site:arxiv.org/abs/2611 anytime-valid selective evaluation embodied AI progress benchmark audit；export.arxiv.org cat:cs.LG OR cat:cs.RO evaluation benchmark calibration failure analysis（此前连续 1 天未分配）

## preprints · searched_with_hits

arXiv 官方 API 核验确认 2026-11-28 至 12-02 上述五类目无新发布；本轮所有 55 篇入库论文均下载完整 PDF 并提取全文后逐篇页码核验。

- 查询：export.arxiv.org API cat:cs.RO / cs.CV / cs.LG / cs.AI / eess.SY submittedDate 2026-11-26..2026-12-02
- 查询：site:arxiv.org/abs/2611 autonomous driving VLA world model tactile geometry RL evaluation
- [来源](https://arxiv.org/abs/2611.37876v1)
- [来源](https://arxiv.org/abs/2611.36476v1)
- [来源](https://arxiv.org/abs/2611.37452v1)
- [来源](https://arxiv.org/abs/2611.36802v1)
- [来源](https://arxiv.org/abs/2611.37909v1)
- [来源](https://arxiv.org/abs/2611.36153v1)

## conferences · searched_with_hits

通过 OpenReview 与 HuggingFace Papers 公开索引追踪近期热点投稿与讨论线索，所有结论与数据均回溯至原始 arXiv PDF 全文核验。

- 查询：site:openreview.net autonomous driving robotics world model VLA November 2026
- 查询：site:huggingface.co/papers robotics autonomous driving world model 2026-11-27
- [来源](https://arxiv.org/abs/2611.37948v1)
- [来源](https://arxiv.org/abs/2611.36151v1)
- [来源](https://arxiv.org/abs/2611.20741v1)

## official_global · searched_with_hits

命中 Valeo.ai (ARGUS)、NVIDIA/Tübingen (Pisco Sour)、Google DeepMind (MatNWM)、MSRA (CogACT2)、Uber AV Labs (GeoWAM)、Horizon Robotics (EponaX) 等机构工作并均以全文 PDF 核验。

- 查询：site:valeoai.github.io OR site:research.nvidia.com OR site:deepmind.google autonomous driving world model 2026
- 查询：site:microsoft.com/en-us/research OR site:uber.com OR site:physicalintelligence.company robotics driving 2026
- [来源](https://valeoai.github.io/Argus)
- [来源](https://danieldauner.github.io/pisco-sour)
- [来源](https://arxiv.org/abs/2611.36153v1)
- [来源](https://arxiv.org/abs/2608.23486v3)

## academic_labs · searched_with_hits

重点核查国内外高校与联合实验室的具身控制、三维重建、视频推理与评测审计全文，所有作者与机构均按 PDF 首页逐一核对。

- 查询：Stanford Berkeley ETH CMU Tsinghua PKU SJTU NTU NUS robotics VLA world model November 2026
- 查询：TUM Oxford Freiburg UMN Trento Fudan robotics driving 3D geometry 2611
- [来源](https://arxiv.org/abs/2611.37676v1)
- [来源](https://arxiv.org/abs/2611.06905v1)
- [来源](https://arxiv.org/abs/2611.37830v1)
- [来源](https://arxiv.org/abs/2611.37348v1)

## projects_code · searched_with_hits

核对正文声明的 GitHub 仓库与项目页 URL，未逐一克隆运行训练脚本，仅就论文声明与公开状态如实标注。

- 查询：site:github.com OR site:github.io 2611.37 OR 2611.36 VLA world model driving robotics
- 查询：site:github.com "cogact2" OR "vggt-mu" OR "SGHAQuant" OR "xinjian-Yi/SRT" OR "lasgroup/generalist-improvement"
- [来源](https://github.com/microsoft/cogact2)
- [来源](https://github.com/xinjian-Yi/SRT)
- [来源](https://github.com/davnords/vggt-mu)
- [来源](https://github.com/lasgroup/generalist-improvement)
- [来源](https://github.com/kohillyang/SGHAQuant)
- [来源](https://github.com/huawei-csl/MACaQ)
- [来源](https://shuyansy.github.io/TGR-Reliance/)
- [来源](https://rally-robot.github.io/)

## x_social · searched_no_hits

受 X/Twitter 登录墙与反爬限制，仅通过搜索引擎公开索引检索，未登录亦未绕过访问控制；未命中公开索引不代表平台内无相关讨论。

- 查询：site:x.com ("ARGUS" OR "CamCanvas" OR "CogACT2" OR "Pisco Sour" OR "MatNWM") 2026
- 查询：site:twitter.com ("Metric-VLA" OR "VGGT-mu" OR "Self-Regression-Test") 2026

## xiaohongshu · searched_no_hits

受小红书登录门槛与反爬机制限制，仅覆盖搜索引擎公开网页索引；未登录且未绕过反爬，无法读取笔记正文或评论区。

- 查询：site:xiaohongshu.com 具身智能 VLA 世界模型 自动驾驶 论文 2026 11
- 查询：site:xiaohongshu.com CogACT2 ARGUS 世界模型 强化学习 2026

## radar_community · searched_with_hits

社区与论文雷达仅用于线索发现与热点交叉对照，所有技术细节与实验数值均以原始 arXiv PDF 全文核验为准。

- 查询：site:zhihu.com OR site:mp.weixin.qq.com 具身智能 VLA 世界模型 自动驾驶 2026 11
- 查询：site:huggingface.co/papers/date/2026-11-27
- [来源](https://arxiv.org/abs/2611.37452v1)
- [来源](https://arxiv.org/abs/2611.36473v1)
- [来源](https://arxiv.org/abs/2611.37509v1)

## 待追溯线索

- SAGE-Drive: Benefit-Aware Adaptive Reasoning for Autonomous Driving Planning：[来源](https://arxiv.org/abs/2611.29947v1)；全文本核验后淘汰：仅在 225 对开环测试对上评估，ADE 相对随机仅提升 6.1 mm，且缺少任何自适应推理基线对比。
- KROMA: Knowledge-Retaining Online Multimodal Adaptation for 3D Object Detection in Changing Driving Conditions：[来源](https://arxiv.org/abs/2611.37227v1)；全文本核验后淘汰：正文将 73.55% BEV@0.5 误引为 3D@0.3，且在线适应阶段依赖真值 3D 标注。
- Exposure-Window Online Occupancy Calibration and Learned Backups for Safe Navigation Among Moving Obstacles：[来源](https://arxiv.org/abs/2611.37657v1)；全文本核验后淘汰：局限于四旋翼/2D 障碍物场景，单作者无机构信息与开源代码，与自动驾驶/操作核心轴迁移度偏低。
- WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors：[来源](https://arxiv.org/abs/2611.36881v1)；全文本核验后淘汰：与学习型世界模型对比时使用了真值未来占用网格，所报 1270 FPS 未计入 Actor Erase-Print，且 RC 仅 0.07–0.33。
- ReactDrive: Self-Reactive Driving World Model：[来源](https://arxiv.org/abs/2611.27024v1)；全文本核验后淘汰：仅评估事实 ADE 与 2D YOLO 重叠碰撞率，且生成质量 FID 落后于 Cosmos3。
- Fresh, Not Full: Closed-Loop Latent Prediction for Cooperative Perception over Real C-V2X Links：[来源](https://arxiv.org/abs/2611.36561v1)；全文本核验后淘汰：对 CoSDH 5x5 卷积邻域存在 6 倍字节口径偏差，且选择阶段延迟高达 125.6 ms。
- PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving：[来源](https://arxiv.org/abs/2610.11382v1)；全文本核验后淘汰：相对基线仅提升 +0.3/+0.4 PDMS，EC 骤降至 70.5，单帧延迟 342 ms 且存在 oracle PDM 评分捷径。
- SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving：[来源](https://arxiv.org/abs/2611.20107v1)；全文本核验后淘汰：仅使用特权 BEV/矢量输入，CARLA DS 落后于 DreamerV3，且闭环碰撞前风险头预测值低于 0.02。
- Beyond Decoupled Control: Rethinking Whole-Body Navigation for Humanoid Robots：[来源](https://arxiv.org/abs/2611.37799v1)；全文本核验后淘汰：盲步态回放即可达 80% 成功率，组合完成率 15.6%（p=0.426）无统计显著性，真机仅 9 次原语测试。
- Parvulus: A 10M-Scale World Action Model for Robot Manipulation：[来源](https://arxiv.org/abs/2611.37870v1)；全文本核验后淘汰：无真机验证，仅测 LIBERO，且 LIBERO-Plus 70.9% 落后现有 SOTA 逾 20 个百分点。
- CMC-WAM: Causal Mechanism Coupling for World Action Models：[来源](https://arxiv.org/abs/2611.37450v1)；全文本核验后淘汰：N=1 仅涨 +0.6 pp，N=4 延迟暴增至 2.72 倍，且缺乏真机基线对照。
- Ternary Vision Encoders Without the Straight-Through Estimator: Toward Onboard Robot Perception：[来源](https://arxiv.org/abs/2611.36328v1)；全文本核验后淘汰：仅在 CIFAR-10 与 Tiny-ImageNet 验证，无任何 VLA 或机器人实测。
- SReWAM: JEPA-Written TTT-Memory for One-Step World-Action Models：[来源](https://arxiv.org/abs/2611.36798v1)；全文本核验后淘汰：在 pi0.5+JEPA 上增加 76.6M 参数与 2 倍专家延迟仅换得 +0.7 pp，且只挑了 4 个 RoboTwin 干净任务。
- Reusing Scene-Graph Readouts Across Asynchronous Robot Updates：[来源](https://arxiv.org/abs/2611.37380v1)；全文本核验后淘汰：仅在 3 层宽 12 的玩具 tanh GNN 小图上得到负向结果，实验规模过小。
- SR-VLA: Stall-Reduced VLA Execution via Predicted-Input Lookahead and Selective KV Cache Repair：[来源](https://arxiv.org/abs/2611.22356v2)；全文本核验后淘汰：5 个阈值按 LIBERO 子套件逐一调参，仅仿真测试，加速比仅 1.27 倍 OpenVLA-OFT。
- ODEAction: From Predicting Chunks to Evolving Actions：[来源](https://arxiv.org/abs/2611.09672v2)；全文本核验后淘汰：每步运行 VLA 动作头却完全未报告推理延迟或控制频率，核心实时性主张无法核实。
- Grounded in Imagination: Belief-Guided Embodied Task Planning in Uncertain, Dynamic Environments：[来源](https://arxiv.org/abs/2611.37955v1)；全文本核验后淘汰：相对朴素方法仅涨 +1.3/+0.4 pp，Brier 分数劣于均匀分布，且仅在符号文本图上测试。
- Learning Maximal Lyapunov Functions for Deep Reinforcement Learning-based Controllers on Matrix Lie Groups：[来源](https://arxiv.org/abs/2611.37732v1)；全文本核验后淘汰：形式化证明仅在 SO(2) 成立，定理 1 在 SO(3)/SE(3) 未验证且仅限纯运动学控制。
- Reasoning Without Inference Cost: Latent Semantic Scaffolding for Robot VLA Policies：[来源](https://arxiv.org/abs/2609.04893v1)；全文本核验后淘汰：仅 1 个 Stage-2 任务与 3 个仿真任务，探针轮廓系数仅 0.037–0.047，机制证据过弱。
- Gated Recursive Self-Improvement for Robot Policies: From Self-Practice to Program Adaptation：[来源](https://arxiv.org/abs/2611.36868v1)；全文本核验后淘汰：事后剔除随机种子仅剩 n=2，Spatial 4 种子败 2，且 seed 0 输给数值搜索基线。
- MotionMEM: Self-Supervised Motion Tokens as Memory for Vision-Language-Action Policies：[来源](https://arxiv.org/abs/2611.36715v1)；全文本核验后淘汰：依赖 Wan VAE 慢 4 倍，RoboMME 落后 SOTA 21 个百分点，且遮挡锚帧时即失效。
- Risk-Controlled Test-Time Adaptation for Vision-Language-Action Models：[来源](https://arxiv.org/abs/2611.26438v1)；全文本核验后淘汰：求助率高达 49%–66%，oracle 专家与评测 ID 0–9 重叠，且每轮需 200+ 次校准 rollout。
- Spatial But Not Temporal Reward Sparsity Drives Slow Policy Learning：[来源](https://arxiv.org/abs/2611.37882v1)；全文本核验后淘汰：仅限于理想化开环线性高斯 REINFORCE ODE 理论推演，缺少现代具身控制实证。
- Diagnosing and Stabilizing RLVR Training through Entropy Dynamics：[来源](https://arxiv.org/abs/2611.36306v1)；全文本核验后淘汰：5 页短文，采用极端人为裁剪 (0.9, 9.0) 诱发坍塌且未报告测试集准确率。
- Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory：[来源](https://arxiv.org/abs/2611.37159v1)；全文本核验后淘汰：在 RL 奖励塑形中简单线性探针即与 RET 持平，且实验局限于单一 20B 编程环境。
- EmbodiedMonitor: Can Embodied Agents Reliably Assess Their Own Performance?：[来源](https://arxiv.org/abs/2611.37053v1)；全文本核验后淘汰：基于 42 个离散 API 与 ID 叠字环境，且使用被测模型自身标注伪进展标签存在自洽隐患。
- PACE-Bench: Physical-interaction Attribution and Capability Evaluation for Vision-Language-Action Policies：[来源](https://arxiv.org/abs/2611.36256v1)；全文本核验后淘汰：7 页 LIBERO 单基准，14.5%–25.7% 失败落入不可分类桶，且依赖启发式阈值。
- Do Inference Optimisations Survive the Closed Loop? A Cross-Layer Time-Budget Analysis of SmolVLA with Jetson Orin Nano Inference：[来源](https://arxiv.org/abs/2611.36267v1)；全文本核验后淘汰：自定义先反量化再 FP16 运行时缺少原生 INT4/INT8 算子，且各配置 Wilson 置信区间高度重叠。
- Mundo: Towards Customizable World Models：[来源](https://arxiv.org/abs/2611.37932v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续结合可控世界模型专项核验。
- AMBI: Anytime Model-Based pi-Improvement：[来源](https://arxiv.org/abs/2611.37844v1)；本轮仅留作摘要线索（未下载全文 PDF），留待后续与模型强化学习策略改进对比。
- Learning Dual-Continuous-Time Schedules for Diffusion Caching：[来源](https://arxiv.org/abs/2611.37710v1)；本轮仅留作摘要线索（未下载全文 PDF），可与今日入选的 Cache or Denoise Less 对照。
- PREP: Predictive Polymorphic Memory for Long-form Egocentric Videos：[来源](https://arxiv.org/abs/2611.37686v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续第一视角长视频记忆专项核验。
- Particle Forcing: Guiding Spatio-Temporal Layouts, Learning Physics-Aware Generation：[来源](https://arxiv.org/abs/2611.37479v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续物理感知视频生成专项核验。
- FlowSurf4D: Dynamic Surface Reconstruction with Dense Correspondences from Multi-View Video：[来源](https://arxiv.org/abs/2611.37461v1)；本轮仅留作摘要线索（未下载全文 PDF），留待后续动态 4D 表面重建对照。
- What to Reinforce: Long-Horizon Value-Guided Preference Optimization for Test-Time Adaptation in Vision-Language Navigation：[来源](https://arxiv.org/abs/2611.37434v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续 VLN 测试时偏好优化核验。
- LightDecision-1: An Open-Vocabulary Probabilistic Multimodal Decision Model：[来源](https://arxiv.org/abs/2611.37375v1)；本轮仅留作摘要线索（未下载全文 PDF），留待后续开放词表决策模型追踪。

## 原始来源未核验通过

