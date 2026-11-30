# 2026-11-30 检索覆盖与研究线索

本轮（2026-11-30，Asia/Shanghai）通过代理在线检索与 export.arxiv.org 实时接口完成全部 8 个来源族发现，并与现有 docs/ 及 archive/codex_daily/state.json 严格去重。arXiv API 核验确认 2026-11-27 至 11-30 在 cs.RO / cs.CV / cs.LG / eess.SY 均无新提交（0 篇），最新未读批次为 2026-11-26（2611.35xxx–36088）及部分 11 月前序未读强工作。围绕计划主轴（driving, robotics, representation_geometry, generative_dynamics）及其余 5 轴共初筛 56 篇去重候选，下载并完整提取 43 篇 PDF 全文（0 提取失败）；按三维反通胀标尺逐篇页码核验后正式入库 33 篇全文本精读/常规推荐论文（4 篇 priority_reading 8.84–9.12，29 篇 regular_intake 8.20–8.74），淘汰 10 篇全文本核验不过关或指标/代码表述存在隐患的候选（如 ActWorld-JEPA 2611.16579v1、AutoVLA-D 2611.12382v1、Latent Foresight 2611.04839v1、Ego2Sim2Humanoid 2611.19196v1 等），其余 13 篇未下载全文的候选严格保留在待续线索中，不冒充精读入库。社交平台 X/Twitter 与小红书仅完成免登录搜索引擎公开索引检索：受登录墙与反爬限制无法直接抓取动态与笔记正文，已如实标注限制且未尝试绕过。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## 九轴主查询轮询

本轮计划：driving, robotics, representation_geometry, generative_dynamics。
实际核验：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。

- **driving**：cat:cs.RO OR cat:cs.CV autonomous driving world model planning November 2026；site:arxiv.org/abs/2611 autonomous driving VLA closed-loop safety world model（此前连续 0 天未分配）
- **robotics**：cat:cs.RO embodied manipulation dexterous tactile humanoid loco-manipulation 2611；site:arxiv.org/abs/2611 humanoid tactile VLA policy real robot（此前连续 0 天未分配）
- **representation_geometry**：site:arxiv.org/abs/2611 SE(3) OR unit circle OR tactile representation 3D geometry VLA；site:arxiv.org/abs/2611 visual equivariance sparse spatial query distillation（此前连续 0 天未分配）
- **generative_dynamics**：site:arxiv.org/abs/2611 world action model video diffusion JEPA November 2026；site:arxiv.org/abs/2611 flow matching world model perspective BEV generation（此前连续 0 天未分配）
- **action_realtime**：site:arxiv.org/abs/2611 action chunking speculative decoding quantization DiT real-time；site:arxiv.org/abs/2611 asynchronous execution off-road VLA carry-over quantization（此前连续 0 天未分配）
- **reasoning_causality**：site:arxiv.org/abs/2611 counterfactual world model executable scene program attribution；site:arxiv.org/abs/2611 latent barrier steering test-time consolidation parallel thinking（此前连续 0 天未分配）
- **memory_adaptation_agents**：site:arxiv.org/abs/2611 recurrent memory Gated DeltaNet world action model source-time replay；site:arxiv.org/abs/2611 test-time training adaptation policy editing hierarchical memory（此前连续 0 天未分配）
- **rl_data_rewards**：site:arxiv.org/abs/2611 RL post-training UMI DAgger tactile innovation sealed judge；site:arxiv.org/abs/2611 reinforcement learning contact-rich insertion AR-guided data（此前连续 0 天未分配）
- **evaluation_science**：site:arxiv.org/abs/2611 benchmark transfer audit long-horizon world model declarative trials；site:arxiv.org/abs/2611 sealed loop evaluation spurious gains attribution reality check（此前连续 0 天未分配）

## preprints · searched_with_hits

arXiv 官方 API 核验确认 2026-11-27 至 11-30 上述四类目无新发布；所有入选候选均通过下载原始 PDF 提取全文后页码级核验。

