# 2026-12-27 多源发现与初筛记录

## 全日合并

- 两批共核验 44 篇全文，收录 25 篇，其中 6 篇优先、19 篇标准。高质量候选共 105 条，包含 19 篇未过精读闸门的论文。
- 全部 44 项综合分的中位数为 7.76，8 项达到 8.5 分（18.18%），没有 9 分及以上项目。全日复算无告警。早批未入选的 8 项沿用原审计总分与拒绝原因，不补造维度分。
- 抓取和初筛按批次记录，两个快照存在重叠，不将其相加。后批已补齐早批的 HF Daily 日期缺口。

## 早批记录（分层仅反映当时结果）

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类、9 轴跨分类定向查询、v2/v3 更新补扫、5 天 HF Daily + Trending（172 篇）、活跃 Awesome 仓库、6 大实验室官方 RSS 及 Twitter/X 线索合并，共得 **4,085** 篇未读候选。
- **覆盖缺口如实记录**：因运行时刻为 UTC 2026-12-26 18:37（2026-12-27 UTC 尚未开启），`huggingface.co/api/daily_papers?date=2026-12-27` 返回 HTTP 400（`gaps=1`），其余 4 天 HF Daily 与 Trending 共 172 篇均完整拉回。
- **固定初筛工具**：`daily_triage.py` 命中 2,665 篇，输出 351 篇候选清单（含驾驶 91 篇、旧作 25 篇、HF 复核 159 篇、X 线索 1 篇 `2612.18396`）。
- **Twitter/X 与多源社交覆盖**：执行 4 条 `site:x.com` 公开索引检索及官方博客/OpenReview/知乎检索，追踪到 X 线索 `2612.18396`（Σ-0，已全文精读入库）。受 X 登录墙与索引延迟限制仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书无开放直链索引，未声称已覆盖。
- **全文核验与闸门结果**：经 `src/daily_fulltext.py` 在内存中提取 20 篇完整 PDF 正文至临时目录（不向仓库保存 `.pdf`/`.txt`），两两比较排序并按锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **12 篇**（6 篇优先精读 + 6 篇常规精读，20 篇中位数 7.78，≥8.5 占比 20.0%，0 条闸门警告），其余 8 篇遗珠连同 22 篇高潜力未精读候选（含 BAIR 博客）已一并沉淀至首页「高质量候选」板块。

## 增量复核

- 后批覆盖 9 个 arXiv 分类、10 条定向查询及 2 条更新查询，合并公告、HF Daily 与 Trending、Awesome 清单和实验室 RSS。HF 五天共 176 项，实验室 RSS 17 条。去重后有 4,092 篇，命中 2,670 篇，初筛清单 351 篇。抓取清单无未决补查。
- 7 次 site:x.com 公开索引查询。含时间约束的前四次及 2612 VLA 补查均无结果，其余两次主要返回旧话题或账户回复页，未提取到有可追溯帖子链接的论文 ID。x_ids.json 为 []，未登录、抓墙或解验证码。索引延迟不能解读为无新工作。
- 公开检索返回 NeurIPS RAD、Bench2Drive 等早期工作，日期过滤未稳定生效。小红书结果为平台帮助页，未获得可靠当日论文链接。 原始机构页核验：Google DeepMind Genie 4（10/27）与 Wayve GAIA-4（8/3）是旧线索。Physical Intelligence π1（12/16）已有候选记录，不重入。 作者项目与综述侧新增 4 个旧论文 ID 交 --extra-ids；2606.05979 已收录。无推文证据的 ID 未放入 X 清单。
- 对照已发布笔记与候选库后，另核验 24 篇全文，新增 13 篇精读与 75 条候选。评级以合并后同日排名为准。

