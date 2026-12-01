# 2026-12-02 检索覆盖与研究线索

本轮（2026-12-02，Asia/Shanghai）围绕 scripts/codex_research_profile.json 全部 9 条研究轴（以今日主巡航驾驶、具身机器人、几何与表征、生成与世界动力学为核心并全覆盖动作实时、推理因果、记忆适应、RL数据奖励与评测科学）与 8 个来源族开展多源在线检索与去重。对比 docs/ 及 archive/codex_daily/state.json 后锁定 627 篇未读 arXiv 候选（提交涵盖至 2026-11-30），下载并提取完成 162 篇独立 PDF 全文 .txt；随后按三维反通胀标尺逐篇核验，正式精读并入库 47 篇强证据工作（含 4 篇 priority_reading 8.98–9.22：RoboPSer、RoMA、Success Rates Are Not Model Properties、S-JEPA；其余 43 篇 regular_intake 8.24–8.84；并同步完成待续池 2611.12978v1 TRD 的全文核验入库），其余 32 篇已下载全文但或因真机实验尚未补齐、属长篇学位论文/宏观综述或增益相对有限的候选均留作线索。社交平台 X/Twitter 与小红书严格遵循免登录检索原则，因登录墙与反爬限制无法抓取正文，均如实记录且未绕过。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## 九轴主查询轮询

本轮计划：无。
实际核验：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。


## preprints · searched_with_hits

共扫描 627 篇未读 arXiv 候选并下载提取 162 篇独立 PDF 全文；47 篇入库论文均逐一经过页码级核验。