- 查询：export.arxiv.org API cat:cs.RO / cs.CV / cs.LG / eess.SY submittedDate 2026-11-26..2026-11-30
- 查询：site:arxiv.org/abs/2611 embodied VLA world model autonomous driving tactile benchmark
- [来源](https://arxiv.org/abs/2611.33794v1)
- [来源](https://arxiv.org/abs/2611.35684v1)
- [来源](https://arxiv.org/abs/2611.35929v1)
- [来源](https://arxiv.org/abs/2611.26405v3)
- [来源](https://arxiv.org/abs/2611.35609v1)
- [来源](https://arxiv.org/abs/2611.08156v2)

## conferences · searched_with_hits

通过 OpenReview 与 HuggingFace Papers 索引追踪近期热点投稿及伴随开源检查，最终以对应 arXiv PDF 原文作为唯一核验口径。

- 查询：site:openreview.net embodied manipulation autonomous driving November 2026
- 查询：site:huggingface.co/papers robotics autonomous driving world model 2026-11
- [来源](https://arxiv.org/abs/2611.36030v1)
- [来源](https://arxiv.org/abs/2611.02104v1)
- [来源](https://arxiv.org/abs/2610.02860v1)

## official_global · searched_with_hits

检获 NVIDIA BirdDreams 项目页并与 arXiv PDF 原文交叉核验；DeepMind/Meta/Wayve/Waymo 公开索引本窗口无高于既定标准的未读新论文发布。

- 查询：site:research.nvidia.com robotics autonomous driving world model BirdDreams November 2026
- 查询：site:deepmind.google OR site:ai.meta.com OR site:wayve.ai OR site:waymo.com robotics driving November 2026
- [来源](https://research.nvidia.com/labs/sil/projects/birddreams/)
- [来源](https://arxiv.org/abs/2611.14815v1)

## academic_labs · searched_with_hits

重点核查国内外核心实验室近期技术报告与长程真机审计研究，所有实验室结论均以 arXiv 原文核验为准。

- 查询：site:baai.ac.cn OR site:tsinghua.edu.cn OR site:shlab.org.cn 具身智能 VLA 世界模型 2026 11
- 查询：MIT CSAIL TUM EPFL Stanford robotics world model November 2026
- [来源](https://arxiv.org/abs/2611.35929v1)
- [来源](https://arxiv.org/abs/2610.02860v1)
- [来源](https://arxiv.org/abs/2611.02104v1)
- [来源](https://arxiv.org/abs/2611.36030v1)

## projects_code · searched_with_hits

记录并核对正文声明的 GitHub 与项目页链接，但未逐行克隆执行训练脚本，仅就论文全文声称状态及链接可达/存在性如实记录。

- 查询：site:github.com OR site:github.io 2611 VLA world model tactile libero-selftest lajepa
- 查询：site:github.com "lingbot-touch" OR "Trailblazer-R" OR "FastRoverVLA" OR "robofacts"
- [来源](https://github.com/ershiyidian/libero-selftest)
- [来源](https://github.com/mt-clemente/lajepa)
- [来源](https://github.com/robbyant/lingbot-touch)
- [来源](https://github.com/DanileHaibo/Trailblazer-R)
- [来源](https://github.com/ADEPT-ORG/FastRoverVLA)
- [来源](https://github.com/Lorite/robofacts)
- [来源](https://github.com/NJU-LINK/LongWM-Bench)
- [来源](https://github.com/yakamoz5/expected-gaussian-ig)

## x_social · searched_no_hits

受 X/Twitter 登录墙与实时时间线抓取限制，仅覆盖搜索引擎公开索引摘要；未登录亦未绕过访问控制。检索无直接可回溯帖子不代表平台内无相关讨论。

- 查询：site:x.com ("SealedLoop" OR "La-JEPA" OR "BirdDreams" OR "SeGo-WAM")
- 查询：site:twitter.com ("LingBot-Touch" OR "EM-WAM" OR "CarryQ") robotics 2026

## xiaohongshu · searched_no_hits

受小红书登录门槛与反爬机制限制，仅覆盖搜索引擎公开网页索引；未登录且未绕过反爬，无法读取笔记正文或评论区细节。

- 查询：site:xiaohongshu.com 具身智能 VLA 世界模型 论文 2026 11
- 查询：site:xiaohongshu.com 自动驾驶 端到端 触觉 VLA 2026

## radar_community · searched_with_hits

社区与日更摘要仅作线索与争议方向发现，一切实验数值和机制陈述均已回溯至原始 arXiv PDF 全文核验，不用社区转述作依据。

- 查询：site:zhihu.com OR site:mp.weixin.qq.com 具身智能 VLA 世界模型 2026 11
- 查询：site:huggingface.co/papers/date/2026-11-26
- [来源](https://arxiv.org/abs/2611.35605v1)
- [来源](https://arxiv.org/abs/2611.35688v1)

## 待追溯线索

- ActWorld-JEPA: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving：[来源](https://arxiv.org/abs/2611.16579v1)；全文本核验后淘汰：虽在聚合 navtest 报高 PDMS，但高难 navhard 落后且正文标注开源链接缺失，暂不入库。
- AutoVLA-D: Learn a Trajectory-Geometric Condition from Reasoning for Autonomous Driving VLA：[来源](https://arxiv.org/abs/2611.12382v1)；全文本核验后淘汰：附录 Checklist Q5 与摘要对代码开源口径冲突且 NeuroNCAP 在扩增设定下存在性能倒退。
- Coordinating Humanoid Loco-Manipulation through Action-Conditioned Latent Foresight：[来源](https://arxiv.org/abs/2611.04839v1)；全文本核验评估约 7.9 分（未达本轮 8.20 精选阈值）：Orin 推理频率仅 0.73 Hz 且各任务子目标切分依赖不对称假设。
- Ego2Sim2Humanoid: Agentic Real-to-Sim for Learning Loco-Manipulation VLAs without Robot Demonstrations：[来源](https://arxiv.org/abs/2611.19196v1)；全文本核验评估约 7.7 分（未达本轮阈值）：真机成功率为 45%/25% 且合成数据过滤淘汰率达 61.7%。
- Route-Guided CBF-QP Repair for Safe Vision-Language-Action Models：[来源](https://arxiv.org/abs/2611.01713v1)；全文本核验后留作线索对照：已入选更强形式安全分层论文 LBS（2611.13227v1），本文暂不重复入库。
- Scene-aware Navigation with Spatial Memory：[来源](https://arxiv.org/abs/2611.35914v1)；全文本核验后暂不入库：空间记忆增量对比与消融严谨度弱于已入选的 MemJev 与 EM-WAM。
- JEPA4R: Embodied JEPA World Models with 4D Point Planning：[来源](https://arxiv.org/abs/2611.19771v1)；全文本核验后暂不入库：方法组合较标准，机制原创度低于同日入选的 La-JEPA 与 SeGo-WAM。
- Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation：[来源](https://arxiv.org/abs/2611.35981v1)；全文本核验后暂不入库：VLA 与 Code-as-Policy 衔接机制创新密度一般。
- Changing Environments, Grounded Decisions: SADrive, A Real-World Driving Dataset for Scene-Action Association Learning：[来源](https://arxiv.org/abs/2611.35809v1)；全文本核验后暂不入库：偏数据集介绍，因果机制与闭环验证尚浅。
- GeoAlign: Distilling Geometric Priors for Real-Time Robot Manipulation：[来源](https://arxiv.org/abs/2611.35867v1)；全文本核验后暂不入库：相比同主题且做出 CKA 先验隔离审计的 SGMR（2611.35591v1）证据深度偏弱。
- DexHLM: An Egocentric Dexterous Human Loco-Manipulation Dataset for Humanoids with Tactile Prediction：[来源](https://arxiv.org/abs/2611.35954v1)；本轮仅留作摘要线索（未下载全文 PDF），不得冒充全文精读入库，后续按需补充全文。
- Test-Time Self-Play: Scaling without a Verifier：[来源](https://arxiv.org/abs/2611.07367v1)；本轮仅留作摘要线索（未下载全文 PDF），后续结合无验证器测试时扩展再行评估。
- MV-JEPA: Post-Training Video Encoders for Cross-View Understanding：[来源](https://arxiv.org/abs/2611.25172v1)；本轮仅留作摘要线索（未下载全文 PDF），保留关注跨视角 JEPA 后训练动态。
- GazeSplat: Binding Instantaneous Gaze to Persistent Object Instances for Out-of-View Mobile Manipulation：[来源](https://arxiv.org/abs/2611.36051v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续结合超视野记忆工作核验。
- EgoMirror: Generating Multi-View Robot Demonstrations from Egocentric Data：[来源](https://arxiv.org/abs/2611.35934v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续跨视角人转机器人检索核验。
- Synchronize or Reveal: Planning for Ambiguous LiDAR Localization：[来源](https://arxiv.org/abs/2611.35907v1)；本轮仅留作摘要线索（未下载全文 PDF），保留作为部分可观测定位规划线索。
- Aspect-wise Pairwise Tournaments for Test-Time Selection：[来源](https://arxiv.org/abs/2611.08640v1)；本轮仅留作摘要线索（未下载全文 PDF），待后续与 SealedLoop 测试时选择对比。
- FloatGate: Contact-Risk-Aware Visual Updates for Free-Floating Capture in Simulated Spacecraft Cabins：[来源](https://arxiv.org/abs/2611.35521v1)；本轮仅留作摘要线索（未下载全文 PDF），轨道漂浮特化设定待续。
- Bio-Skin-Palm: An Open-Source Multimodal Tactile Sensor for the Palm of Dexterous Robotic Hands：[来源](https://arxiv.org/abs/2611.35402v1)；本轮仅留作摘要线索（未下载全文 PDF），可与 LingBot-Touch 欠覆盖手掌触觉盲区互补。
- Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs：[来源](https://arxiv.org/abs/2611.35551v1)；本轮仅留作摘要线索（未下载全文 PDF），留待后续关注确定性视觉注意导向。
- VideoNPC: Agentic Navigation with Multimodal Memory and Predictive Control for Long-Video Understanding：[来源](https://arxiv.org/abs/2611.35465v1)；本轮仅留作摘要线索（未下载全文 PDF），留待长视频记忆代理交叉参考。
- A 360 Vision Dataset for Two-Wheeler-Centric Autonomous Driving in Mixed Traffic：[来源](https://arxiv.org/abs/2611.35802v1)；本轮仅留作摘要线索（未下载全文 PDF），留作混合交通弱势参与者数据线索。
- Focus and Follow: Action-Guided Patch Allocation with Temporal Priors for Vision-Language-Action Models：[来源](https://arxiv.org/abs/2611.35694v1)；本轮仅留作摘要线索（未下载全文 PDF），留待与 FOCUS / SGMR 注意力锚定路线对照。

## 原始来源未核验通过

