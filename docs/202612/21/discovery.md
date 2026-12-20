# 2026-12-21 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、跨分类定向查询、5 天 HF Daily/Trending、活跃 Awesome 仓库、6 大顶级实验室官方 RSS（53 篇，0 错误）与 X/多源线索，共获 **2,352** 篇去重未读 arXiv 候选、`hf_daily.json` 139 篇、活跃 Awesome 仓库 421 篇。覆盖缺口共 11 项并已如实记录于审计文件：运行时刻 UTC 为 2026-12-20 18:45（周日），`huggingface.co/api/daily_papers?date=2026-12-21` 返回 HTTP 400（尚未发布），且 arXiv API 在完成 9 大分类全量分页与前 3 条定向查询后触发 429 速率限制（影响后 7 条定向查询、2 条更新查询与外部 ID 反查）。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/核心研究者账号执行了多条 `site:x.com` 与 `domain:x.com` 公开索引检索，并同步检索小红书与顶级实验室官网博客；全程严格遵守 X 登录墙、高级检索算子与小红书反爬边界，未绕过任何登录墙或验证码。从公开索引提取 7 条 arXiv 线索写入 `x_ids.json`（其中 4 条未见论文进入 `x_watchlist` 复核：`GoWAM` 经全文精读入库，`HOI2ROI`、`CommunityWeaver` 归档高质量候选，`RoboForcing` 已在前日复核归档；其余实验室官方博客如 NVIDIA OpenShell/NeMo Relay、OpenAI GPT-Live-1.2 与 Human Oversight、HF SmolSwarm、Google Research 数学证明发现同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 1,406 篇，输出 310 篇初筛清单（含驾驶 72 篇、旧作 0 篇、HF 复核 80 篇、X 线索 4 篇、待核线索 9 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表与实验室 RSS 后选出 24 篇全新的高潜力候选（避开近两日已复核落选条目），调用 `src/daily_fulltext.py` 在内存中并行提取 **24/24** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **15 篇**（6 篇优先精读 + 9 篇常规入库，0 条分数通胀警告；全 24 篇中位数 **7.76**、≥8.5 占比 **20.8%**、≥9.0 为 **0** 篇）。其余 **9 篇**遗珠连同 36 篇当日高价值候选（含实验室官方技术博客）共 **45 篇**归档至首页「高质量候选」板块。

## 入库精读（15 篇）
- **[2612.22137] GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space** — 总分 `8.78`（`priority_reading`）
- **[2612.18403] WorldMemory: Unifying Recall and Prediction in World Action Models** — 总分 `8.70`（`priority_reading`）
- **[2612.23407] Distributional Safety for Autonomous Driving via Neural Control Barrier Functions** — 总分 `8.64`（`priority_reading`）
- **[2612.23105] What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models** — 总分 `8.54`（`priority_reading`）
- **[2612.18007] σ-Shift: Rethinking Flow Initialization for One-Step Action Generation in World-Action Models** — 总分 `8.50`（`priority_reading`）
- **[2612.22925] GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors** — 总分 `8.42`（`priority_reading`）
- **[2612.28101] The Bend Is in the Data: LiDAR Beam Elevation Errors in Six Public Datasets, Estimated from Gravity** — 总分 `8.32`（`regular_intake`）
- **[2612.25945] LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving** — 总分 `8.18`（`regular_intake`）
- **[2612.22298] DynaFlow+: Unifying Humanoid Motion Tracking and Generation via Dynamics-Embedded Flow Matching** — 总分 `8.12`（`regular_intake`）
- **[2612.28335] Control-Aware Tokenization for Video World Models of Physical Interaction** — 总分 `8.00`（`regular_intake`）
- **[2612.24279] Agent-Guided Ensemble Planning: nuReasoning Challenge 2026 1st Place Solution** — 总分 `7.96`（`regular_intake`）
- **[2612.26754] Sampling-Based Motion Replanning for End-to-End Autonomous Driving** — 总分 `7.78`（`regular_intake`）
- **[2612.23627] Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering** — 总分 `7.74`（`regular_intake`）
- **[2612.28160] GoWAM: World Action Models with Subgoal Imagination** — 总分 `7.72`（`regular_intake`）
- **[2612.22782] KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners** — 总分 `7.64`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（9 篇）
- `[2612.18975]` Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2 — 复算分 `7.68`（`below_intake_min_field_fit(6.8<7.0)`）
- `[2612.26246]` HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.26417]` XR-Harness: Unified Embodiment Primitives for Physical Foundation Models — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.29272]` DexLoop: A Scalable, Generalizable, Asynchronous Learning System for Real-World Robot Post-Training — 复算分 `7.42`（`below_intake_min_score(7.42<7.6)`）
- `[2612.22331]` Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning — 复算分 `7.38`（`below_intake_min_score(7.38<7.6)`）
- `[2612.12304]` Never Stop Learning: Test-Time Reinforcement Learning for Vision-Language-Action Models — 复算分 `7.32`（`below_intake_min_score(7.32<7.6)`）
- `[2612.26338]` Fast Monitor, Slow Agent: Learning Phase-Aware Monitors for Robot Code Policies via Dynamically Stratified GRPO — 复算分 `7.26`（`below_intake_min_score(7.26<7.6)`）
- `[2612.28275]` SuperServo: How Can Precise System 0 Empower System 2 for Robotics? — 复算分 `7.08`（`below_intake_min_score(7.08<7.6)`）
- `[2612.24487]` Policy-Conditioned Future-Failure Monitoring for Learned Driving Policies in Vulnerable Road User Interactions — 复算分 `6.94`（`below_intake_min_score(6.94<7.6)`）
