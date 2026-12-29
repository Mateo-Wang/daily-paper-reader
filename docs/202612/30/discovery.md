# 2026-12-30 论文发现与筛选记录

## 检索范围

- arXiv 的 9 个分类、10 个定向专题和 2 个修订查询均到达预设时间边界，另查 cs.RO 和 cs.CV 公告。补查 588 个编号，全部解析。候选最新提交时间为 12 月 28 日 18:59:52 UTC。12 月 30 日为北京时间筛选日期。
- 公开索引查到 17 个外部编号，历史已见 4 个，13 个并入候选。两份 Awesome 索引合计 671 个近期编号，六路机构 RSS 有一条推送。同步查阅会议及期刊、机构博客、项目页和社区。
- Twitter/X 公开索引共 7 条不同查询，首条因结果解析异常重发一次，共 8 次请求。未取得可核验的推文或论文编号。索引存在延迟，日期和账号过滤可能失效，未登录或绕过访问限制。
- Hugging Face Daily 的 12 月 30 日接口三次请求均返回 HTTP 400。12 月 26 至 29 日可读取，合并后为 102 项。待补查窗口、编号、公告均为空。
- 小红书公开索引仅见商家帮助，知乎旧讯，OpenReview 验证页止步，动态站点无可读正文处不引用；检索接口显示的相对日期不作发表时间，论文用固定脚本元数据。

## 复核与分层

去重后 3,140 篇，命中 2,128 篇。初筛 250 篇，追加复核 101 篇。检查前 50 篇、九轴各前 10 篇、17 条未匹配线索、97 条 HF 线索及 3 项旧作修订。TouchOrPose（2612.44071）从 HF 清单补入，关注姿态匹配和独立动捕对照。其余 29 篇来自初筛名单。

核验 30 篇全文，共 674 页。全量中位数 7.77，6 篇达到 8.5 分，无 9 分及以上论文，无评分警告。入库 17 篇，其中优先 6 篇、常规 11 篇。候选区另收 55 篇，含官方备选 1 篇、补充全文线索 12 篇、仅核摘要的线索 42 篇。

## Twitter/X 公开检索

- `site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") after:2026-12-22` × 2 · 无返回。首次结果解析异常，同词重发确认空结果。
- `site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper") after:2026-12-22` × 1 · 无返回
- `site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") after:2026-12-22` × 1 · 无返回
- `site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) after:2026-12-22` × 1 · 无返回
- `site:x.com (Tesla_AI OR Waabi_ai OR Figure_robot OR AIatMeta OR OpenAI OR Alibaba_Qwen OR ByteDance_Seed) robotics diffusion arxiv after:2026-12-20` × 1 · 仅 X 站点旧工程博客及非相关页面，无目标推文
- `site:x.com (karpathy OR ylecun OR sergeylevine OR chelseabfinn OR shuran_song OR yuke_zhu) robot learning world models after:2026-12-20` × 1 · 无返回
- `site:x.com "world action model" arxiv driving VLA December 2026` × 1 · 去除 after 条件仍无返回

## 其他多源检索

- `site:openreview.net robot VLA real-time asynchronous flow matching action chunking latency 2026` × 1 · OpenReview 检出 RTC 等异步分块控制旧作
- `site:waymo.com OR site:wayve.ai driving world model simulation closed-loop evaluation December 2026` × 1 · Wayve GAIA-4 与 Waymo World Model 官方材料
- `site:pi.website OR site:deepmind.google OR site:research.nvidia.com robot learning manipulation December 2026` × 1 · GR00T 2、Gemini Robotics 2.5、π1 官网页
- `site:github.com world action models autonomous driving VLA awesome survey December 2026` × 1 · WorldBench 及其他自动驾驶 VLA/WAM 索引、综述
- `site:xiaohongshu.com 具身智能 世界动作模型 自动驾驶 论文 2026年12月` × 1 · 仅商家帮助页，无相关笔记
- `site:zhihu.com OR site:mp.weixin.qq.com 自动驾驶 反事实 推理 评测 世界模型 2026年12月` × 1 · 知乎 WITT 等旧发布，缺少新增可核验证据
- `site:arxiv.org 3D spatial representation geometry video world models after:2026-12-21` × 1 · HOI-World
- `site:arxiv.org test time training memory agents embodied after:2026-12-21` × 1 · 无返回
- `site:arxiv.org RLVR policy optimization flow reward robotics after:2026-12-21` × 1 · RaS 等四篇
- `site:jmlr.org OR site:proceedings.mlr.press robot benchmark evaluation generalization 2026` × 1 · PMLR RoboArena 旧基准
- `site:arxiv.org autonomous driving closed loop planner NAVSIM counterfactual after:2026-12-24` × 1 · DAP-R2 等三篇
- `site:arxiv.org world action model VLA manipulation real-time after:2026-12-24` × 1 · Inverse Forcing、WAM vs VLA、PointmapVLA 等
- `site:arxiv.org embodied reasoning agent memory long horizon manipulation after:2026-12-23` × 1 · Obs2Act 等四篇
- `site:arxiv.org causal intervention vision language action reasoning after:2026-12-23` × 1 · 无返回
- `site:arxiv.org autonomous driving simulation benchmark safety evaluation after:2026-12-23` × 1 · 相机感知 CPS 鲁棒性评测
- `site:seed.bytedance.com OR site:qwen.ai robotics embodied model December 2026` × 1 · SeedWorld、Qwen RobotSuite 官网线索
- `site:arxiv.org driving VLA or world model December 2026 after:2026-12-27` × 1 · 无返回
- `site:arxiv.org real time diffusion policy robot latency after:2026-12-24` × 1 · 无返回