- 查询：arXiv cs.RO / cs.CV / cs.LG / cs.AI / eess.SY 未读候选同步与全文提取
- 查询：site:arxiv.org/abs/2611 驾驶、机器人、三维重建与世界模型预印本核查
- [来源](https://arxiv.org/abs/2611.41908v1)
- [来源](https://arxiv.org/abs/2611.41797v1)
- [来源](https://arxiv.org/abs/2611.38676v1)
- [来源](https://arxiv.org/abs/2611.39990v1)
- [来源](https://arxiv.org/abs/2611.41524v1)
- [来源](https://arxiv.org/abs/2611.40995v1)

## conferences · searched_with_hits

追踪 NeurIPS 2026、ICRA LeHome/EBiM 夺冠报告及 IEEE RA-L 预印版成果，全部结论回溯原始完整 PDF 文本验证。

- 查询：site:openreview.net OR NeurIPS 2026 OR ICRA LeHome EBiM VLA world model
- 查询：IEEE RA-L 2026 preprint action-chunked VLA proprioceptive correction
- [来源](https://arxiv.org/abs/2611.22880v1)
- [来源](https://arxiv.org/abs/2611.41722v1)
- [来源](https://arxiv.org/abs/2611.40852v1)
- [来源](https://arxiv.org/abs/2611.41225v1)

## official_global · searched_with_hits

命中百度 Apollo、博世中国、宝马集团、英伟达、字节跳动 Seed、地平线、逐际动力与元戎启行等团队报告；Apollo World 与 BoschDreams-7V 因使用专有商用数据未开源权重且项目门户设密码保护，已如实标注。

- 查询：Baidu Apollo World BMW DRIFT BoschDreams NVIDIA SimScale ByteDance TRD
- 查询：Horizon Robotics HoloMotion-2 DeepRoute GenOne LimX Dynamics RAPID
- [来源](https://apollogo.com/apolloworld)
- [来源](https://jiangchaokang.github.io/boschdreams-7v-report)
- [来源](https://arxiv.org/abs/2611.24719v1)
- [来源](https://arxiv.org/abs/2611.41643v1)
- [来源](https://arxiv.org/abs/2611.41502v1)
- [来源](https://arxiv.org/abs/2611.12978v1)

## academic_labs · searched_with_hits

重点核查全球具身智能与自动驾驶核心课题组全文工作，作者及机构署名均对照 PDF 首页与脚注逐一校核，正文未标注机构的均如实留空不臆测。

- 查询：ETH Marco Hutter Berkeley BAIR TUM Daniel Cremers NTU S-Lab NYUAD KAIST
- 查询：Tsinghua Peking University SJTU HKUST SYSU NJU ZJU USC Imperial College
- [来源](https://arxiv.org/abs/2611.41771v1)
- [来源](https://arxiv.org/abs/2611.39194v1)
- [来源](https://arxiv.org/abs/2611.40995v1)
- [来源](https://arxiv.org/abs/2611.41797v1)
- [来源](https://arxiv.org/abs/2611.40505v1)
- [来源](https://arxiv.org/abs/2611.41908v1)

## projects_code · searched_with_hits

逐一核对了正文与首页显式声明的 GitHub 仓库与项目主页 URL，未在沙盒外部离线批量克隆跑脚本。

- 查询：site:github.com OR site:github.io 2611 RoMA RM-CEM GOALPOST Eq.Bot GroundYourSteps TRD
- 查询：robopser.pages.dev GuardLTF DELTA Embodied-VGGT MOSAIC-VLA success-rates-are-not-model-properties
- [来源](https://github.com/vlm-as-policy/RoMA)
- [来源](https://github.com/KohsukeIde/success-rates-are-not-model-properties)
- [来源](https://github.com/HCPLab-SYSU/RM-CEM)
- [来源](https://github.com/HCPLab-SYSU/GOALPOST)
- [来源](https://github.com/Ang-Sheep/Embodied-VGGT)
- [来源](https://github.com/CosmicBulb/mosaic-vla)
- [来源](https://github.com/D-Robotics-AI-Lab/GroundYourSteps)
- [来源](https://github.com/happyw1nd/TRD)

## x_social · searched_no_hits

受 X/Twitter 登录墙与反爬策略限制，仅覆盖搜索引擎公开索引，未登录亦未尝试绕过保护；无公开索引命中不代表社区内无相关讨论。

- 查询：site:x.com ("RoboPSer" OR "RoMA" OR "S-JEPA" OR "T4CT" OR "GOALPOST") 2026
- 查询：site:twitter.com ("Apollo World" OR "Flow4RT" OR "HoloMotion-2" OR "SimScale") 2026

## xiaohongshu · searched_no_hits

受小红书登录与反爬门控约束，仅检索公开网页索引且未绕过限制读取笔记正文或评论区。

- 查询：site:xiaohongshu.com 具身智能 VLA 世界模型 灵巧手 论文 2026
- 查询：site:xiaohongshu.com RoboPSer HoloMotion-2 自动驾驶 2026

## radar_community · searched_with_hits

比赛榜单与社区热点仅用作线索交叉核对，全部性能与故障数值以原始 PDF 实验章节核验为准。

- 查询：AlpaSim E2E Challenge 2026 Technical Report ICRA LeHome EBiM RoboLab-120
- 查询：site:arxiv.org/abs/2611 HuggingFace Papers embodied AI benchmark audit
- [来源](https://arxiv.org/abs/2611.40275v1)
- [来源](https://arxiv.org/abs/2611.40852v1)
- [来源](https://arxiv.org/abs/2611.39445v1)

## 待追溯线索

- Imagination Needs the Right History: World-Action Models versus VLAs for Long-Horizon Dexterous Bimanual Manipulation：[来源](https://arxiv.org/abs/2611.37173v1)；全文本核验后暂留线索：正文标明物理真机关键对照实验（H1–H4）尚未实际跑完，核心真机实证尚不完整。
- Toward Robust, Contact-aware, and Autonomous Humanoid Loco-manipulation：[来源](https://arxiv.org/abs/2611.40646v1)；全文本核验后留作线索：154 页佐治亚理工博士学位论文合集，属既往多篇已发表研究集成，不按当日单篇前沿科研突破重复入库。
- Supervised End-to-End Driving on Public Roads: Data, Reproducible Validation, and Human Supervision：[来源](https://arxiv.org/abs/2611.40178v1)；全文本核验后留作线索：面向公开道路有监督端到端驾驶的立场综述与工程反思，缺少独立受控消融与横向闭环对比。
- LeMémoire: Memory-Conditioned JEPA World Models for Planning in Changing Worlds：[来源](https://arxiv.org/abs/2611.38780v1)；全文本核验后留作拓展线索：内存条件 JEPA 规划思路已由更系统的 S-JEPA 与 T4CT/GOALPOST 等更强基线覆盖。
- iMFPO: Improving Mean Flow Policy Optimization with Drift-Aware Velocity Alignment for Embodied Control：[来源](https://arxiv.org/abs/2611.33922v1)；全文本核验后留作线索：与同批入选的 ASAP（MeanFlow+CBF）及 GYS（非均匀采样）相比侧重局部速度对齐优化，实机迁移幅度相对温和。
- Sparse Autoencoders Reveal Interpretable Egocentric State-Change Features in Frozen V-JEPA Representations：[来源](https://arxiv.org/abs/2611.41299v1)；全文本核验后留作线索：聚焦冻结 V-JEPA 表征稀疏自编码器可解释性特征发现，偏静态分析且下游控制增益未形成强优势。
- MIKASA-Robo-MMM: Evaluating Memory in Mobile Manipulation：[来源](https://arxiv.org/abs/2611.41642v1)；全文本核验后留作线索：偏重移动操作记忆子基准扩展，核心记忆机制对比已完整纳入同日 T4CT 与 ReflexMem（含 MIKASA/RMBench 高难度评测）。
- Coarse Intent, Fine Physics: Returning Latent Forecasts to a Planning Agent：[来源](https://arxiv.org/abs/2611.40988v1)；全文本核验后留作线索：分粗意图与细物理潜预测协同规划，但跨标准大模型操作套件与真机对照覆盖度仍弱于同批入选主线。
- Reading Uncertainty from Frozen World Models for Visual Planning：[来源](https://arxiv.org/abs/2611.41027v1)；全文本核验后留作线索：针对冻结世界模型的不确定性读取机制探索，实证规模相对有限。
- VLA$^3$: Towards Native Spatial Super-Sensing in Vision Language Action Model：[来源](https://arxiv.org/abs/2611.40705v1)；全文本核验后留作线索：探索空间增强 VLA，三维感知与环境缩放主线已优先收录更具突破性的 RoMA 与 Entity3R/JEPA4R。
- Gravis: Embodied-Native Pretraining for Generalizable World Action Models：[来源](https://arxiv.org/abs/2611.40617v1)；全文本核验后留作线索：具身原生 WAM 预训练尝试，本批已优选具备大规模可控设计拆解与强开源证据的 E2EWAM 与 SVA-WAM。
- Harness$^2$: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation：[来源](https://arxiv.org/abs/2611.41846v1)；全文本核验后留作线索：侧重精细操作的智能体外壳设计，同主题更具突破性的全身跨视频/递归进化已优先收录 ATLAS 与 WB-RSI。
- RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments：[来源](https://arxiv.org/abs/2611.31894v2)；全文本核验后留作线索：单示教多本体自演进技能路线已由数据规模化与实机零样本证据更强悍的 SimScale 与 RoMA 优先代表。
- Recursive Self-Models for Efficient and Long-Horizon JEPA Planning：[来源](https://arxiv.org/abs/2611.39342v1)；全文本核验后留作线索：递归自模型辅助 JEPA 长视界规划，对比 S-JEPA 的理论单步突破与 RM-CEM 的系统审计相对局限于特定局部场景。
- Streaming Visual Memory for Generative World-Action Models：[来源](https://arxiv.org/abs/2611.40433v1)；全文本核验后留作线索：生成式 WAM 流式视觉记忆，本批记忆轴优先收录更具因果机理穿透力的 T4CT 与 ReflexMem。
- Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering：[来源](https://arxiv.org/abs/2611.41729v1)；全文本核验后留作线索：聚焦轻量语义导航代码世界模型，与本批核心驾驶闭环及多指灵巧主线相关性次之。
- Robot-to-Robot Transfer of Public VLA Checkpoints: Policy-Specific Failure Modes and Training-Free Corrections：[来源](https://arxiv.org/abs/2611.41730v1)；全文本核验后留作线索：探讨公开 VLA 跨本体免微调修正，同方向优先纳入理论机理更紧致的 Eq.Bot 与 SPINDLE。
- WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation：[来源](https://arxiv.org/abs/2611.41757v1)；全文本核验后留作线索：世界模型连续动作评测基准升级版，本轮评测科学轴优先精选直接抓出榜单与底层基线失效 bug 的四篇高穿透审计。
- Reciprocal World Models: Mutual Refinement of Planning and Imagination：[来源](https://arxiv.org/abs/2611.41827v1)；全文本核验后留作线索：规划与想象互精炼思路清晰，定量与跨真机覆盖规模略逊于 S-JEPA 与 JEPA4R。
- DriveRender: Geometry-Grounded Autoregressive Generative Rendering for Driving Scenes：[来源](https://arxiv.org/abs/2611.40556v1)；全文本核验后留作线索：几何接地驾驶自回归渲染，本轮驾驶生成世界已优先收录 O(1) 提速的 GenOne、Apollo World 与 BoschDreams-7V。
- ReCal-VLA: Sample-Efficient VLA Reinforcement Learning via Replay-Calibrated World-Model Mixing：[来源](https://arxiv.org/abs/2611.41252v1)；全文本核验后留作线索：借助回放校准世界模型加速 VLA RL，本批强化主线已优先收录突破黑盒的 RAPID 与结构化奖赏 RoboFailAtlas。
- Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving：[来源](https://arxiv.org/abs/2611.22691v1)；全文本核验后留作线索：反应式驾驶闭环世界建模补充参考，综合指标覆盖度略逊于同轴入选的 AgentWorld 与 Apollo World。
- Fast Plasticity Recalibrates a Frozen World Model：[来源](https://arxiv.org/abs/2611.39073v1)；全文本核验后留作线索：测试时快可塑性重校准冻结世界模型，同类测试时适应核心洞见已由颠覆性的 GOALPOST 完整审计。
- CARE-Drive: Coupled Alternating Refinement for Ego-trajectories：[来源](https://arxiv.org/abs/2611.15360v2)；全文本核验后留作线索：自车轨迹耦合交替精炼方案，综合跨基准领先幅度相对同批入选 Curious-VLA/DRIFT 较温和。
- GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models：[来源](https://arxiv.org/abs/2611.40897v1)；全文本核验后留作线索：面向驾驶 VLA 的基准构建工作，尚需更多第三方跨体系公开盲测复现巩固。
- Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving：[来源](https://arxiv.org/abs/2611.05072v1)；全文本核验后留作线索：免展开驾驶轨迹评估思路新颖，与 S-JEPA 的通用单步似然框架相通但在驾驶全闭环对照略弱。
- Two Bits per Weight, One Demo per Task: Data-Efficient W2A4 Quantization of VLA Models：[来源](https://arxiv.org/abs/2611.41603v1)；全文本核验后留作线索：极低比特 W2A4 VLA 量化尝试，面向边缘实机芯片端到端时延实测尚不够充沛。
- Interpreting Driving World Models with Spatial Block-Sparse Features：[来源](https://arxiv.org/abs/2611.41523v1)；全文本核验后留作线索：空间块稀疏可解释性分析驾驶世界模型，本批可解释轴已优先纳入最具突破因果干预的 Says Left Reaches Right。
- SimWAM: A Simple World Action Model for End-to-End Autonomous Driving：[来源](https://arxiv.org/abs/2608.07468v5)；全文本核验后留作线索：简洁端到端驾驶 WAM，核心思路在同轴 AgentWorld 与 Curious-VLA 上已有更充分定量实验验证。
- RT$^2$C: Closing the Tactile Feedback Loop in Real-Time Chunking for Dexterous Manipulation：[来源](https://arxiv.org/abs/2611.38170v1)；全文本核验后留作线索：触觉反馈接入实时动作块灵巧操纵，同方向动态闭环优先精选真机达 98% 且跨越 >20min 旋转的 RoboPSer。
- Rosetta Touch: a force-matched tactile dataset across sensors：[来源](https://arxiv.org/abs/2611.41552v1)；全文本核验后留作线索：跨力传感器的力匹配触觉数据集，定位偏底层传感硬件标定，与今日策略及世界模型核心轴联系相对间接。
- SkilledVLA: Integrating Classical Skills into Vision-Language-Action Models：[来源](https://arxiv.org/abs/2611.41634v1)；全文本核验后留作线索：把经典技能并入 VLA 底座，与本批更突出实时异步调度与免微调纠偏的 RA-RT 和 SPINDLE 重合。

## 原始来源未核验通过
