# 2026-12-27 多源发现与初筛记录

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类、9 轴跨分类定向查询、v2/v3 更新补扫、5 天 HF Daily + Trending（172 篇）、活跃 Awesome 仓库、6 大实验室官方 RSS 及 Twitter/X 线索合并，共得 **4,085** 篇未读候选。
- **覆盖缺口如实记录**：因运行时刻为 UTC 2026-12-26 18:37（2026-12-27 UTC 尚未开启），`huggingface.co/api/daily_papers?date=2026-12-27` 返回 HTTP 400（`gaps=1`），其余 4 天 HF Daily 与 Trending 共 172 篇均完整拉回。
- **固定初筛工具**：`daily_triage.py` 命中 2,665 篇，输出 351 篇候选清单（含驾驶 91 篇、旧作 25 篇、HF 复核 159 篇、X 线索 1 篇 `2612.18396`）。
- **Twitter/X 与多源社交覆盖**：执行 4 条 `site:x.com` 公开索引检索及官方博客/OpenReview/知乎检索，追踪到 X 线索 `2612.18396`（Σ-0，已全文精读入库）。受 X 登录墙与索引延迟限制仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书无开放直链索引，未声称已覆盖。
- **全文核验与闸门结果**：经 `src/daily_fulltext.py` 在内存中提取 20 篇完整 PDF 正文至临时目录（不向仓库保存 `.pdf`/`.txt`），两两比较排序并按锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **12 篇**（6 篇优先精读 + 6 篇常规精读，20 篇中位数 7.78，≥8.5 占比 20.0%，0 条闸门警告），其余 8 篇遗珠连同 22 篇高潜力未精读候选（含 BAIR 博客）已一并沉淀至首页「高质量候选」板块。

## 入库精读（12 篇）
- **[2612.32028] PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials** — 总分 `8.80`（`priority_reading`）
- **[2612.32223] Act by Drawing: Robot Actions as Pixels for World Action Models** — 总分 `8.72`（`priority_reading`）
- **[2612.41130] FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction** — 总分 `8.60`（`priority_reading`）
- **[2612.36641] DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space** — 总分 `8.52`（`priority_reading`）
- **[2612.40948] SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation** — 总分 `8.44`（`priority_reading`）
- **[2612.18396] Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration** — 总分 `8.40`（`priority_reading`）
- **[2612.36557] Not All Rollouts Teach: Contrast and Consensus in Online RL for Video World Models** — 总分 `8.24`（`regular_intake`）
- **[2612.28074] UniPLM: Unified Physical Language Model for Autonomous Driving** — 总分 `8.16`（`regular_intake`）
- **[2612.41052] PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models** — 总分 `8.04`（`regular_intake`）
- **[2612.30622] TacMimic: Tactile-Aware World Model Is All You Need for Dexterous Hand-Object Tracking Control** — 总分 `7.84`（`regular_intake`）
- **[2612.31771] CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading** — 总分 `7.72`（`regular_intake`）
- **[2612.28983] Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction** — 总分 `7.68`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（8 篇）
- `[2612.32725]` WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.34448]` SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.37273]` LatentTrack: Structured Latent Reasoning for Embodied Visual Tracking — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.41450]` RSIBench: Can AI Agents Improve Their Own Harnesses? — 复算分 `7.4`（`below_intake_min_score(7.4<7.6)`）
- `[2612.29789]` DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.32974]` Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding — 复算分 `7.24`（`below_intake_min_score(7.24<7.6)`）
- `[2612.41084]` World2Code: Rethinking the Role of Video Diffusion in Code World Models — 复算分 `7.16`（`below_intake_min_score(7.16<7.6)`）
- `[2612.31674]` Learning Action-Conditioned World Model through Point Trajectory Forecasting — 复算分 `7.08`（`below_intake_min_score(7.08<7.6)`）
