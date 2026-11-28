# 2026-11-29 检索覆盖与研究线索

本轮覆盖了全部 8 个来源族，并对社区索引线索进行了原始材料回溯。给定窗口为 2026-11-27 14:40 UTC 至 2026-11-28 16:36 UTC；公开索引中未发现该窗口内新提交且符合准入标准的原始论文。最有价值的新近批次集中在 11 月 25 日，可能与 arXiv 周末发布节奏有关。排除用户已读的 Failure-Driven Data Flywheel 与 Cairn 后，筛出 5 项独立工作：M²AdaptVLA 直接补足视觉—力觉记忆和在线接触适应盲区；DTU-Bench 与 Wormhole 从评测和恢复机制两侧揭示 VLA 中途改指令失效；Recoverability Policy Editing 提供自动驾驶闭环安全的可恢复集与选择性策略编辑；VivaWorld 探索显式组合式 3D 先验如何提高长视频世界模型的几何一致性。所有候选均打开了 arXiv 原始摘要页；其中 DTU-Bench、Wormhole、Recoverability Policy Editing 的 PDF 正文也成功打开，VivaWorld 另核验了 NVIDIA 官方项目页。M²AdaptVLA 的项目页和大体积 PDF受工具访问限制，因此其细节仅按 arXiv 原始页面核验，不声称核验源码或全部正文。X/Twitter 与小红书只完成公开搜索索引覆盖：未得到可回溯的新线索，不能推断平台内没有相关内容。

跨域基础方法补充：本轮实际在线检索覆盖了五类独立机制：结构代理/生成评测、潜空间世界模型、通用RL与奖励审计、长时Agent训练与记忆、可读世界模型上的程序化策略搜索，并额外反查触觉、全身控制、部署接口、形式安全和小样本效率。最终保留7项未出现在种子或第一轮候选中的工作。最强的跨域启发包括：VIBES用奖励—动力学充分性取代像素重建；CARE-WM同时处理自回归分布偏移和潜空间代价失真；反事实数据库奖励给出了罕见的负结果与三种子审计；CARE-OPD以学生诱导历史和下游执行证据定位长时轨迹中的关键决策；TASK Memory揭示“检索正确但使用错误”的接口故障；ProxyGenBench把结构保持、缺失补全和条件绑定拆成互相冲突的指标；可读世界模型工作则提供了“显式模型+程序搜索可能比任务专用RL更省交互”的可检验反命题。时间窗需谨慎解释：这些论文的arXiv原始提交时间均为2026-11-25，但进入本轮发现索引/每日页面的时间为11月27日，落在给定发现窗内；因此它们不能表述为11月27–28日新提交。触觉/力反馈、真实观测年龄与队列积压、反应式交通、形式化安全屏障在该窗口内没有找到足够强且可核验的新正文。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## preprints · searched_with_hits

目标窗口内未检出满足准入的原始新提交；候选集中在 2026-11-25。Hugging Face 的自动摘要只用于发现，结论均回溯到 arXiv。

