# 2026-12-03 检索覆盖与研究线索

本轮（2026-12-03，Asia/Shanghai）围绕 scripts/codex_research_profile.json 全部 9 条研究轴与 8 类信号源开展多源发现、去重与全文核验。对比 docs/ 及 archive/codex_daily/state.json 后锁定 897 篇去重未读 arXiv 候选（含 HF Daily Papers、三大 Awesome 索引、预印本、会议官网及企业/实验室线索）；共启动 94 篇初筛深读、实际完成下载并提取完整 .txt 文本 89 篇，其余 5 篇因 PDF 拉取超时未完成正文抽取而坦承留作线索。对全部 89 篇已提纯完整 PDF 文本逐篇执行三维反通胀标尺审核，正式精读并入库 79 篇强证据工作——包括 4 篇 priority_reading（8.88–9.00：Beyond Infraction Scores、Perceptive Whole-Body Loco-Manipulation、Freehand、Contact-WAM）与 75 篇 regular_intake（8.16–8.84，全覆驾驶、机器人操作、3D/4D 几何建图、世界动力学与 WAM 效率、实时控制、因果与机理可解释、流式记忆与 Harness、RLVR 与扩散奖励及防作弊评测）；其余 10 篇已完成全文阅读但属 2024 年陈旧待续队列（2403.19332v1）或与核心轴贴合度/实证深度相对有限的论文均列于线索池未勉强充数。社交平台 X/Twitter 与小红书严格遵循免登录检索规则，因登录墙与反爬限制无法读取实时正文或评论细节，已如实标注边界未作绕过。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## 九轴主查询轮询

本轮计划：无。
实际核验：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。


## preprints · searched_with_hits

锁定 897 篇去重未读候选，下载并抽取完整 PDF 全文 .txt 共 89 篇（正式精读入库 79 篇，10 篇已读未达阈值列作线索）；另有 5 篇初筛清单因拉取超限未能取全正文，均已按规则禁止入库并登记至 leads。

