# 2026-12-28 多源发现与初筛记录

## 当日累计

- 两次发布分别收录 12 篇和 17 篇。VGGT-Confluence 沿用原路径，按较高分 8.14 合并。共核验 44 篇不同论文，保留 28 篇精读，其中优先 6 篇、常规 22 篇。
- 按两批原始结果累计，16 篇未通过。若将两批合为一次评选，25 篇上限还会排除 DualWM、DiPA-WM 和 StateVLA。本次保留两批已经入选的笔记，按合并排名更新优先顺序。
- 44 篇的分数中位数为 7.81，比目标上沿高 0.01。8 篇达到 8.5 分，没有 9 分及以上论文。两批各自的分数与原始审核记录分开保留。
- 本批 54 条候选中新增 47 条，另 5 条更新当天记录，Spec-WAM 和 NUDGE 保留原收录日期。CPAR 从昨日候选、LeWM 从当天候选转为精读。当日候选合计 76 条。

## 前次发布记录

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类、9 轴跨分类定向查询、v2/v3 更新补扫、5 天 HF Daily + Trending（128 篇）、活跃 Awesome 仓库、6 大实验室官方 RSS 及 Twitter/X 线索合并，共得 **3,431** 篇未读候选。
- **覆盖缺口如实记录**：因运行时刻为 UTC 2026-12-27 19:00（2026-12-28 UTC 尚未开启），`huggingface.co/api/daily_papers?date=2026-12-28` 返回 HTTP 400（`gaps=1`），其余 4 天 HF Daily 与 Trending 共 128 篇均完整拉回。
- **固定初筛工具**：`daily_triage.py` 命中 2,298 篇，输出 352 篇候选清单（含驾驶 90 篇、旧作 25 篇、HF 复核 116 篇、新增复核 102 篇）。
- **Twitter/X 与多源社交覆盖**：执行 4 条 `site:x.com` 公开索引检索及官方博客（Waymo/Wayve/Physical Intelligence/NVIDIA/ByteDance Seed/OpenAI）/OpenReview/知乎检索，追踪到 Waymo World Model、Wayve LSE、Physical Intelligence π1、NVIDIA NeurIPS 开源权重及 OpenAI Animating Worlds 等实验室动态。受 X 登录墙与索引延迟限制仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书无开放直链索引，未声称已覆盖。
- **全文核验与闸门结果**：经 `src/daily_fulltext.py` 在内存中提取 20 篇完整 PDF 正文至临时目录（不向仓库保存 `.pdf`/`.txt`），两两比较排序并按锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **12 篇**（6 篇优先精读 + 6 篇常规精读，20 篇中位数 7.78，≥8.5 占比 20.0%，0 条闸门警告），其余 8 篇遗珠连同 22 篇高潜力未精读候选（含 OpenAI 官方博客）已一并沉淀至首页「高质量候选」板块。

## 本次增量

- 检索 9 个 arXiv 分类、10 个定向专题、2 组更新，补查公告和外部编号。去重后 3,456 篇，命中 2,323 篇，清单 350 篇。逐项复核主序列、100 条补位、21 条未匹配线索、九轴各 10 篇、116 条 HF 线索和 13 条实验室推送。修订线索为 0。
- 25 篇均取得正文，17 篇入选，其中本批优先 6 篇、常规 11 篇。8 篇未过线。全批中位数 7.80，最高 8.86，4 篇达到 8.5 分，未触发通胀警告。
- HF Daily 的 12 月 28 日请求返回 HTTP 400，保留其余日期与 Trending 共 128 项。arXiv 待补查的窗口、编号与公告均为空。当前抓取池内最新首发时间为 2026-12-24 18:59:57 UTC。
- X 仅检索公开索引，10 条查询未得到可直接提取的论文编号。登录墙、收录延迟可能导致遗漏。小红书与中文社区未发现可验证新条目。出版商摘要、官网说明和仓库材料仅作候选依据。

## 入库精读（28 篇）

