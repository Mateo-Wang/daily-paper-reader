# 2027-01-02 论文发现与筛选记录

## 检索范围与待补查项

- 北京时间 2027 年 1 月 2 日选刊。未读池中最新首发为 2026 年 12 月 31 日 18:59:55 UTC，当天首发 509 篇。未见 UTC 1 月 1 日或 2 日首发记录，不能据此断定元旦停更。
- arXiv 的 9 个分类、10 个定向专题和 2 个修订查询均到达预设时间边界，另核对 cs.RO 和 cs.CV 公告。两份 Awesome 索引共 498 个近期编号，六路机构 RSS 返回 2 条，公开检索补充 11 个编号。
- Hugging Face Daily 在 2027-01-02 返回 HTTP 400，12 月 29 日至 1 月 1 日共取得 183 条。
- 外部补查 502 个编号，成功解析 501 个。12 月 30 日公告中的 2612.47097 仍未由批量接口解析，保留编号及公告日期供后续补查。
- Twitter/X 的 8 次公开索引检索中有 7 次无结果，第 5 次只见旧工程博客和开发者页面。未见可归属的论文推文，未从 X 提取编号。搜索收录可能延迟，未通过登录墙检索。
- 小红书只见帮助和招聘页面，知乎访谈与行业评论仅用作线索。部分索引未按指定时间过滤，会议、博客与项目页的发布日期另行核对。

## 复核与分层

去重后 3,602 篇，命中 2,299 篇。初筛 250 篇，追加 101 篇，共 351 篇。检查主排序前 50 篇、追加项、九轴各前 10 篇、20 条未匹配线索、171 条 HF 线索、4 项旧作修订及机构推送。23 篇来自初筛清单，另从 HF 观察表选取 2612.51119，核查接管时机和回放监督范围的配对实验。

24 篇全文共 492 页。按 UTC 计，21 篇在 12 月 31 日首发，2 篇在 30 日，1 篇在 24 日。重点核对方法、表格、消融、反例与相关附录。未独立复现实验，也未逐图核查图像。

全量评分中位数 7.78，5 篇达到 8.5 分，无 9 分及以上论文，无评分警告。入选 16 篇，其中优先 6 篇、常规 10 篇。官方分层未产生候补。编辑将 8 篇已取得全文但未达到精读门槛的论文单独收进高质量候选库。

## 实际检索词

第 1 至 8 条为 X 公开索引，第 9 至 35 条为其他公开索引，第 36 至 56 条为 arXiv API。