- 查询：site:arxiv.org/abs/2611 (robot OR driving OR embodied OR VLA) submitted 27 November 2026
- 查询：site:arxiv.org/abs/2611 "test-time" robot policy November 2026
- 查询：site:arxiv.org/abs/2611 tactile humanoid whole-body VLA November 2026
- 查询：site:arxiv.org/abs/2611 autonomous driving closed-loop safety November 2026
- 查询：site:arxiv.org/abs/2611 (robot OR driving OR embodied OR VLA) submitted 27 November 2026 ...
- 查询：site:arxiv.org/abs/2611.34 robotics "Nov 27, 2026"
- 查询：site:arxiv.org/abs/2611.35 robot embodied driving November 27 2026
- 查询：site:arxiv.org/abs/2611.34 video world model 3D geometry November 2026
- 查询：site:arxiv.org/abs/2611.34 reinforcement learning agent memory November 2026
- 查询：site:arxiv.org/abs/2611.34 robotics "Nov 27, 2026" ...
- 查询：site:huggingface.co/papers 2611 robotics embodied November 2026
- 查询：site:arxiv.org "HumanScale" "Egocentric Human Video"
- 查询：site:arxiv.org/abs/2611.35 "Fri, 27 Nov 2026" robot
- 查询：site:arxiv.org/abs/2611.35 "Thu, 26 Nov 2026" embodied
- 查询：site:arxiv.org/abs/2611.35 "Submitted" "robot" "2026"
- 查询：site:arxiv.org/abs/2611.35 "autonomous driving"
- 查询：site:arxiv.org/abs/2611.35 "Fri, 27 Nov 2026" robot ...
- 查询：site:arxiv.org/abs/2611 "Submitted" "27 Nov 2026" self-supervised 3D representation
- 查询：site:arxiv.org/abs/2611 "Submitted" "28 Nov 2026" flow matching consistency generative
- 查询：site:arxiv.org/abs/2611 "Submitted" "27 Nov 2026" reinforcement learning reward model ablation
- 查询：site:arxiv.org/abs/2611 "Submitted" "28 Nov 2026" test-time adaptation memory agent search
- 查询：site:arxiv.org/abs/2611 "Submitted" "27 Nov 2026" self-supervised 3D representation ...
- 查询：site:arxiv.org/abs/2611 tactile force feedback asynchronous fusion November 2026
- 查询：site:arxiv.org/abs/2611 whole-body control humanoid contact November 2026
- 查询：site:arxiv.org/abs/2611 sensor desynchronization actuator delay deployment failure November 2026
- 查询：site:arxiv.org/abs/2611 control barrier formal safety few-shot data efficiency November 2026
- 查询：site:arxiv.org/abs/2611 tactile force feedback asynchronous fusion November 2026 ...
- [来源](https://arxiv.org/abs/2611.34560)
- [来源](https://arxiv.org/abs/2611.34538)
- [来源](https://arxiv.org/abs/2611.34280)
- [来源](https://arxiv.org/abs/2611.34403)
- [来源](https://arxiv.org/abs/2611.33591)
- [来源](https://huggingface.co/papers/2611.31201)

## conferences · searched_with_hits

检索到 ICLR 2026 与 CoRL 2026 材料，但大多是种子列表已覆盖或早于本轮窗口，没有新增为候选。会议站点搜索结果并非完整会议录枚举。

- 查询：site:openreview.net robot learning November 2026 VLA world model
- 查询：site:openreview.net robot learning November 2026 VLA world model ...
- [来源](https://openreview.net/pdf?id=qE2FyvRvuF)
- [来源](https://research.nvidia.com/labs/gear/publications/)

## official_global · searched_with_hits

Gemini Robotics 2.5、Wayve GRADER 与 GROOT 2 均实际找到，但发布时间早于窗口，且后者已在种子兴趣中；未用机构自报数字替代论文级独立证据。

- 查询：site:research.nvidia.com November 2026 robotics world model VivaWorld
- 查询：site:deepmind.google OR site:research.google OR site:ai.meta.com OR site:research.nvidia.com robotics November 2026 world model
- 查询：site:waymo.com OR site:wayve.ai autonomous driving research November 2026
- 查询：site:deepmind.google OR site:research.google OR site:ai.meta.com OR site:research.nvidia.com robotics November 2026 world model ...
- [来源](https://research.nvidia.com/labs/sil/projects/vivaworld/)
- [来源](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)
- [来源](https://wayve.ai/thinking/validating-the-ai-driver/)
- [来源](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)

## official_china_academia · searched_with_hits

检索到清华 AIR 自进化技术体系、PhaseLoRA、类脑触觉和 BAAI 具身安全页面，但未发现目标窗口内可独立核验且优于本轮候选的新论文。部分页面属于机构自报，应与论文和代码分开看待。

- 查询：site:baai.ac.cn OR site:tsinghua.edu.cn OR site:pku.edu.cn 具身智能 2026 11 论文 VLA
- 查询：site:qwen.ai OR site:seed.bytedance.com OR site:research.xiaomi.com robotics VLA November 2026
- [来源](https://air.tsinghua.edu.cn/info/1007/2566.htm)
- [来源](https://www.bnrist.tsinghua.edu.cn/info/1108/4472.htm)
- [来源](https://www.cs.tsinghua.edu.cn/info/1088/7226.htm)
- [来源](https://flagsafe.baai.ac.cn/research/embodied-safety)

## projects_code · searched_with_hits

GitHub 日更索引用于发现后已回溯 arXiv。VivaWorld 官方页明确标注 Code Soon；DTU-Bench PDF写明代码将发布。DTU-Bench 与 M²AdaptVLA 项目页均无法由工具直接访问，故不声称核验代码、模型或数据。

- 查询：site:github.com 2611 robot VLA November 2026
- 查询：site:huggingface.co/papers 2611 robotics embodied November 2026
- [来源](https://github.com/Vincentqyw/cv-arxiv-daily/blob/main/README.md)
- [来源](https://github.com/robosu12/daily_paper_update)
- [来源](https://research.nvidia.com/labs/sil/projects/vivaworld/)
- [来源](https://dtu-bench.github.io/)
- [来源](https://tlf-tlf.github.io/M2AdaptVLA/)

## x_social · searched_no_hits

仅覆盖无需登录的搜索引擎公开索引；没有得到可打开并回溯的新帖子。X 正文、搜索时间线和登录后内容不可见，因此无结果不表示平台内没有相关发布。

- 查询：site:x.com "HumanScale" "Egocentric Human Video" robotics
- 查询：site:x.com ("M2AdaptVLA" OR "DTU-Bench" OR "instruction black hole")
- 查询：site:twitter.com ("M2AdaptVLA" OR "DTU-Bench" OR "Recoverability policy editing")
- 查询：site:x.com ("M2AdaptVLA" OR "DTU-Bench" OR "instruction black hole") ...

## xiaohongshu · searched_no_hits

仅搜索公开网页索引，未检出可打开的相关帖子；未登录，也未绕过反爬或访问限制。公开索引覆盖很有限，不能推断平台无相关讨论。

- 查询：site:xiaohongshu.com 具身智能 VLA 论文 2026 11 27
- 查询：site:xiaohongshu.com (VLA OR 具身智能) (论文 OR 机器人) 2026

## radar_community · searched_with_hits

社区材料用于发现隐式推理、闭环纠错、因果学习、世界模型 RL 和触觉数据等争议与盲区，没有把其宣传性数字作为主要实验依据。本轮定向追踪的新候选最终均以 arXiv、PDF或官方项目页核验。

- 查询：site:zhihu.com OR site:mp.weixin.qq.com 具身智能 VLA 新论文 2026 11
- 查询：site:arxiv.org/abs/2611 "Submitted" "27 Nov 2026" reinforcement learning reward model ablation
- [来源](https://www.zhihu.com/tardis/bd/art/2025646749507690738)
- [来源](https://zhuanlan.zhihu.com/p/2078102954322745296)
- [来源](https://zhuanlan.zhihu.com/p/2021229787755095564)
- [来源](https://zhuanlan.zhihu.com/p/2037207813013906431)

## 待追溯线索


## 原始来源未核验通过