- **[2612.30370] Learning from Last-Mile Failures in Fine-Grained Robotic Manipulation** — 总分 `8.86`（`priority_reading`）
- **[2612.31964] Demystifying Cross-Domain Policy Adaptation with World Models** — 总分 `8.68`（`priority_reading`）
- **[2612.40198] Everett: Exact and Efficient State Restoration for Autoregressive World Models** — 总分 `8.66`（`priority_reading`）
- **[2612.32755] How World Models Misjudge Actions: A Case Study of LeWM** — 总分 `8.64`（`priority_reading`）
- **[2612.30565] NaviWAM: Coupled World-Action Prediction for Embodied Navigation** — 总分 `8.62`（`priority_reading`）
- **[2612.23524] A Few Minutes of Robot Motion Make Location Words Usable for a VLA** — 总分 `8.56`（`priority_reading`）
- **[2612.28461] GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving** — 总分 `8.56`（`regular_intake`）
- **[2612.32725] WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control** — 总分 `8.52`（`regular_intake`）
- **[2612.37926] DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras** — 总分 `8.48`（`regular_intake`）
- **[2612.29206] Tail2Drive: A Collaborative Benchmark for Long-Tail Driving** — 总分 `8.46`（`regular_intake`）
- **[2612.19717] KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees** — 总分 `8.42`（`regular_intake`）
- **[2612.14844] PAD-WAM: Predict As Needed in World Action Model** — 总分 `8.42`（`regular_intake`）
- **[2612.17052] Diagnose Before You Distill: Few-Step World-Action Models Without Training** — 总分 `8.38`（`regular_intake`）
- **[2612.41209] AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation** — 总分 `8.32`（`regular_intake`）
- **[2612.14879] DAGR-WAM: Delayed Action-Gradient Release for World Action Models** — 总分 `8.20`（`regular_intake`）
- **[2612.36944] VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction** — 总分 `8.14`（`regular_intake`）
- **[2612.25825] Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs** — 总分 `8.12`（`regular_intake`）
- **[2612.34562] PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport** — 总分 `8.08`（`regular_intake`）
- **[2612.40204] NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements** — 总分 `8.02`（`regular_intake`）
- **[2612.24035] Cross-Vehicle Benchmarking of Lateral Path-Tracking Controllers for Autonomous Driving: Tracking Accuracy, Steering Oscillation, and Computational Feasibility** — 总分 `7.96`（`regular_intake`）
- **[2612.28590] RoboForcing: Streaming Action-Conditioned World Models across Embodiments** — 总分 `7.94`（`regular_intake`）
- **[2612.34448] SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes** — 总分 `7.82`（`regular_intake`）
- **[2612.35237] CPAR: Current-Anchored Future Prediction with Progressive Action Refinement for World Action Models** — 总分 `7.80`（`regular_intake`）
- **[2612.40588] JASPER: Joint Action-State Prediction with Embedding Regularization** — 总分 `7.76`（`regular_intake`）
- **[2612.33148] Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators** — 总分 `7.74`（`regular_intake`）
- **[2612.29191] DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network** — 总分 `7.72`（`regular_intake`）
- **[2612.29789] DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling** — 总分 `7.70`（`regular_intake`）
- **[2612.34336] StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models** — 总分 `7.62`（`regular_intake`）

## 前次发布未过精读闸门（8 篇）