1. `site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") after:2026-12-20`
2. `site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper") after:2026-12-20`
3. `site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") after:2026-12-20`
4. `site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) after:2026-12-20`
5. `site:x.com (Tesla_AI OR Waabi_ai OR Figure_robot OR AIatMeta OR OpenAI OR Alibaba_Qwen OR ByteDance_Seed) robotics model paper after:2026-12-20`
6. `site:x.com (sergeylevine OR chelseabfinn OR shuran_song OR yuke_zhu OR karpathy OR ylecun) robot learning arxiv after:2026-12-20`
7. `site:x.com "humanoid" "diffusion" control arxiv December 2026`
8. `site:x.com "driving" "world action model" VLA 2026 December`
9. `(site:openreview.net OR site:neurips.cc OR site:openaccess.thecvf.com) autonomous driving interactive planning closed loop after:2026-12-15`
10. `(site:waymo.com OR site:wayve.ai OR site:research.nvidia.com) driving world model simulation after:2026-12-15`
11. `(site:pi.website OR site:deepmind.google OR site:figure.ai) dexterous manipulation humanoid policy after:2026-12-15`
12. `(site:github.io OR site:github.com) robot action chunking asynchronous inference latency after:2026-12-18`
13. `site:xiaohongshu.com 自动驾驶 世界模型 VLA 论文 2026年12月`
14. `site:zhihu.com 具身智能 VLA 综述 2026年12月`
15. `site:arxiv.org 4D spatial reconstruction Gaussian SLAM after:2026-12-24`
16. `site:arxiv.org counterfactual causal reasoning vision action after:2026-12-24`
17. `site:arxiv.org memory robot test-time training agent after:2026-12-24`
18. `site:arxiv.org offline RL reward robot data scaling after:2026-12-24`
19. `site:arxiv.org benchmark shortcut evaluation embodied policy after:2026-12-24`
20. `site:arxiv.org survey world action model VLA after:2026-12-15`
21. `site:arxiv.org January 2027 holiday announcement schedule arxiv`
22. `site:arxiv.org "world action" "robot" after:2026-12-30`
23. `site:arxiv.org "autonomous driving" "planning" after:2026-12-30`
24. `site:arxiv.org "test-time" "memory" after:2026-12-27`
25. `site:openreview.net ICLR 2027 robot manipulation world models policy VLA`
26. `site:arxiv.org survey "world action models" robotic 2026`
27. `site:arxiv.org holiday 2026-12-31 New Year arXiv schedule January 1 2027 blog`
28. `(site:seed.bytedance.com OR site:qwen.ai OR site:stanford.edu OR site:berkeley.edu) embodied robot policy test time adaptation December 2026`
29. `site:arxiv.org "robot" "memory" manipulation December 2026 VLA adaptation`
30. `site:arxiv.org "test-time training" visual memory December 2026 robots`
31. `site:seed.bytedance.com December 2026 "world model" action robotics`
32. `site:pi.website December 2026 robot policy technical report`
33. `site:ieeexplore.ieee.org 2026 December autonomous driving VLA online planning`
34. `site:roboticsproceedings.org 2026 manipulation asynchronous diffusion policy`
35. `site:github.io 2026 December "driving" world model closed loop planning VLA`
36. `cat:cs.RO`
37. `cat:cs.CV`
38. `cat:cs.AI`
39. `cat:cs.LG`
40. `cat:cs.CL`
41. `cat:eess.SY`
42. `cat:cs.GR`
43. `cat:eess.IV`
44. `cat:cs.MA`
45. `all:("traffic simulation" OR "motion forecasting" OR "ego planning" OR "closed-loop planning" OR "autonomous vehicle" OR "NAVSIM" OR "nuPlan" OR "Bench2Drive")`
46. `all:("tactile sensing" OR "force control" OR "contact-rich" OR "whole-body control" OR "robot foundation model" OR "action chunking" OR "embodied reasoning")`
47. `all:("counterfactual reasoning" OR "causal world model" OR "spatial reasoning" OR "test-time search" OR "safety certificate" OR "control barrier function")`
48. `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
49. `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`
50. `all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" OR "embodied agent" OR "sim-to-real" OR "visuomotor policy")`
51. `all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" OR "spatial intelligence" OR "point tracking" OR "visual odometry")`
52. `all:("flow matching" OR "rectified flow" OR "meanflow" OR "consistency model" OR "diffusion policy" OR "speculative decoding")`
53. `all:("test-time training" OR "test-time adaptation" OR "fast weights" OR "linear attention" OR "looped transformer" OR "long-horizon memory")`
54. `all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" OR "reinforcement fine-tuning" OR "sim-to-real gap")`
55. `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
56. `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`

## 原始来源追溯

- <https://wayve.ai/thinking/gaia-4/> Wayve GAIA-4，2026-08-03。world-on-rails 固定其他交通参与者的日志运动，由自车动作改变视角和后续传感器流；reactive 模式允许其他车响应。官网示例不可换算成道路安全增益。
- <https://deepmind.google/models/gemini-robotics/vla/> Google DeepMind Gemini Robotics 2.5 产品页描述全身平衡和22自由度手；无同协议实测对照，不据此定量评判。
- <https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization> Figure Helix 2.5，2026-09-17。30户场景、整项完成盲测，作者报告固定下游数据和训练后 Index 预训练使零样本成功率从9%到56%。
- <https://github.com/SJTU-DENG-Lab/Streaming-WAM> Streaming-WAM README。已提交动作约束未来视频，执行中后台更新；作者报LIBERO平均98.35%，长任务总时间加速3倍，块时间12倍。真机Block耗时60→26秒、成功率100→96.67%。只核README，未复现。
- <https://github.com/huggingface/lerobot/blob/main/docs/source/inference.mdx> LeRobot 部署文档列出 lerobot-rollout、设备选择和按需遥测环形缓存。滚动文档，仅供接口参照。
- <https://proceedings.neurips.cc/paper_files/paper/2025/hash/0ee633a6ade45eab4276352b3ee79c7a-Abstract-Conference.html> NeurIPS 2025 SeerDrive 会议摘要。先预测未来BEV再生成轨迹，历史对照。
- <https://qwen.ai/blog?id=qwen-robotsuite> Qwen RobotSuite 官方页面仅标题，无可读正文。
- <https://ai.stanford.edu/blog/rnb-encore/> Stanford SAIL R&B-EnCoRe，2026-06-29。按动作预测价值筛选推理链，WidowX 作者报告每步超过5秒降至约3秒，属旧工作。
- <https://www.robotics.stanford.edu/blog/dexagent/> Stanford DexAgent 页面读取失败，仅线索。
- <https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation> Waymo World Model，2026-02-06。后训练引入LiDAR输出，支持语言、驾驶输入和场景布局条件，生成相机和激光观测。自报示例无统一评测。
- <https://seed.bytedance.com/en/blog/world-model-seedworld-launch> ByteDance SeedWorld，2026-12-29。VLA 选动作，模型给出下一环境，累积多步交互再RL。官方报告训练算力1×到64×时真机任务成功率上升，网页缺少可复核的同条件精确值与消融。前日已记录。
- <https://www.pi.website/blog/pi1> Physical Intelligence π1，2026-12-16，动作与图文视频同作预训练模态。官网按专家遥操作耗时拟合任务进度曲线，50%交点π1略短于7分钟，π0.7为39秒，π0.5为8秒。这不是完成概率或推理时延。https://www.pi.website/download/pi1.pdf 在网页工具未打开，仅作官方博客背景。
- <https://www.roboticsproceedings.org/rss22/p080.html> RSS XXII 会议摘要，Set-Supervised Diffusion Policy 将机器人错误块与专家纠正块配对形成目标动作集合。只查摘要。
- <https://ieeexplore.ieee.org/abstract/document/11683563> IEEE BIPP 原页访问失败，未作证据。
- <https://safedrive-vla.github.io/SafeDriveVLA/> SafeDriveVLA 旧页指向 https://asguard-uci.github.io/SafeDriveVLA/ ，新页访问失败。
- <https://arxiv.org/abs/2609.16074> 2026-09-13 WAM survey 2609.16074 摘要。按表征、转移、动作接口、训练与数据等拆解；仅分类参考。
