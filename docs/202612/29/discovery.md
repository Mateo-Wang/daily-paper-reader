# 2026-12-29 论文发现与筛选记录

## 检索范围

- arXiv 的 9 个分类、10 个定向专题和 2 个更新查询均覆盖到设定起点。另查 cs.RO 和 cs.CV 公告，外部编号补查 564 个，全部解析。已与精读笔记和历史记录去重。
- 公开索引检索 20 条，覆盖九条研究轴。会议及期刊查阅 OpenReview、CVF 和 JMLR 的公开结果。同步追踪 2 份 Awesome 索引的 610 个近期编号，以及 6 路机构 RSS 的 5 条推送。
- Twitter/X 仅查公开索引，8 条查询中 6 条无结果，其余为回复页、旧趋势等。未获得可追溯论文编号的推文。收录延迟及登录限制可能造成遗漏，未绕过访问限制。小红书结果为帮助、招聘和开发页，知乎的 WA-JEPA 线索已按编号补查。
- Hugging Face Daily 的 12 月 29 日接口三次请求均返回 HTTP 400。12 月 25 至 28 日可用，合并热门列表得到 107 项。arXiv 待补查窗口、编号和公告均为空。候选中最新提交为 12 月 24 日 18:59:57 UTC，本页日期为筛选日期。

## 复核与分层

去重候选 2,399 篇，命中 1,705 篇。基础清单 250 篇，追加复核 87 篇。检查前 50 篇、各轴前 10 篇、13 条未匹配线索及 96 条 HF 线索。修订线索为 0。22 篇取得全文，共 433 页。全量中位分 7.75，4 篇达到 8.5 分，无 9 分以上工作，无评分警告。入选 12 篇，其中优先 5 篇、常规 7 篇。其余 10 篇列入候选库，其中 3 篇更新已有记录。

## 清单外补位与旧作

