# 2026-12-05 检索覆盖与研究线索

2026-12-05 围绕自动驾驶与具身机器人主轴对全部 9 条研究轴及 8 条信源通道展开多源检索与全文核验：从 696 条未见 arXiv 预印本、150 条 HF Daily 精选及 6 份 Awesome 追踪清单完成去重初筛，下载并提取 99 篇完整 PDF 原文 .txt 进行全文本校验，按三维非通胀标尺从严入选并完成 45 篇全文精读（最高分 8.8，前 4 篇入选重点精读区，0 篇高于 9.0）。对 X/Twitter、小红书及知乎/微信等存在登录墙或反爬限制的平台均按公开可索引内容诚实记录覆盖边界，不作未实测覆盖声明。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## 九轴主查询轮询

本轮计划：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。
实际核验：driving, robotics, representation_geometry, generative_dynamics, action_realtime, reasoning_causality, memory_adaptation_agents, rl_data_rewards, evaluation_science。

- **driving**：end-to-end autonomous driving VLA WAM closed-loop NAVSIM GeoSplit；autonomous driving token compression speculative decoding looped transformer（此前连续 0 天未分配）
- **robotics**：embodied robotics VLA tactile world action model cross-embodiment humanoid；dexterous manipulation force-aware whole-body control unified hand（此前连续 0 天未分配）
- **representation_geometry**：3D geometric transformer VGGT sub-patch radar-camera world generation；decoupled vision-language pretraining spatial what where 3D occupancy uncertainty（此前连续 0 天未分配）
- **generative_dynamics**：latent JEPA world action model decoding acceleration data-free distillation；long-horizon 3D consistent video world model interactive diffusion（此前连续 0 天未分配）
- **action_realtime**：real-time action chunking flow matching speculative draft W2A4 quantization；0-NFE flow reuse streaming humanoid relay control sub-second policy（此前连续 0 天未分配）
- **reasoning_causality**：coarse-to-refine driving CoT adaptive VLA reasoning distillation Hopfield guidance；active perception passive VLM zero-training stochastic neural CBF verification（此前连续 0 天未分配）
- **memory_adaptation_agents**：long-horizon embodied memory VLA sparse keyframe multiscale latent transition；continual skill learning test-time tactile verification robot-use agent harness（此前连续 0 天未分配）
- **rl_data_rewards**：real-world RL VLA distributional critic turn-level RL dual-system GRPO；agentic data curation test-time hill climbing Flow-GRPO static QA transfer（此前连续 0 天未分配）
- **evaluation_science**：NAVSIM geographical split place memorization LTLf safety benchmark ManiGuard；1-hour world model benchmark WBench-Long VLM-to-VLA causal probing WAIT failure（此前连续 0 天未分配）

## preprints · full_coverage

聚焦 cs.RO / cs.CV / cs.AI / cs.LG / eess.SY 近期未入库预印本；最终入选 45 篇全部完成 PDF 原文下载与 .txt 提取验证。

