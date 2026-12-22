# 2026-12-22 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、10 条跨分类定向查询、2 条近 3 天更新查询、`cs.RO`/`cs.CV` 公告补检、5 天 HF Daily/Trending、活跃 Awesome 仓库（421 篇）、6 大顶级实验室官方 RSS（45 篇，0 错误）与外部 ID 反查（502/502 全部解析），共获 **3,313** 篇去重未读 arXiv 候选、`hf_daily.json` 129 篇。唯一覆盖缺口为运行时刻 UTC 仍处 2026-12-21，`huggingface.co/api/daily_papers?date=2026-12-22` 返回 HTTP 400（尚未发布），已如实记录于当日审计文件。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/核心研究者账号执行了多条 `site:x.com` 与 `domain:x.com` 公开索引检索，并同步检索小红书与顶级实验室官网博客；全程严格遵守 X 登录墙、高级检索算子与小红书反爬边界，未绕过任何登录墙或验证码。从公开索引提取 7 条 arXiv 线索写入 `x_ids.json`（5 条未见论文进入 `x_watchlist` 复核，`SphereShift-JEPA` 经全文核验后因室内低分辨率领域契合度不足归档高质量候选，`LinearSpec` 同步归档高质量候选；实验室官方博客如 NVIDIA Microduck、Liquid AI LFM3-DFlash2、Torch-TensorRT-RTX、HF Qwen4 Harness、OpenAI Voyager 同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,211 篇，输出 349 篇初筛清单（含新增复核 99 篇、待核线索 32 篇、驾驶 90 篇、旧作 25 篇、HF 复核 116 篇、X 线索 5 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表、待核线索与实验室 RSS 后选出 25 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **25/25** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **15 篇**（6 篇优先精读 + 9 篇常规入库，0 条分数通胀警告；全 25 篇中位数 **7.76**、≥8.5 占比 **20.0%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 35 篇当日高价值候选（含实验室官方技术博客）共 **45 篇**归档至首页「高质量候选」板块。

## 入库精读（15 篇）
- **[2612.29375] WAMology: What Matters in World Action Modeling** — 总分 `8.84`（`priority_reading`）
- **[2612.30211] R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs** — 总分 `8.72`（`priority_reading`）
- **[2612.29867] Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models** — 总分 `8.64`（`priority_reading`）
- **[2612.30404] CueKernel: Ahead-of-Time Scheduling for Real-Time Action-Conditioned World Models** — 总分 `8.56`（`priority_reading`）
- **[2612.30659] Can Action-Free Vision Mislead World-Action Models?** — 总分 `8.52`（`priority_reading`）
- **[2612.29704] SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving** — 总分 `8.48`（`priority_reading`）
- **[2612.28003] KART: Key-Value Adapter for Rig Transfer to Generalize a Driving VLA Across Vehicle Platforms** — 总分 `8.36`（`regular_intake`）
- **[2612.30683] Do World-Action Models Need Dense World Context? Progressive Sparse Forcing for Action DiTs** — 总分 `8.28`（`regular_intake`）
- **[2612.29585] Measuring the Model, Not the Drive: How Well Do Open-Loop Metrics Predict Closed-Loop Driving Robustness under Visual Degradations?** — 总分 `8.26`（`regular_intake`）
- **[2612.31363] Delta3R: Delta Memory for Streaming 3D Reconstruction** — 总分 `8.20`（`regular_intake`）
- **[2612.30380] Executable but Not Composable: Diagnosing Compositional Generalization Failures in Vision-Language-Action Models** — 总分 `7.92`（`regular_intake`）
- **[2612.30158] Harnessing Frontier Models for Closed-Loop Driving** — 总分 `7.90`（`regular_intake`）
- **[2612.27727] RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig** — 总分 `7.76`（`regular_intake`）
- **[2612.30630] Solis: Streaming Unified World Models for Robotic Interaction** — 总分 `7.72`（`regular_intake`）
- **[2612.30758] WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention** — 总分 `7.68`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.30686]` Flow-GRO: A Conditioned-Source Action Head for Flow-Matching Vision-Language-Action Models — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2612.30218]` Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.31328]` SOLO: Self-Supervised On-Policy RL from Offline Agent Interactions — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.29141]` Spec-WAM: Efficient World-Action Models with Feedback-Grounded Speculative Inference — 复算分 `7.50`（`below_intake_min_score(7.5<7.6)`）
- `[2612.31359]` Mimic-Free Humanoid Loco-Manipulation via Agentic Reset Synthesis — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.28074]` UniPLM: Unified Physical Language Model for Autonomous Driving — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.28590]` RoboForcing: Streaming Action-Conditioned World Models across Embodiments — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.30528]` ReCo: Reactivating and Consolidating Skill Engrams for Continual Vision-Language-Action Learning — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.24306]` SphereShift-JEPA: Difficulty-Guided Spherical Mask Shifting for Panoramic Representation Learning — 复算分 `7.26`（`below_intake_min_score(7.26<7.6)`）
- `[2612.30189]` CareDrive-V2: Single-Trajectory Refinement Across Driving Planners — 复算分 `7.16`（`below_intake_min_score(7.16<7.6)`）