- `[2612.29959]` CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.20007]` ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving — 复算分 `7.5`（`below_intake_min_score(7.5<7.6)`）
- `[2612.37536]` Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents — 复算分 `7.5`（`below_intake_min_score(7.5<7.6)`）
- `[2612.23374]` Argonaut: Evidence-Aware Multimodal Scenario Mining for Autonomous Driving — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.40282]` Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving — 复算分 `7.4`（`below_intake_min_score(7.4<7.6)`）
- `[2612.19314]` Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.31674]` Learning Action-Conditioned World Model through Point Trajectory Forecasting — 复算分 `7.3`（`below_intake_min_score(7.3<7.6)`）
- `[2612.30189]` CareDrive-V2: Single-Trajectory Refinement Across Driving Planners — 复算分 `7.24`（`below_intake_min_score(7.24<7.6)`）

## 本批未过精读闸门（8 篇）

- `[2612.29141]` Spec-WAM: Efficient World-Action Models with Feedback-Grounded Speculative Inference — 复算分 `7.58`（`below_intake_min_score(7.58<7.6)`）
- `[2612.38437]` NUDGE: Efficient Structured Action Correction for Vision-Language-Action Models under Latency — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.31402]` AcrossWAM2.0: A Compact Adapter-Based Predictive Interface for Robot Policies — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.40608]` Auriga-Atom: Hierarchical Composition of Deliberative Planners and Action Models for Bimanual Manipulation — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.19798]` Reshaping Action Flow: Behavior Correction for Flow-Matching Vision-Language-Action Policies — 复算分 `7.3`（`below_intake_min_score(7.3<7.6)`）
- `[2612.39590]` CPS-Aware Robustness Evaluation of Camera Perception in Autonomous Driving — 复算分 `7.2`（`below_intake_min_score(7.2<7.6)`）
- `[2612.26579]` Sampling-based Model Predictive Control over Latent World Models for Interaction-Aware Planning — 复算分 `7.06`（`below_intake_min_score(7.06<7.6)`）
- `[2612.25028]` Parameter Sharing Reinforcement Learning for Modeling Multi-Agent Driving Behavior in Roundabout Scenarios — 复算分 `6.78`（`below_intake_min_score(6.78<7.6)`）

## 实际检索词

### 前次发布

```text
site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") 2026
site:x.com Physical Intelligence robotics VLA world action model arxiv 2026
site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") 2026
site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) 2026
(site:waymo.com OR site:wayve.ai OR site:physicalintelligence.company OR site:deepmind.google OR site:research.nvidia.com OR site:seed.bytedance.com) ("autonomous driving" OR "world model" OR "robotics" OR "VLA") December 2026
(site:xiaohongshu.com OR site:zhihu.com OR site:openreview.net) ("世界模型" OR "VLA" OR "自动驾驶" OR "具身智能" OR "world action model") arxiv 2026
```

### 本批公开索引