- [2612.39849](https://arxiv.org/abs/2612.39849) unmatched_leads，公告延迟公开，具备固定预算采样对照。
- [2612.37206](https://arxiv.org/abs/2612.37206) generative_dynamics 单轴前十，固定控制器可核查停滞和挽救。
- [2612.29520](https://arxiv.org/abs/2612.29520) rl_data_rewards 单轴前十，比较多档规划预算的在线后训练。
- [2612.38977](https://arxiv.org/abs/2612.38977) hf_watchlist，多模态专家权重保留与新域吸收的跨域对照。

原提交2026-11-13，虽为2612编号，按旧作计。unmatched_leads发现具有明确预算对照的驾驶采样研究，追溯数据效率与碰撞指标分离。

## 非 arXiv 线索

- <https://waymo.com/blog/2026/08/10ailessons/> 2026-08-26 官方运营经验，非本日新论文，不纳入评分。
- <https://github.com/RCL-Robotics/Awesome-World-Action-Models> 综述与索引，辅助查漏，不按原始证据计。
- <https://seed.bytedance.com/en/gr_rl> 官网入口，站点动态内容有限，不凭发布页评估。
- <https://ziqin-h.github.io/3DWay/> ECCV 2026 项目页，多视角航点三角化，旧作线索，未以网页代替 PDF。
- <https://openai.com/index/animating-worlds> RSS原页为创作演示，不是闭环物理世界模型评测。

## 精读清单

- [Fine-Tuning World Models Without Losing Their Sense of External Forces](/202612/29/2612.38820-fine-tuning-world-models-without-losing-their-sense-of-external-forces) 8.92（priority_reading）
- [Post-training World Models for Control](/202612/29/2612.29520-post-training-world-models-for-control) 8.76（priority_reading）
- [When World Models Stall: Execution-Conditioned Planning in Latent Space](/202612/29/2612.37206-when-world-models-stall-execution-conditioned-planning-in-latent-space) 8.64（priority_reading）
- [TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models](/202612/29/2612.30045-tacfrs-plug-in-flow-reversal-for-high-frequency-tactile-revision-of-vla-models) 8.54（priority_reading）
- [Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation](/202612/29/2612.39328-beyond-representation-collapse-how-action-learning-reshapes-jepa-features-for-robot-manipulation) 8.46（priority_reading）
- [CURB: A Continual Learning Benchmark for Vehicle Motion Forecasting in Urban Scenarios](/202612/29/2612.34413-curb-a-continual-learning-benchmark-for-vehicle-motion-forecasting-in-urban-scenarios) 8.34（regular_intake）
- [Counterfactual Recoverability of Frozen Vision-Language-Action Policies under Delayed Language Instructions](/202612/29/2612.32650-counterfactual-recoverability-of-frozen-vision-language-action-policies-under-delayed-language-instr) 8.26（regular_intake）
- [CLEAR: Combining Scene Changes and Action Trajectories for Robot Control](/202612/29/2612.33052-clear-combining-scene-changes-and-action-trajectories-for-robot-control) 8.22（regular_intake）
- [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](/202612/29/2612.31680-can-nvidia-alpamayo2-edge-robotics-replace-nav2-lessons-from-testing-a-vision-language-action-model) 8.12（regular_intake）
- [CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model](/202612/29/2612.28519-cowm-budget-adaptive-latent-planning-with-action-coherent-world-model) 7.92（regular_intake）
- [Benchmarking Multimodal-Language Models for Autonomous Driving in Real-World Conditions](/202612/29/2612.34399-benchmarking-multimodal-language-models-for-autonomous-driving-in-real-world-conditions) 7.76（regular_intake）
- [CrossTTT: Cross-Embodiment Adaptation via Task-Agnostic Test-Time Training](/202612/29/2612.30624-crossttt-cross-embodiment-adaptation-via-task-agnostic-test-time-training) 7.74（regular_intake）

## 未入精读库的候选

- 2612.38325 Tell You What I Need: Planning-Utility-Aware Semantic Evidence Acquisition for Communication-Efficient Cooperative Driving · 7.62 （below_intake_min_quality(7.3<7.5)）
- 2612.34118 HATSUNE: Human-Reset-Aware Temporally Local Residual Policy for Online VLA Adaptation · 7.56 （below_intake_min_score(7.56<7.6)）
- 2612.32909 Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation · 7.54 （below_intake_min_score(7.54<7.6)）
- 2612.39391 Traffic consequences of human-referenced lane-changing by automated vehicles · 7.44 （below_intake_min_score(7.44<7.6)）
- 2612.26305 Overtaking at Highway Speed: A Maneuver-Aware Decision Layer for Autoware · 7.40 （below_intake_min_score(7.4<7.6)）
- 2612.20007 ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving · 7.32 （below_intake_min_score(7.32<7.6)）
- 2612.40600 Miss-Rate-Oriented Candidate Scoring for Human Trajectory Prediction · 7.22 （below_intake_min_score(7.22<7.6)）
- 2612.34230 VLA-PIM: LPDDR-PIM Architecture-Dataflow Co-Design for Heterogeneous Acceleration of Edge VLA Inference · 7.18 （below_intake_min_score(7.18<7.6)）
- 2612.39849 Decision-Guided Adaptive Data Sampling for Autonomous Driving Model Training · 7.12 （below_intake_min_score(7.12<7.6)）
- 2612.38977 CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging · 7.06 （below_intake_min_score(7.06<7.6)）

## 公开索引实际检索词

```text
site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io")
site:x.com (OpenAI OR Alibaba_Qwen OR ByteDance_Seed OR AIatMeta OR karpathy OR ylecun) RLVR embodied technical report arxiv 2026
site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release")
site:x.com (Tesla_AI OR Waabi_ai OR OpenDriveLab) driving world model VLA 2026 arxiv
site:x.com (sergeylevine OR chelseabfinn OR shuran_song OR yuke_zhu OR Figure_robot) robotics manipulation paper arxiv 2026
site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release)
site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper")
site:github.com Awesome world action model WAM embodied manipulation 2026 December
site:zhihu.com 自动驾驶 世界模型 VLA 闭环评测 综述 2026 12月
site:waymo.com/research closed loop simulation autonomous driving 2026 safety evaluation
site:seed.bytedance.com robot RL post-training manipulation 2026 paper
site:openreview.net test time training long memory embodied policy adaptation 2026
site:openaccess.thecvf.com 2026 driving reasoning counterfactual causal evaluation VLA
site:arxiv.org 2612 robot VLA real-time latency action chunking asynchronous inference December 2026
site:xiaohongshu.com VLA 具身智能 异步 实时控制 论文 2026 12月
site:github.io 3D robot geometry manipulation point cloud VLA project paper 2026
site:jmlr.org 2026 reinforcement learning reward evaluation offline policy distribution shift
site:arxiv.org 2612. December 2026 world action model manipulation latency after:2026-12-18
site:arxiv.org 2612. December 2026 closed loop driving NAVSIM world model action planning after:2026-12-18
site:x.com/status "VLA" "arxiv" robot latency December 2026
```

## arXiv 实际检索词与排序

```text
cat:cs.RO [submittedDate]
cat:cs.CV [submittedDate]
cat:cs.AI [submittedDate]
cat:cs.LG [submittedDate]
cat:cs.CL [submittedDate]
cat:eess.SY [submittedDate]
cat:cs.GR [submittedDate]
cat:eess.IV [submittedDate]
cat:cs.MA [submittedDate]
all:("traffic simulation" OR "motion forecasting" OR "ego planning" OR "closed-loop planning" OR "autonomous vehicle" OR "NAVSIM" OR "nuPlan" OR "Bench2Drive") [submittedDate]
all:("tactile sensing" OR "force control" OR "contact-rich" OR "whole-body control" OR "robot foundation model" OR "action chunking" OR "embodied reasoning") [submittedDate]
all:("counterfactual reasoning" OR "causal world model" OR "spatial reasoning" OR "test-time search" OR "safety certificate" OR "control barrier function") [submittedDate]
all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA") [submittedDate]
all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator") [submittedDate]
all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" OR "embodied agent" OR "sim-to-real" OR "visuomotor policy") [submittedDate]
all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" OR "spatial intelligence" OR "point tracking" OR "visual odometry") [submittedDate]
all:("flow matching" OR "rectified flow" OR "meanflow" OR "consistency model" OR "diffusion policy" OR "speculative decoding") [submittedDate]
all:("test-time training" OR "test-time adaptation" OR "fast weights" OR "linear attention" OR "looped transformer" OR "long-horizon memory") [submittedDate]
all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" OR "reinforcement fine-tuning" OR "sim-to-real gap") [submittedDate]
all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA") [lastUpdatedDate]
all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator") [lastUpdatedDate]
```