## 入库精读（25 篇）
- **[2612.32028] PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials** — 总分 `8.80`（`priority_reading`）
- **[2612.32223] Act by Drawing: Robot Actions as Pixels for World Action Models** — 总分 `8.72`（`priority_reading`）
- **[2612.41454] WAM Beats VLA on Most Tasks in a Controlled Comparison** — 总分 `8.68`（`priority_reading`）
- **[2612.41130] FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction** — 总分 `8.60`（`priority_reading`）
- **[2612.35193] DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision** — 总分 `8.60`（`priority_reading`）
- **[2612.36641] DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space** — 总分 `8.52`（`priority_reading`）
- **[2612.40954] From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf** — 总分 `8.52`（`regular_intake`）
- **[2612.39173] DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models** — 总分 `8.52`（`regular_intake`）
- **[2612.40948] SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation** — 总分 `8.44`（`regular_intake`）
- **[2612.39492] FastWhirl: Accelerating and Stabilizing Policy Learning for In-Hand Manipulation** — 总分 `8.42`（`regular_intake`）
- **[2612.18396] Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration** — 总分 `8.40`（`regular_intake`）
- **[2612.37657] PipeKV: Low-Latency Inference for Flow-Matching Robot Policies via Progressive KV Refresh** — 总分 `8.28`（`regular_intake`）
- **[2612.36557] Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models** — 总分 `8.24`（`regular_intake`）
- **[2612.24268] When to Observe Again: Adaptive Execution Horizons for World Action Models** — 总分 `8.24`（`regular_intake`）
- **[2612.21654] WAMU: Understanding How World Action Models Use Video Representations to Generalize** — 总分 `8.18`（`regular_intake`）
- **[2612.28074] UniPLM: Unified Physical Language Model for Autonomous Driving** — 总分 `8.16`（`regular_intake`）
- **[2612.41448] Motion World Models for Robot Control** — 总分 `8.16`（`regular_intake`）
- **[2612.41052] PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models** — 总分 `8.04`（`regular_intake`）
- **[2612.37560] CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication** — 总分 `7.90`（`regular_intake`）
- **[2612.30622] TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control** — 总分 `7.84`（`regular_intake`）
- **[2612.38470] RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception** — 总分 `7.78`（`regular_intake`）
- **[2612.31771] CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading** — 总分 `7.72`（`regular_intake`）
- **[2612.36025] Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models** — 总分 `7.70`（`regular_intake`）
- **[2612.28983] Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction** — 总分 `7.68`（`regular_intake`）
- **[2612.41128] MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs** — 总分 `7.68`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（19 篇）
- `[2612.32725]` WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.34448]` SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.37273]` LatentTrack: Structured Latent Reasoning for Embodied Visual Tracking — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.41450]` RSIBench: Can AI Agents Improve Their Own Harnesses? — 复算分 `7.4`（`below_intake_min_score(7.4<7.6)`）
- `[2612.29789]` DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.32974]` Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding — 复算分 `7.24`（`below_intake_min_score(7.24<7.6)`）
- `[2612.41084]` World2Code: Rethinking the Role of Video Diffusion in Code World Models — 复算分 `7.16`（`below_intake_min_score(7.16<7.6)`）
- `[2612.31674]` Learning Action-Conditioned World Model through Point Trajectory Forecasting — 复算分 `7.08`（`below_intake_min_score(7.08<7.6)`）
- `[2612.40198]` Everett: Exact and Efficient State Restoration for Autoregressive World Models — 复算分 `7.76`（`below_intake_min_field_fit(6.8<7.0)`）
- `[2612.36281]` 4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation — 复算分 `7.76`（`below_intake_min_quality(7.3<7.5)`）
- `[2612.38688]` Predicting What Matters: Calibrated Action Risk for Accepting Latent Forecasts in Dynamic Robot Manipulation — 复算分 `7.6`（`below_intake_min_quality(7.4<7.5)`）
- `[2612.35890]` Measuring the Value of Interaction Modeling in Human Trajectory Prediction — 复算分 `7.64`（`below_intake_min_field_fit(6.8<7.0)`）
- `[2612.35884]` Where Low-Bit VLA Policies Fail: Layer Isolation and Conditional Recovery on LIBERO-Spatial — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.35525]` TRACER: Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models — 复算分 `7.46`（`below_intake_min_score(7.46<7.6)`）
- `[2612.41035]` WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.40330]` STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.34237]` Embodied Interaction Harness: A Real-Time Runtime for Multimodal Human-Robot Interaction — 复算分 `7.14`（`below_intake_min_score(7.14<7.6)`）
- `[2612.35640]` Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution — 复算分 `7.04`（`below_intake_min_score(7.04<7.6)`）
- `[2612.35837]` MARVEL: Safe and Resilient Multi-Agent Reinforcement Learning under Actuator-Side Attacks — 复算分 `7.0`（`below_intake_min_score(7.0<7.6)`）

## 实际检索词

### 早批

```text
site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") 2026
site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper") 2026
site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") 2026
site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) 2026
(site:waymo.com OR site:wayve.ai OR site:physicalintelligence.company OR site:deepmind.google OR site:research.nvidia.com OR site:seed.bytedance.com) ("autonomous driving" OR "world model" OR "robotics" OR "VLA") December 2026
(site:xiaohongshu.com OR site:zhihu.com OR site:openreview.net) ("世界模型" OR "VLA" OR "自动驾驶" OR "具身智能" OR "world action model") arxiv 2026
```

### 增量公开索引

```text
site:x.com ("autonomous driving" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("world model" OR arxiv) after:2026-12-19
site:x.com ("world action model" OR "VLA" OR "humanoid" OR "dexterous manipulation") (arxiv.org OR github.io OR paper) after:2026-12-19
site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") (arxiv.org OR github.io) after:2026-12-19
site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) after:2026-12-19
site:x.com (Tesla_AI OR Waabi_ai OR Figure_robot OR AIatMeta OR OpenAI OR Alibaba_Qwen OR ByteDance_Seed) robotics physical AI research December 2026 arxiv
site:x.com (sergeylevine OR chelseabfinn OR shuran_song OR yuke_zhu OR karpathy OR ylecun) robotics manipulation reinforcement learning December 2026 paper
site:x.com "2612." "VLA" world model robot control arxiv.org/abs
(site:openreview.net OR site:roboticsproceedings.org OR site:jmlr.org OR site:neurips.cc) "autonomous driving" closed-loop evaluation causal planning after:2026-12-18
(site:waymo.com OR site:wayve.ai OR site:research.nvidia.com OR site:pi.website OR site:deepmind.google) policy world models real time controller December 2026 after:2026-12-18
(site:github.io OR site:github.com) "2612" "world action model" VLA latency real-time asynchronous action chunking after:2026-12-18
(site:github.com OR site:huggingface.co) awesome survey 4D driving scene reconstruction embodied manipulation failure benchmark after:2026-12-18
(site:zhihu.com OR site:xiaohongshu.com OR site:mp.weixin.qq.com) 具身智能 世界模型 闭环 仿真延迟 论文 2026年12月 after:2026-12-18
(site:arxiv.org OR site:openreview.net) "test-time training" memory RLVR long horizon embodied agent counterfactual after:2026-12-18
(site:seed.bytedance.com OR site:qwen.ai OR site:berkeley.edu OR site:stanford.edu) "robot" vision-language-action adaptation closed-loop policy after:2026-12-18
```

### 增量 arXiv 分类、定向与更新检索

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