- 查询：arXiv cs.RO / cs.CV / cs.LG / cs.AI / eess.SY 截至 2026-12-03 未读增量拉取与去重
- 查询：HF Daily Papers (2026-11-30 至 2026-12-02) 及三大 Awesome 仓储列表交叉比对
- [来源](https://arxiv.org/abs/2611.06453v1)
- [来源](https://arxiv.org/abs/2612.00607v1)
- [来源](https://arxiv.org/abs/2612.02442v1)
- [来源](https://arxiv.org/abs/2612.01086v1)
- [来源](https://arxiv.org/abs/2612.01958v1)
- [来源](https://arxiv.org/abs/2610.00864v1)

## conferences · searched_with_hits

覆盖 NeurIPS 2026（如 NVIDIA VESPER）及 IEEE TCST / 顶会预印版（Coherent GP MPPI、NegWAM 等），所有结论严格按 PDF 原文表格核算。

- 查询：NeurIPS 2026 embodied VLM safety danger anticipation VESPER
- 查询：IEEE TCST / IEEE RA-L 2026 preprints off-road GP MPPI CBF dynamic SLAM
- [来源](https://arxiv.org/abs/2612.00917v1)
- [来源](https://arxiv.org/abs/2612.02311v1)
- [来源](https://arxiv.org/abs/2612.01853v1)
- [来源](https://arxiv.org/abs/2611.08111v1)

## official_global · searched_with_hits

命中小米汽车、英伟达、微软亚洲研究院、字节 Seed、阿里巴巴高德、地平线、引望、智元创新、美团、银河通用及 Physical Intelligence 等研究机构工作，闭源数据与未发布权重边界均在笔记中明示。

- 查询：Xiaomi Auto World Model 2.0 NVIDIA FoundationFlow VESPER ByteDance Seed VaRL
- 查询：Microsoft Research Freehand Horizon Robotics DriveEL Alibaba AMAP DriveStreamBench AGIBOT ReViSE Meituan DexIC
- [来源](https://arxiv.org/abs/2611.01677v1)
- [来源](https://arxiv.org/abs/2612.02196v1)
- [来源](https://arxiv.org/abs/2612.00917v1)
- [来源](https://arxiv.org/abs/2612.02442v1)
- [来源](https://arxiv.org/abs/2612.01252v1)
- [来源](https://arxiv.org/abs/2611.40972v1)
- [来源](https://arxiv.org/abs/2612.01887v1)

## academic_labs · searched_with_hits

所有作者所属机构均严格取自 PDF 首页及页脚邮箱/单位标注，未强行配对或补充正文未记载内容。

- 查询：ETH Zurich ASL Marco Hutter ANYbotics Google MPI-INF Princeton Berkeley Sergey Levine Stanford
- 查询：Tsinghua Peking University SJTU Fudan ZJU HKUST NUS KAIST TUM Kyoto Univ
- [来源](https://arxiv.org/abs/2612.00607v1)
- [来源](https://arxiv.org/abs/2612.01958v1)
- [来源](https://arxiv.org/abs/2606.11087v2)
- [来源](https://arxiv.org/abs/2612.00657v1)
- [来源](https://arxiv.org/abs/2610.11064v2)
- [来源](https://arxiv.org/abs/2611.41862v1)

## projects_code · searched_with_hits

仓库及项目主页链接全部经全文文本显式正则匹配确认，未做沙盒外第三方仓库自动执行。

- 查询：site:github.com OR site:github.io 2612 FreeHand K-MF TALA Sampler-Replay Kairos32 DriveStreamBench RETAIN
- 查询：LATCH-VLA CUEVLA AuditMap RoboEscape LeanWAM EvoGauss NegWAM LCEM Spikefuser ROAT
- [来源](https://github.com/microsoft/FreeHand)
- [来源](https://github.com/IntelChina-AI/K-MF)
- [来源](https://github.com/ddshif/TALA)
- [来源](https://github.com/chandar-lab/Sampler-Replay)
- [来源](https://github.com/kairos-agi)
- [来源](https://github.com/AMAP-ML/DriveStreamBench)
- [来源](https://github.com/FudanCVL/roboescape)
- [来源](https://github.com/Lexie-YU/LeanWAM)
- [来源](https://github.com/weixingW/AuditMap)
- [来源](https://github.com/chelseaalex/CUEVLA)
- [来源](https://github.com/chelseaalex/LATCH-VLA)
- [来源](https://github.com/SparshRastogi/RETAIN)
- [来源](https://github.com/Zizizi-hao/NegWAM)

## x_social · searched_no_hits

受 X/Twitter 登录墙与反爬拦截约束，仅经公共网页搜索引擎检索公开索引页，未能登录读取动态推文及评论线程；不代表社区缺少即时讨论。

- 查询：site:x.com ("Freehand" OR "Contact-WAM" OR "RegiSteer" OR "Xiaomi Auto World Model") 2026
- 查询：site:twitter.com ("Beyond Infraction Scores" OR "Sampler Replay" OR "K-MF") 2026

## xiaohongshu · searched_no_hits

受小红书登录验证及强反爬规则阻断，严守规则不绕过反爬验证，仅依赖公共搜索引擎快照未获取正文细节，已列明覆盖局限。

- 查询：site:xiaohongshu.com 具身智能 小米汽车世界模型 2.0 灵巧手 论文 2026
- 查询：site:xiaohongshu.com Freehand Harness VLA 世界动作模型 2026

## radar_community · searched_with_hits

HuggingFace 社区榜单与三大 Awesome 列表作为高热线索发现锚点，全部入选工作一律回溯原始完整 PDF 并验证指标后方可入库。

- 查询：HuggingFace Daily Papers 2026-11-30 2026-12-01 2026-12-02 robotics driving world models
- 查询：awesome-vla-for-ad Awesome-World-Action-Models awesome-agentic-robotics GitHub radar
- [来源](https://arxiv.org/abs/2611.40556v2)
- [来源](https://arxiv.org/abs/2612.02442v1)
- [来源](https://arxiv.org/abs/2610.39278v3)
- [来源](https://arxiv.org/abs/2610.00864v1)

## 待追溯线索

- WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation：[来源](https://arxiv.org/abs/2611.41757v1)；初筛高价值候选，但本轮 PDF 并行拉取在完成 89/94 篇后于该批次中超时中断，未取得完整正文，严禁仅凭摘要入库，留作下轮优先全文核验线索。
- LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation：[来源](https://arxiv.org/abs/2612.01678v1)；人形全身移动操作基准线索，PDF 未完成抽取（89/94 中断），暂不入库留待次日全文下载精读。
- Order Sensitivity in Multiview Diffusion Models for Set-Novel View Synthesis：[来源](https://arxiv.org/abs/2612.00484v1)；多视角扩散视角次序敏感性研究线索，PDF 抽取未落盘完成，暂留待续线索。
- From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents：[来源](https://arxiv.org/abs/2612.01715v1)；LLM 智能体技能采用审计研究线索，PDF 拉取未完成提取，暂留待续线索。
- Taught Alike, Graded Alike: Why Better Models Make the Same Mistakes：[来源](https://arxiv.org/abs/2612.02380v1)；模型同质错误审计评测研究线索，PDF 拉取未完成提取，留待次日补抽全文核验。
- Learning a Formally Verified Control Barrier Function in Stochastic Environment：[来源](https://arxiv.org/abs/2403.19332v1)；全文本核验确认属 2024 年 3 月历史陈旧待续条目（非本轮 2026-12-03 新发预印本窗口），已从今日正式入库清单剔除。
- Youtu-VL 2.0: Unlocking Native Multimodal Intelligence with Modality-Aware Capacity, Routing, and Memory：[来源](https://arxiv.org/abs/2611.40926v1)；全文本核验后留作通用参考线索：重在通用图文多模态大底座汇报，缺乏面向闭环自动驾驶或具身力控/几何的专门机理实证。
- PoolBot: A Humanoid Robot for Playing Complete Racks of Pool：[来源](https://arxiv.org/abs/2612.01696v1)；全文本核验后留作垂直应用线索：聚焦人形机器人台球清台单向工程演示，跨任务算法外推通用性较有限。
- Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models：[来源](https://arxiv.org/abs/2612.00480v1)；全文本核验后留作跨领域线索：针对金融数学推理小模型的自滚停步微调（SeDER），与自动驾驶及具身核心研究轴贴合度相对较弱。
- Oracle Heterogeneity Is Not Contextual Learnability: A Pre-Action Authorization Gate for Small-Data Clinical Policies：[来源](https://arxiv.org/abs/2612.00931v1)；全文本核验后留作方法论跨界参考：样本外预授权门控理论颇具启发，但实证仅围绕 ICU 临床医疗数据集（MIMIC-IV），距具身/驾驶场景较远。
- Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L)：[来源](https://arxiv.org/abs/2612.00249v1)；全文本核验后留作补充线索：将 HJ 可达避障约束嵌入 SAC 的增量尝试，仅限轻量仿真而实验规模相对有限。
- Bounded Reflexes Below the Policy: Robust Grasping with Less Motor Heat：[来源](https://arxiv.org/abs/2612.00981v1)；全文本核验后留作硬件线索：面向单抓手降电机发热的反射限幅器，系统通用性与实机任务宽度弱于同日入选的 RT^2C 与 TMA。
- Beyond the Average Velocity: Temporal Moments and a Legendre View of MeanFlow：[来源](https://arxiv.org/abs/2612.02347v1)；全文本核验后留作线索：侧重通用图像数据集（CIFAR/ImageNet）的 MeanFlow 勒让德展开理论变体，具身侧 1-NFE 实证已有更完整的 K-MF (2610.00864v1) 覆盖。
- GSWAM: A Unified Gaussian World Action Model for Robotic Manipulation：[来源](https://arxiv.org/abs/2612.01342v1)；全文本核验后留作线索：高斯世界动作模型初步探索，规模化泛化与对比幅度弱于同批入选的 Contact-WAM、BiWAM 与 EvoGauss。
- World Models on Segmentation Features enable Mask-Guided Planning：[来源](https://arxiv.org/abs/2612.01651v1)；全文本核验后留作线索：依托分割特征做规划的概念验证，验证集止步于经典轻量控制环境（DMControl / MetaWorld）。

## 原始来源未核验通过