- 查询：arXiv API cs.RO cs.CV cs.AI recent submissions deduplicated against docs/
- 查询：HuggingFace Daily Papers 150-item feed cross-check
- [来源](https://arxiv.org/abs/2611.28177v2)
- [来源](https://arxiv.org/abs/2612.05381v1)
- [来源](https://arxiv.org/abs/2612.05187v1)
- [来源](https://arxiv.org/abs/2612.05294v1)

## conferences · partial_public_index

通过公开预印本元数据及论文首页录用标记检索近期顶会/研讨会关联工作，未对尚未公开开放获取的闭源会议库做未授权抓取。

- 查询：CVPR ICCV CoRL RSS ICRA ICLR NeurIPS 2026 camera-ready arxiv links
- 查询：Workshop benchmarks GeoSplit NAVSIM ManiGuard VLM-VLA-Bench
- [来源](https://arxiv.org/abs/2608.17386v1)
- [来源](https://arxiv.org/abs/2612.05699v1)

## official_global · public_pages_verified

仅采信提供技术报告或可验证项目主页的企业与机构研究发布（NVIDIA、Toyota TRI/Woven、ByteDance Seed、BAAI、XPENG Robotics、RobotEra、OMRON SINIC X、Horizon Robotics）。

- 查询：NVIDIA Cosmos AnyFlow VivaWorld CASC research publications
- 查询：ByteDance Seed GR-RL XPENG EviPilot RobotEra Fast-RUA Toyota CLoSe-WAM
- [来源](https://nvlabs.github.io/AnyFlow/2.0)
- [来源](https://seed.bytedance.com/gr_rl)
- [来源](https://xpeng-robotics.github.io/EviPilot)
- [来源](https://willsharpless.github.io/casc-site/)

## academic_labs · full_verification

覆盖 KIT/FZI、USC、HIT、SEU、THU、PKU、HKU、NTU、UC Berkeley、ETH Zürich、POSTECH、Yale、UIUC 等课题组公开主页与预印本，均回溯至原始 PDF。

- 查询：UC Berkeley Agentic Data Curation INSYNC ETH adaptive VLA reasoning
- 查询：Yale WAIT UIUC WDDQ POSTECH active perception HKU SdLIP
- [来源](https://almoonysl.github.io/projects/sdlip)
- [来源](https://adaptive-vla-reasoning.github.io)
- [来源](https://leesangoh.github.io/rethinking-active-perception)
- [来源](http://plan-lab.github.io/wddq)

## projects_code · verified_urls

逐一核对项目主页与 GitHub 开源仓库链接可访问性，区分 open_code（含公开代码）与 project_page（仅项目展示页），未将无公开源码的项目虚标为开源。

- 查询：github.com geosplit-navsim Trailblazer-AD PVGT TwoBitsOneDemo PSM Fast-RUA ManiGuard
- 查询：Awesome-VLA Awesome-World-Models Awesome-Embodied-AI 6 lists cross-check
- [来源](https://github.com/w-poh/geosplit-navsim)
- [来源](https://github.com/DanileHaibo/Trailblazer-AD)
- [来源](https://github.com/Qiuxu00/TwoBitsOneDemo)
- [来源](https://github.com/NU-IDEAS-Lab/ManiGuard)

## x_social · restricted_login_wall

受限于 X/Twitter 登录校验与反爬隔离，未直接抓取引流贴文流；仅借助公开搜索引擎摘要及 HuggingFace Daily Papers 转发线索回溯核验至原始 arXiv 与项目主页，未将社交平台列入直接已全面覆盖信源。

- 查询：site:x.com VLA world action model embodied AI arxiv.org/abs/2612
- 查询：HF Daily Papers & author release threads traced back to arxiv PDF
- [来源](https://arxiv.org/abs/2612.04922v1)
- [来源](https://arxiv.org/abs/2612.05210v1)

## xiaohongshu · restricted_anti_crawl

小红书存在登录弹窗与高频反爬验证门禁，严格遵守规则未作反爬绕过；未能从平台直接抽取笔记全文，仅作为社区趋势线索补充参考，不声称已完成平台遍历。

- 查询：公开网页索引检索 具身智能 世界动作模型 自动驾驶 VLA 论文解读
- [来源](https://arxiv.org/abs/2612.06133v1)
- [来源](https://arxiv.org/abs/2612.03426v1)

## radar_community · partial_public_radar

覆盖 HuggingFace Daily Papers、Semantic Scholar / GitHub 社区雷达与 6 份 Awesome 追踪列表；知乎及微信公众号存在登录跳转限制，未对受限页面强行爬取。

- 查询：HuggingFace Daily Papers 150 entries deduplication
- 查询：Awesome-Embodied-VLA Awesome-World-Model radar screening
- [来源](https://huggingface.co/VLM-VLA/VLM-VLA)
- [来源](https://github.com/YijingGuo-June/PVGT)

## 待追溯线索

- StreamOcc: Streaming Occupancy World Models for Autonomous Driving：[来源](https://arxiv.org/abs/2612.05243v1)；已下载核验全文，围绕流式 3D 占用世界模型提出时序优化方案，综合评分接近入围线，保留为后续流式驾驶占用专题横向对比线索。
- TALDE: Temporally Aligned Latent Dynamics Estimation：[来源](https://arxiv.org/abs/2612.04871v1)；已检查全文，探讨潜在动力学时间对齐估计，与本轮入选的 MinSu-WAM 与 Latent-WAM++ 专题高度重合，暂留作对照参考。
- RCVLA: Recurrent Control Vision-Language-Action Models：[来源](https://arxiv.org/abs/2609.32681v1)；已提取全文 .txt，研究循环控制 VLA 结构设计，本轮优先收纳了 LoopDrive 与 PSM/S²Mem 等实验更完备的工作，保留跟踪其后续跨真机消融。
- DiffusionPOND: Policy Optimization via Noise-Space Diffusion：[来源](https://arxiv.org/abs/2612.03900v1)；已检查全文，探索噪声空间扩散策略优化，与已入选的 GR-RL 潜空间转向强化和 TTPO Flow-GRPO 主题相近，暂作备选对照。
- Agentic Geometric Perception via Tool-Augmented Spatial Reasoning：[来源](https://arxiv.org/abs/2612.06322v1)；已核验全文，分析工具增强几何感知代理，本轮已有 Fast-RUA、EviPilot 与 Rethinking Active Perception 三篇更具代表性实测，保留后续追踪开源代码。
- Scaling Laws of LeVJEPA World Representations：[来源](https://arxiv.org/abs/2612.06223v1)；已检查全文，围绕 JEPA 表征扩展规律展开分析，但与物理闭环驾控决策直接接口尚浅，保留待后续结合 ActWorld-JEPA 跟进。
- EmbodiEvo: Evolutionary Co-Design for Embodied Policies：[来源](https://arxiv.org/abs/2612.03276v1)；已核验全文，涉及具身协同演化框架，留作后续与 Agentic Data Curation 路线对比追踪。
- Distributed alpha-beta-CROWN for Large-Scale Neural Verification：[来源](https://arxiv.org/abs/2612.06067v1)；已检查全文，针对大规模神经网络分枝定界分布式加速提供优异底层求证器工程，但当前主要服务于静态感知分类而非直接物理闭环屏障合成，暂记为安全验证底层线索。
- Flow Matching for Non-Gaussian Stochastic Nonlinear Filtering (1204 遗留线索闭环)：[来源](https://arxiv.org/abs/2611.26407v1)；对 20261204 遗留线索完成下载及全文核验，确认其核心贡献属于纯随机数值滤波数学理论推导（非高斯条件滤波），尚未涉及机器人或自动驾驶感知规划接口，予以稳妥结案归档。
- SedimentKV: Token-Aware Key-Value Compression for Long-Context Agents：[来源](https://arxiv.org/abs/2612.04959v1)；已检查全文，通用长上下文 KV 压缩思路与 DriveZip、MemE-WAM 有一定借鉴性，但缺少具身与驾驶场景基准测试，保留为跨领域备忘线索。
- DexTacHIL-RL: Dexterous Tactile Human-in-the-Loop Reinforcement Learning：[来源](https://arxiv.org/abs/2612.05756v1)；已核验全文，面向触觉人为干预灵巧手 RL，本轮在触觉与 RL 方向优先精读了证据链更充分的 SeeingTouch、TACMI 与 GR-RL，保留跟踪后续公开基准。
- STLoD-GS: Spatio-Temporal LoD 3D Gaussian Splatting for Dynamic Scenes：[来源](https://arxiv.org/abs/2612.03230v1)；已检查全文，面向动态三维高斯层次渲染加速，保留作为后续闭环 3DGS 神经仿真渲染后端参考（排除无关地球科学条目 2611.17111v1）。

## 原始来源未核验通过

