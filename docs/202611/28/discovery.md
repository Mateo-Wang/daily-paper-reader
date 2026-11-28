# 2026-11-28 检索覆盖与研究线索

在 2026-11-18 至 2026-11-28 时间窗内核验并筛选出 10 项独立工作。最强的新趋势是：把适应与执行纠偏放在冻结策略之外（RoboAda、PGX、X-Harness）；把视频先验中的动力学压缩成动作相关表示（Dianjing、Native LAM）；用时间、反射和动态物理属性构造更难伪装的诊断评测（RoboClock、RoboDojo-Mirror、PhyDEX）；以及针对驾驶策略本身进行数据估值或多目标结构压缩（PAD、MoOP）。针对社交线索进行了原始材料回溯；X 与小红书的公开搜索索引覆盖有限，未用社交帖子支撑实验结论。

跨域基础方法补充：在 2026-11-14 至 2026-11-28 时间窗内，独立探索了生成建模/流匹配、通用奖励学习、Agent 推理与搜索、三维/自监督表征、长时记忆/测试时适应五类相邻问题。最终保留 3 篇未出现在种子或第一轮结果中的工作：一篇揭示非高斯源分布对流匹配采样效率的影响，一篇处理奖励微调中的模式坍缩，一篇提出随能力边界共同扩展任务与证据空间的 Agent 自改进闭环。它们分别可转化为动作先验设计、生成策略多样性保持、失败数据课程与可达性审计实验。同期三维/自监督表征和长时记忆/TTA 查询未找到同时满足时间窗、独立性、原文可核验性与具体迁移价值的新工作，因此未凑数纳入。

跨域基础方法补充：本轮实际执行了四组在线检索，覆盖生成建模/流蒸馏、三维自监督表征、奖励学习负结果、测试时适应，以及触觉/力反馈、全身控制、部署接口故障、形式化安全和小样本效率等盲区。最终保留7项互不重复的工作：其中Tacinf处于给定窗口内；OCLO虽首发早于窗口，但在窗口前夕更新且补足全身柔顺控制；TRD是时间窗附近的独立生成方法；其余4项是为结构性盲区补入的直接祖先或审计基准。没有把“缺少物理实验”作为跨域方法的排除条件，而是为每项给出具体同构机制与可检验迁移实验。检索还主动寻找了负结果与严格消融：TRD明确报告速度—多样性权衡；OCLO有去除柔顺训练后的失衡反例；Bench2Drive-Robust直接注入部署故障；Causal Confusion展示奖励预测误差很低但策略优化仍会失败。未发现足够可信且不与第一轮重复的窗口内Agent搜索/长时记忆论文，因此没有凑数。

社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。

## preprints · searched_with_hits

搜索引擎并非 arXiv 全量 API；通过多轮标题、主题、日期和关联项目查询扩大覆盖，但不能声称穷尽时间窗内全部预印本。