```text
site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release")
site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper")
site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io")
site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release)
site:x.com (from:Waymo OR from:wayve_ai OR from:Tesla_AI OR from:Waabi_ai OR from:OpenDriveLab OR from:NVIDIAAI) (world model OR WAM OR VLA OR arxiv) after:2026-12-13
site:x.com (from:physical_int OR from:Figure_robot OR from:GoogleDeepMind OR from:sergeylevine OR from:chelseabfinn OR from:shuran_song OR from:yuke_zhu) (robotics OR manipulation OR arxiv) after:2026-12-13
site:x.com (from:AIatMeta OR from:OpenAI OR from:Alibaba_Qwen OR from:ByteDance_Seed OR from:_akhaliq OR from:DrJimFan OR from:karpathy OR from:ylecun) (3D OR flow matching OR TTT OR RLVR OR WAM OR arxiv) after:2026-12-13
site:x.com/status arxiv.org 2612 vision language action robot
site:x.com "2612." world model autonomous driving paper latency
site:x.com "arxiv.org/abs/2612" geometry RLVR test-time training
site:arxiv.org/abs/2612 autonomous driving closed-loop safety counterfactual NAVSIM driving VLA after:2026-12-16
site:arxiv.org/abs/2612 real time WAM robot policy asynchronous latency action chunking after:2026-12-16
site:openreview.net 2026 robot world action models real time policy latency benchmark NeurIPS 2026
site:roboticsproceedings.org 2026 real time manipulation asynchronous action execution
site:ieeexplore.ieee.org 2026 autonomous driving counterfactual closed loop evaluation December 2026
(site:waymo.com OR site:wayve.ai OR site:research.nvidia.com OR site:waabi.ai) driving world model simulator December 2026 after:2026-12-01
(site:pi.website OR site:figure.ai OR site:deepmind.google OR site:ai.meta.com) real time physical intelligence new research robot policy December 2026 after:2026-12-01
(site:seed.bytedance.com OR site:qwen.ai OR site:shlab.org.cn OR site:opendrivelab.com) embodied intelligence launch robot foundation model after:2026-12-01
(site:github.io OR site:github.com OR site:huggingface.co/papers) "2612" world action model VLA robot inference latency December 2026 after:2026-12-10
site:github.com autonomous driving world models counterfactual closed loop simulator releases after:2026-12-15
site:xiaohongshu.com 2026年12月 新论文 世界动作模型 自动驾驶 闭环评测 VLA 实时推理
(site:zhihu.com OR site:mp.weixin.qq.com) 2026 12月 世界动作模型 WAM 具身智能 延迟 异步 部署 论文 after:2026-12-12
site:github.com awesome robotics world action models 2026 December VLA survey
site:arxiv.org/abs/2612 spatial representation geometry 3D reconstruction visual odometry benchmark
site:arxiv.org/abs/2612 video generation world model action controllability causal intervention robot real-time
site:arxiv.org/abs/2612 reasoning causality counterfactual shortcut evaluation VLA
site:arxiv.org/abs/2612 test-time training fast weights long horizon memory embodied agent
site:arxiv.org/abs/2612 RLVR reward hacking offline continuous flow policy robotics
site:arxiv.org/abs/2612 robot evaluation distribution shift benchmarking shortcut real deployment
site:xiaohongshu.com/explore 具身智能 VLA 2026年12月 机器人 世界模型 论文 实时控制 失败
site:xhslink.com 自动驾驶 闭环 机器人 端到端 延迟 新论文 12月
site:zhihu.com 2026年12月 闭环评测 机器人 世界动作模型 实时推理 反例
site:mp.weixin.qq.com/ 自动驾驶 世界模型 真机 部署 延迟 2026年12月
```

### 本批 arXiv 分类、定向与更新

```text
cat:cs.RO
cat:cs.CV
cat:cs.AI
cat:cs.LG
cat:cs.CL
cat:eess.SY
cat:cs.GR
cat:eess.IV
cat:cs.MA
all:("traffic simulation" OR "motion forecasting" OR "ego planning" OR "closed-loop planning" OR "autonomous vehicle" OR "NAVSIM" OR "nuPlan" OR "Bench2Drive")
all:("tactile sensing" OR "force control" OR "contact-rich" OR "whole-body control" OR "robot foundation model" OR "action chunking" OR "embodied reasoning")
all:("counterfactual reasoning" OR "causal world model" OR "spatial reasoning" OR "test-time search" OR "safety certificate" OR "control barrier function")
all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")
all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")
all:("humanoid locomotion" OR "dexterous manipulation" OR "bimanual manipulation" OR "embodied agent" OR "sim-to-real" OR "visuomotor policy")
all:("4D Gaussian" OR "feed-forward 3D" OR "3D reconstruction" OR "spatial intelligence" OR "point tracking" OR "visual odometry")
all:("flow matching" OR "rectified flow" OR "meanflow" OR "consistency model" OR "diffusion policy" OR "speculative decoding")
all:("test-time training" OR "test-time adaptation" OR "fast weights" OR "linear attention" OR "looped transformer" OR "long-horizon memory")
all:("RLVR" OR "GRPO" OR "reward hacking" OR "closed-loop evaluation" OR "reinforcement fine-tuning" OR "sim-to-real gap")
all:("autonomous driving" OR "driving world" OR "driving worlds" OR "driving simulator" OR "end-to-end driving" OR "driving policy" OR "driving VLA")
all:("world action model" OR "world-action model" OR "vision-language-action" OR "video world model" OR "interactive world model" OR "world simulator")
```
