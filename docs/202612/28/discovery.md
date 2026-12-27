# 2026-12-28 多源发现与初筛记录

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类、9 轴跨分类定向查询、v2/v3 更新补扫、5 天 HF Daily + Trending（128 篇）、活跃 Awesome 仓库、6 大实验室官方 RSS 及 Twitter/X 线索合并，共得 **3,431** 篇未读候选。
- **覆盖缺口如实记录**：因运行时刻为 UTC 2026-12-27 19:00（2026-12-28 UTC 尚未开启），`huggingface.co/api/daily_papers?date=2026-12-28` 返回 HTTP 400（`gaps=1`），其余 4 天 HF Daily 与 Trending 共 128 篇均完整拉回。
- **固定初筛工具**：`daily_triage.py` 命中 2,298 篇，输出 352 篇候选清单（含驾驶 90 篇、旧作 25 篇、HF 复核 116 篇、新增复核 102 篇）。
- **Twitter/X 与多源社交覆盖**：执行 4 条 `site:x.com` 公开索引检索及官方博客（Waymo/Wayve/Physical Intelligence/NVIDIA/ByteDance Seed/OpenAI）/OpenReview/知乎检索，追踪到 Waymo World Model、Wayve LSE、Physical Intelligence π1、NVIDIA NeurIPS 开源权重及 OpenAI Animating Worlds 等实验室动态。受 X 登录墙与索引延迟限制仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书无开放直链索引，未声称已覆盖。
- **全文核验与闸门结果**：经 `src/daily_fulltext.py` 在内存中提取 20 篇完整 PDF 正文至临时目录（不向仓库保存 `.pdf`/`.txt`），两两比较排序并按锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **12 篇**（6 篇优先精读 + 6 篇常规精读，20 篇中位数 7.78，≥8.5 占比 20.0%，0 条闸门警告），其余 8 篇遗珠连同 22 篇高潜力未精读候选（含 OpenAI 官方博客）已一并沉淀至首页「高质量候选」板块。

## 入库精读（12 篇）
- **[2612.40198] Everett: Exact and Efficient State Restoration for Autoregressive World Models** — 总分 `8.66`（`priority_reading`）
- **[2612.30565] NaviWAM: Coupled World-Action Prediction for Embodied Navigation** — 总分 `8.62`（`priority_reading`）
- **[2612.28461] GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving** — 总分 `8.56`（`priority_reading`）
- **[2612.32725] WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control** — 总分 `8.52`（`priority_reading`）
- **[2612.29206] Tail2Drive: A Collaborative Benchmark for Long-Tail Driving** — 总分 `8.46`（`priority_reading`）
- **[2612.19717] KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees** — 总分 `8.42`（`priority_reading`）
- **[2612.36944] VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction** — 总分 `8.14`（`regular_intake`）
- **[2612.34562] PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport** — 总分 `8.08`（`regular_intake`）
- **[2612.28590] RoboForcing: Streaming Action-Conditioned World Models across Embodiments** — 总分 `7.94`（`regular_intake`）
- **[2612.34448] SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes** — 总分 `7.82`（`regular_intake`）
- **[2612.33148] Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators** — 总分 `7.74`（`regular_intake`）
- **[2612.29789] DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling** — 总分 `7.70`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（8 篇）
- `[2612.29959]` CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.20007]` ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving — 复算分 `7.5`（`below_intake_min_score(7.5<7.6)`）
- `[2612.37536]` Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents — 复算分 `7.5`（`below_intake_min_score(7.5<7.6)`）
- `[2612.23374]` Argonaut: Evidence-Aware Multimodal Scenario Mining for Autonomous Driving — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.40282]` Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving — 复算分 `7.4`（`below_intake_min_score(7.4<7.6)`）
- `[2612.19314]` Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.31674]` Learning Action-Conditioned World Model through Point Trajectory Forecasting — 复算分 `7.3`（`below_intake_min_score(7.3<7.6)`）
- `[2612.30189]` CareDrive-V2: Single-Trajectory Refinement Across Driving Planners — 复算分 `7.24`（`below_intake_min_score(7.24<7.6)`）