- 查询：site:arxiv.org/abs/2611 robot VLA autonomous driving world model November 2026
- 查询：site:arxiv.org/abs/2611 embodied AI robotics action world model 2026
- 查询：site:arxiv.org/abs/2611 robot VLA autonomous driving world model November 2026 ...
- 查询：site:arxiv.org/abs/2611 "Submitted" "25 Nov 2026" robot
- 查询：site:arxiv.org/abs/2611 "24 Nov 2026" VLA robotics
- 查询：site:arxiv.org/abs/2611 "23 Nov 2026" autonomous driving embodied
- 查询：site:arxiv.org/abs/2611 "19 Nov 2026" robotics agent world model
- 查询：site:arxiv.org/abs/2611 "Submitted" "25 Nov 2026" robot ...
- 查询：site:arxiv.org/abs/2611 autonomous driving "Nov" "2026" trajectory planning closed-loop
- 查询：site:arxiv.org/abs/2611 3D geometry spatial intelligence "2026" robot
- 查询：site:arxiv.org/abs/2611 video generation action conditioned world model robotics
- 查询：site:arxiv.org/abs/2611 reinforcement learning diffusion policy robot November 2026
- 查询：site:arxiv.org/abs/2611 autonomous driving "Nov" "2026" trajectory planning closed-loop ...
- 查询：site:arxiv.org/abs/2611 "causal" robot policy November 2026
- 查询：site:arxiv.org/abs/2611 "memory" VLA robot November 2026
- 查询：site:arxiv.org/abs/2611 autonomous driving closed-loop planning "Nov 2"
- 查询：site:arxiv.org/abs/2611 "autonomous driving VLAs" pruning
- 查询：site:arxiv.org/abs/2611 "Policy-Aware Data Valuation"
- 查询：site:arxiv.org/abs/2611 ("test-time adaptation" OR "test-time training" OR "long-term memory")
- 查询：site:arxiv.org/abs/2611 ("flow matching" OR "consistency model" OR "one-step generation")
- 查询：site:arxiv.org/abs/2611 ("self-supervised" OR "3D representation" OR "spatial representation")
- 查询：site:arxiv.org/abs/2611 ("reward model" OR "reinforcement learning" OR "agent search")
- 查询：site:arxiv.org/abs/2611 ("test-time adaptation" OR "test-time training" OR "long-term memory") ...
- 查询：site:arxiv.org/abs/2611. "3D representation" "Nov" 2026
- 查询：site:arxiv.org/abs/2611. self-supervised vision "Nov" 2026
- 查询：site:arxiv.org/abs/2611. "reward model" "Nov" 2026
- 查询：site:arxiv.org/abs/2611. "one-step" flow matching 2026
- 查询：site:arxiv.org/abs/2611. "3D representation" "Nov" 2026 ...
- 查询：site:arxiv.org/abs/2611.3 "spatial" representation learning
- 查询：site:arxiv.org/abs/2611.2 "3D" "representation" learning
- 查询：site:arxiv.org/abs/2611.3 "geometry" vision model
- 查询：site:arxiv.org/abs/2611.2 self-supervised video representation
- 查询：site:arxiv.org/abs/2611.3 "spatial" representation learning ...
- 查询：site:arxiv.org/abs/2611 tactile force feedback asynchronous multimodal fusion policy
- 查询：site:arxiv.org/abs/2611 whole-body control loco manipulation humanoid
- 查询：site:arxiv.org/abs/2611 formal safety barrier learned policy control
- 查询：site:arxiv.org/abs/2611 few-shot data efficiency imitation learning controlled study
- 查询：site:arxiv.org/abs/2611 tactile force feedback asynchronous multimodal fusion policy ...
- 查询：site:arxiv.org/abs/2611 self-supervised 3D representation geometry ablation
- 查询：site:arxiv.org/abs/2611 flow matching consistency one step distillation ablation
- 查询：site:arxiv.org/abs/2611 reward learning reinforcement learning negative result reproducibility ablation
- 查询：site:arxiv.org/abs/2611 test time adaptation long memory agent search ablation
- 查询：site:arxiv.org/abs/2611 self-supervised 3D representation geometry ablation ...
- 查询：site:arxiv.org/abs/2611 autonomous driving reactive traffic closed loop interaction deployment latency sensor failure
- 查询：site:arxiv.org/abs/2611 control barrier function formal safety neural policy verification
- 查询：site:arxiv.org/abs/2611 tactile force feedback manipulation asynchronous
- 查询：site:arxiv.org/abs/2611 reproducibility negative results ablation robot learning
- 查询：site:arxiv.org/abs/2611 autonomous driving reactive traffic closed loop interaction deployment latency sensor failure ...
- 查询：site:arxiv.org/abs/2611 agent search test-time compute verifier planning November 2026
- 查询：site:arxiv.org/abs/2611 long-term memory test-time learning sequence model November 2026
- 查询：site:arxiv.org/abs/2611 reward model failure ablation preference learning November 2026
- 查询：site:arxiv.org/abs/2611 reactive traffic interaction closed-loop driving November 2026
- 查询：site:arxiv.org/abs/2611 agent search test-time compute verifier planning November 2026 ...
- 查询：site:arxiv.org/abs/2611. "few demonstrations" policy
- 查询：site:arxiv.org/abs/2611. "control barrier"
- 查询：site:arxiv.org/abs/2611. "test-time" memory adaptation
- 查询：site:arxiv.org/abs/2611. "negative result" reinforcement learning
- 查询：site:arxiv.org/abs/2611. "few demonstrations" policy ...
- [来源](https://arxiv.org/abs/2611.30209)
- [来源](https://arxiv.org/abs/2611.33010)
- [来源](https://arxiv.org/abs/2611.34778)
- [来源](https://arxiv.org/abs/2611.32233)
- [来源](https://arxiv.org/abs/2611.34435)
- [来源](https://arxiv.org/abs/2611.30898)
- [来源](https://arxiv.org/abs/2611.26596)
- [来源](https://arxiv.org/abs/2611.26565)
- [来源](https://arxiv.org/abs/2611.31240)
- [来源](https://arxiv.org/abs/2611.25604)

## conferences · searched_with_hits

找到 CoRL 2026 和 ICML 2026 原始出版/展示页，但本轮时间窗内的新发布候选主要仍是预印本；未把较早会议论文为满足来源配额而重复加入。

- 查询：site:openreview.net robotics embodied autonomous driving 2026 world model
- 查询：site:openreview.net "robot" "2026" "world model" OR VLA
- 查询：site:proceedings.mlr.press/v306 robot embodied agent 2026
- [来源](https://research.nvidia.com/labs/gear/publications/)
- [来源](https://research.nvidia.com/labs/dair/grail/static/slides/corl2026/index.html)
- [来源](https://proceedings.mlr.press/v306/zhang26jf.html)

## official_global · searched_with_hits

DeepMind 的 Gemini Robotics 2.5 文章和 NVIDIA 的 GR00T 2 白皮书均早于给定窗口或已在种子中出现，因此未重复作为窗口候选；官方文章的自报结果未被当作独立复现。

- 查询：site:research.nvidia.com OR site:deepmind.google OR site:research.google OR site:ai.meta.com robotics November 2026 world model
- 查询：site:research.nvidia.com OR site:deepmind.google OR site:research.google OR site:ai.meta.com robotics November 2026 world model ...
- [来源](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)
- [来源](https://research.nvidia.com/labs/gear/publications/)
- [来源](https://ai.meta.com/research/vjepa/)

## official_china_academia · searched_with_hits

ByteDance Seed 的公开论文页最新相关条目停留在 10 月；本轮中国团队新工作主要通过 arXiv 和作者项目页核验。项目归属以页面所列作者单位为准。

- 查询：site:qwen.ai OR site:seed.bytedance.com OR site:shlab.org.cn OR site:pjlab.org.cn embodied intelligence November 2026
- [来源](https://seed.bytedance.com/en/public_papers)
- [来源](https://xmz111.github.io/Dianjing/)
- [来源](https://perfectxu88.github.io/PAD/)

## projects_code · searched_with_hits

部分项目仅开放网页或标注代码/数据即将发布；未把未实际可见的仓库描述为已开源实现。

- 查询："Learning Agent-Centric Vision-Language-Action World Models" project github
- 查询："Most of the Way There" Dianjing github
- 查询："World Models as Native Latent Action Models" github
- 查询：site:github.com "Awesome-World-Action-Models"
- 查询：site:github.com "awesome-agentic-robotics"
- [来源](https://pawteam-eai.github.io/native-lam/)
- [来源](https://xmz111.github.io/Dianjing/)
- [来源](https://kl-research.github.io/pgx/)
- [来源](https://github.com/roboclockai/roboclock)
- [来源](https://uark-aicv.github.io/PhyDEX/)
- [来源](https://cvlab-kaist.github.io/MoOP/)
- [来源](https://perfectxu88.github.io/PAD/)

## x_social · searched_no_hits

仅能搜索公开网页索引；结果主要是账号页或较早帖子，没有获得可核验的窗口内作者帖。X 正文和完整时间线常受登录及索引限制，因此“无命中”不表示平台上没有相关发布。

- 查询：site:x.com arxiv 2611.34778 robot harness
- 查询：site:twitter.com "RoboAda"
- 查询：site:x.com arxiv 2611.34778 robot harness ...
- [来源](https://x.com/arxiv/with_replies)
- [来源](https://x.com/OWW/with_replies)

## xiaohongshu · searched_no_hits

公开索引仅返回小红书招聘等无关页面，未发现可回溯至原始论文的研究分享。未登录、未绕过反爬或验证码；平台内搜索和笔记正文覆盖不可用。；另用本机Chrome实际打开小红书，页面显示手机号/扫码登录，站内搜索提示需登录；本轮未进行登录。

- 查询：site:xiaohongshu.com 机器人 VLA 世界模型 论文 2026 11月
- 查询：site:xhslink.com 具身智能 论文 VLA 2026
- [来源](https://job.xiaohongshu.com/campus/position/20341)

## radar_community · searched_with_hits

实际打开三份综述/阅读索引，用于引文滚雪球和扫漏；知乎公开查询未获得可核验复现实证，未据此引入技术结论。

- 查询：site:arxiv.org/abs/2611 self-supervised 3D representation geometry ablation
- 查询：site:arxiv.org/abs/2611 flow matching consistency one step distillation ablation
- 查询：site:arxiv.org/abs/2611 reward learning reinforcement learning negative result reproducibility ablation
- 查询：site:arxiv.org/abs/2611 test time adaptation long memory agent search ablation
- 查询：site:arxiv.org/abs/2611 self-supervised 3D representation geometry ablation ...
- 查询：site:arxiv.org/abs/2611 reproducibility negative results ablation robot learning
- 查询：site:arxiv.org/abs/2611 reward model failure ablation preference learning November 2026
- 查询：site:github.com "Awesome-World-Action-Models"
- 查询：site:github.com "awesome-agentic-robotics"
- 查询：site:zhihu.com 具身智能 论文 复现 评测 陷阱
- [来源](https://github.com/worldbench/awesome-vla-for-ad)
- [来源](https://github.com/RCL-Robotics/Awesome-World-Action-Models)
- [来源](https://github.com/YanjieZe/awesome-agentic-robotics)

## 待追溯线索


## 原始来源未核验通过

