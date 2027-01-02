# 2027-01-03 论文发现与筛选记录

## 检索范围与待补查项

- 按北京时间 2027 年 1 月 3 日选刊。未读池中最新首发时间为 2026 年 12 月 31 日 18:59:55 UTC。未确认假期公告安排，不能由此推断平台停更。
- arXiv 的 9 个分类、10 个定向专题及 2 个更新查询均达到预设截止时间。另核查 [cs.RO](https://arxiv.org/list/cs.RO/2026-12) 和 [cs.CV](https://arxiv.org/list/cs.CV/2026-12) 公告、两份 Awesome 索引中的 498 个近期编号及六路机构 RSS 的 1 条推送。公开检索另补 17 个编号。
- [Hugging Face Daily](https://huggingface.co/api/daily_papers?date=2027-01-03) 当日返回 HTTP 400，仅取得 12 月 30 日至 1 月 2 日的 156 条记录。
- 外部编号共 570 个，批量解析 569 个。[2612.47097](https://arxiv.org/abs/2612.47097) 的摘要页可访问，SlumMapVisionBR 属于卫星影像数据集。12 月 30 日公告中的 2612.47097 仍未由批量接口解析，保留编号及公告日期供后续补查。
- Twitter/X 公开索引检索分三组共 6 条。前两组未返回结果，最后一组只见无关 X 博客。没有可归属的研究原推、推文链接或 arXiv 编号。未登录或绕过访问限制，无法排除索引滞后和遗漏。
- 会议、期刊、实验室、项目代码、综述和社区检索中部分旧文仍被返回。小红书只见广告帮助页。会议页与技术博客用于核对背景。

## 复核与分层

去重后 3,377 篇，命中 2,173 篇。初筛 250 篇，追加 98 篇，共 348 篇，其中 206 篇已在往日候选库。检查主排序前 50 篇（含 32 篇往日候选）、追加项、九条研究轴各前 10 篇、18 条未匹配线索、145 条 HF 线索及机构推送。X 观察表和修订表均为空。复核编号去重后共 313 个。

从清单内选取 20 篇，另补两篇。三篇来自 12 月 29 日公告补查。

- [2612.41628](https://arxiv.org/abs/2612.41628) 几何轴前十、12月29日公告补查。反复巡检中几何删重、漂移和变化保留有定量对照，补查长期空间记忆。
- [2612.47164](https://arxiv.org/abs/2612.47164) HF观察表below_shortlist_cut，检验文本动作期限与记忆监督在模拟任务中如何耦合。

22 篇均取得正文，共 451 页、1,723,079 字符。逐篇核对方法、评测协议、实验数字与限制。文本提取可能丢失公式符号和图中细节，未运行作者代码或复现实验。

先比较同类工作的直接证据、机制对照和任务契合度，再比较相邻论文并按三维分校准。全量中位数 7.75，4 篇达到 8.5 分，无 9 分及以上论文，无评分警告。入选 12 篇，其中优先 5 篇、常规 7 篇。其余 10 篇均低于 7.6 分。官方分层未产生候补。编辑将 10 篇已取得全文但未达到精读门槛的论文单独收进高质量候选库。

## 实际检索词

第 1 至 6 条为 X 公开索引，第 7 至 22 条为其他公开索引，第 23 至 43 条为 arXiv API。

1. `site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") after:2026-12-24`
2. `site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper") after:2026-12-24`
3. `site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") after:2026-12-24`
4. `site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) after:2026-12-24`
5. `site:x.com (Tesla_AI OR Waabi_ai OR Figure_robot OR AIatMeta OR OpenAI OR Alibaba_Qwen OR ByteDance_Seed) robotics paper after:2026-12-24`
6. `site:x.com (sergeylevine OR chelseabfinn OR shuran_song OR yuke_zhu OR karpathy OR ylecun) robot learning arxiv after:2026-12-24`
7. `site:arxiv.org autonomous driving closed-loop NAVSIM counterfactual after:2026-12-28`
8. `site:arxiv.org robot action chunk latency asynchronous real time VLA after:2026-12-28`
9. `site:arxiv.org 3D reconstruction geometry spatial video after:2026-12-28`
10. `site:arxiv.org robot causal intervention reasoning alignment after:2026-12-28`
11. `site:arxiv.org robot long horizon memory test time adaptation after:2026-12-28`
12. `site:arxiv.org reinforcement learning reward failure robot manipulation after:2026-12-28`
13. `site:arxiv.org/list/cs.RO 31 December 2026 new submissions January 2027`
14. `site:arxiv.org/list/cs.CV January 2027 new submissions Wednesday 30 December 2026`
15. `site:arxiv.org 2612.47097`
16. `site:info.arxiv.org holiday schedule New Year January 2027 arXiv December 2026`
17. `(site:openreview.net OR site:proceedings.mlr.press OR site:ieeexplore.ieee.org) embodied benchmark closed loop failure evaluation after:2026-12-24`
18. `(site:waymo.com OR site:wayve.ai OR site:pi.website OR site:deepmind.google) world model action simulation robotics after:2026-12-20`
19. `(site:seed.bytedance.com OR site:stanford.edu OR site:berkeley.edu OR site:qwen.ai) robot manipulation VLA after:2026-12-20`
20. `(site:github.io OR site:github.com) world action model real time robot manipulation after:2026-12-28`
21. `site:xiaohongshu.com 自动驾驶 世界模型 具身智能 论文 after:2026-12-24`
22. `(site:zhihu.com OR site:mp.weixin.qq.com OR site:github.com) 具身智能 自动驾驶 VLA 综述 awesome after:2026-12-24`
23. `cat:cs.RO`
24. `cat:cs.CV`
25. `cat:cs.AI`
26. `cat:cs.LG`
27. `cat:cs.CL`
28. `cat:eess.SY`
29. `cat:cs.GR`
30. `cat:eess.IV`
31. `cat:cs.MA`
32. `all:("traffic simulation" OR "motion forecasting" OR "ego planning" OR "closed-loop planning" OR "autonomous vehicle" OR "NAVSIM" OR "nuPlan" OR "Bench2Drive")`
33. `all:("tactile sensing" OR "force control" OR "contact-rich" OR "whole-body control" OR "robot foundation model" OR "action chunking" OR "embodied reasoning")`
34. `all:("counterfactual reasoning" OR "causal world model" OR "spatial reasoning" OR "test-time search" OR "safety certificate" OR "control barrier function")`
35. `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
36. `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`
37. `all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" OR "embodied agent" OR "sim-to-real" OR "visuomotor policy")`
38. `all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" OR "spatial intelligence" OR "point tracking" OR "visual odometry")`
39. `all:("flow matching" OR "rectified flow" OR "meanflow" OR "consistency model" OR "diffusion policy" OR "speculative decoding")`
40. `all:("test-time training" OR "test-time adaptation" OR "fast weights" OR "linear attention" OR "looped transformer" OR "long-horizon memory")`
41. `all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" OR "reinforcement fine-tuning" OR "sim-to-real gap")`
42. `all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")`
43. `all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")`

## 原始来源追溯

- <https://wayve.ai/thinking/gaia-4/> 2026-08-03 Wayve GAIA-4 技术博客，闭环仿真强调多模态一致性与雷达，旧作背景。
- <https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/> 2026-02-06 Waymo World Model 官网，摄像头和激光雷达可按驾驶输入、语言与布局生成，旧作背景。
- <https://github.com/boundless-large-model/boundless-world-model> Boundless World Model 仓库说明以 Wan2.2-TI2V-5B 为底座，5月列推理代码，7月列报告。未运行。
- <https://proceedings.mlr.press/v306/yan26r.html> ICML 2026 PMLR 306，VLA-FixBench 评测感知、规划和控制故障，会议页仅核实摘要。
- <https://qwen.ai/blog?id=qwen-robotsuite> Qwen-RobotSuite 官网仅返回页面标题，未验证技术细节。
- <https://github.com/worldbench/awesome-vla-for-ad> worldbench 驾驶 VLA 索引可读，提供方法清单，作为去重发现源。
- <https://huggingface.co/blog/agentic-resource-discovery> HF博客2026-12-31介绍用ARD及OKF发现公开数据源，Banyan用于定位变量，不属本日机器人方法或评测。

### 精读论文原页

- [Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2612.49986)
- [Learning Task-Relevant Gaze for Robust Visual Navigation](https://arxiv.org/abs/2612.42457)
- [OpenLAM: A Latent Action Foundation Model for World Modeling and Robot Control](https://arxiv.org/abs/2612.49308)
- [ASTER: Interaction Pretraining for Video World Simulator](https://arxiv.org/abs/2612.49319)
- [ARMS: Alarm-triggered Routing with Matched Supervision for Frozen Vision-Language-Action Policies](https://arxiv.org/abs/2612.50263)
- [V2X-NeSy: Learning What Not to Transmit in Cooperative 3D Perception](https://arxiv.org/abs/2612.42001)
- [AutoStriking: Agile and Autonomous Robot Tennis with Onboard Perception](https://arxiv.org/abs/2612.50881)
- [Who Gets to Interrupt? A Measured-Latency Diagnostic Study of Simulated Audio-Visual Manipulation](https://arxiv.org/abs/2612.49881)
- [Real-Time Stereo Visual Odometry with Learned Stereo Edges on Sparse Patches](https://arxiv.org/abs/2612.50580)
- [Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory](https://arxiv.org/abs/2612.41628)
- [WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations](https://arxiv.org/abs/2612.47164) · <https://huggingface.co/papers/2612.47164>
- [Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation](https://arxiv.org/abs/2612.49133)