## 入选后代码核查

- `"Learning Which Experiences to Reuse in World Action Models" WARM Wenzhan Li project github` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。
- `"RePairDrive" "DrivoR" code github` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。
- `"ST-JEPA" "scene" driving github Xiaomi` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。
- `"ReSightDrive" github project driving Su` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。
- `"DAP-R2" autonomous github code Zhang` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。
- `"GeoAct" driving Bosch github code` × 1 · 未找到可验证的对应作者仓库，未据镜像判断开放状态。

## 非 arXiv 线索与访问边界

- <https://wayve.ai/thinking/gaia-4/> · GAIA-4，官方举例以干预前片段为起点按自车决策反馈传感器。作为闭环反事实评测背景，非今日首发。
- <https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/> · Waymo World Model，官方展示真实事件过渡到生成传感器的模拟，旧博客。
- <https://research.nvidia.com/labs/gear/gr00t-2/> · GR00T 2，11 月 WAM 联合视频动作预测，网页预告代码时间不能证明开源。
- <https://www.pi.website/blog/pi1> · π1，12 月 16 日，Mixture of Transformers 结合动作/视频流匹配和价值专家，优势标签条件化。机构博客留线索，未通过本轮 PDF 全文工具。
- <https://github.com/worldbench/awesome-vla-for-ad> · 自动驾驶 VLA 综述及索引，核对仓库列表，不据此打分。
- <https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/> · Gemini Robotics 2.5，ER 工作流和双臂动作模型配合，工业配料演示为自报。
- <https://pi.website/research/real_time_chunking> · 旧 RTC 链接网页工具无法访问
- <https://seed.bytedance.com/en/blog/world-model-seedworld-launch> · SeedWorld 搜索命中但原页访问失败，未采信
- <https://qwen.ai/blog?id=qwen-robotsuite> · Qwen-RobotSuite 仅可见页名，动态正文不可读
- <https://github.com/iPPLab/WAM-vs-VLA> · WAM-vs-VLA 仓库可读，README 同列训练步数、批量、时域，未复现实验。
- <https://godnpeter.github.io/PointmapVLA-projectpage/> · PointmapVLA 项目页网页工具不可访问
- <https://proceedings.mlr.press/v305/atreya25a.html> · PMLR 页面确认 CoRL 2025 RoboArena，旧基准
- <https://openreview.net/pdf/52bd567545c02ed14e02fa5f6f7556890201bcca.pdf> · OpenReview 返回浏览器验证，止于验证页

## arXiv 检索原词

- cs.RO · submittedDate · `cat:cs.RO`
- cs.CV · submittedDate · `cat:cs.CV`
- cs.AI · submittedDate · `cat:cs.AI`
- cs.LG · submittedDate · `cat:cs.LG`
- cs.CL · submittedDate · `cat:cs.CL`
- eess.SY · submittedDate · `cat:eess.SY`
- cs.GR · submittedDate · `cat:cs.GR`
- eess.IV · submittedDate · `cat:eess.IV`
- cs.MA · submittedDate · `cat:cs.MA`
- interactive_driving · submittedDate · `all:("traffic simulation" OR "motion forecasting" OR "ego planning" OR "closed-loop planning" OR "autonomous vehicle" OR "NAVSIM" OR "nuPlan" OR "Bench2Drive")`
- physical_interaction · submittedDate · `all:("tactile sensing" OR "force control" OR "contact-rich" OR "whole-body control" OR "robot foundation model" OR "action chunking" OR "embodied reasoning")`
- reasoning_and_safety · submittedDate · `all:("counterfactual reasoning" OR "causal world model" OR "spatial reasoning" OR "test-time search" OR "safety certificate" OR "control barrier function")`
- driving_core · submittedDate · `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
- wam_vla_core · submittedDate · `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`
- embodied_core · submittedDate · `all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" OR "embodied agent" OR "sim-to-real" OR "visuomotor policy")`
- geometry_3d_core · submittedDate · `all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" OR "spatial intelligence" OR "point tracking" OR "visual odometry")`
- flow_realtime_core · submittedDate · `all:("flow matching" OR "rectified flow" OR "meanflow" OR "consistency model" OR "diffusion policy" OR "speculative decoding")`
- memory_ttt_agent_core · submittedDate · `all:("test-time training" OR "test-time adaptation" OR "fast weights" OR "linear attention" OR "looped transformer" OR "long-horizon memory")`
- rlvr_eval_core · submittedDate · `all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" OR "reinforcement fine-tuning" OR "sim-to-real gap")`
- driving_updated · lastUpdatedDate · `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
- wam_vla_updated · lastUpdatedDate · `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`
