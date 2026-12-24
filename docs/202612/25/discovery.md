# 2026-12-25 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、10 条跨分类定向查询、2 条近 3 天更新查询、`cs.RO` 公告补检（494 条）与 `cs.CV` 公告补检（1,047 条）、4 天 HF Daily + Trending（213 篇）、活跃 Awesome 仓库（530 篇）、6 大顶级实验室官方 RSS（21 篇，0 错误）与外部 ID 反查（605/605 全部解析），共获 **4,123** 篇去重未读 arXiv 候选。仅一处例行覆盖缺口已如实记录于当日审计：运行时刻 UTC 仍处 2026-12-24 导致 `huggingface.co/api/daily_papers?date=2026-12-25` 返回 HTTP 400。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/核心研究者账号执行了 6 条 `site:x.com` 公开索引检索（其中 3 条返回有效线索，3 条因搜索引擎瞬时无摘要返回错误而未绕过登录墙重试），并同步检索小红书、OpenReview/GitHub Pages 与顶级实验室官网博客；全程严格遵守 X 登录墙、高级 `from:` 检索算子限制与小红书反爬边界，未绕过任何登录墙或验证码。从公开索引提取 8 条 arXiv 线索写入 `x_ids.json`（4 条未见进入 `x_watchlist` 复核，其中 `BDM (2612.31969)` 经全文核验入库，`DiPA-WM (2612.29789)` 经全文核验作为遗珠归档，`HWAM (2610.12026)` 与 `DexTacWAM (2609.24976)` 同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,667 篇，输出 355 篇初筛清单（含新增复核 105 篇、待核线索 26 篇、驾驶 92 篇、旧作 25 篇、HF 复核 199 篇、X 线索 4 篇，并核对了 `revisions.json` 中的 3 篇修订 `2611.31240v2`/`2612.05381v2`/`2612.35592v2`）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表、待核线索与实验室 RSS 后选出 25 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **25/25** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **15 篇**（6 篇优先精读 + 9 篇常规入库，0 条分数通胀警告；全 25 篇中位数 **7.78**、≥8.5 占比 **20.0%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同当日其余高价值候选与实验室官方技术博客一并归档至首页「高质量候选」板块。

## 入库精读（15 篇）
- **[2612.38555] AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving** — 总分 `8.84`（`priority_reading`）
- **[2612.38632] Memor: Scaling Flexible Memory Decoding for Spatial Intelligence** — 总分 `8.76`（`priority_reading`）
- **[2612.37079] Parallelizing Flows for One-Pass Action Generation** — 总分 `8.72`（`priority_reading`）
- **[2612.38559] ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving** — 总分 `8.64`（`priority_reading`）
- **[2612.38396] Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation** — 总分 `8.52`（`priority_reading`）
- **[2612.35514] Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots** — 总分 `8.44`（`priority_reading`）
- **[2612.38306] WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model** — 总分 `8.34`（`regular_intake`）
- **[2612.39159] LatentBFM: A Latent-Predictive Behavioral Foundation Model for Zero-Shot Humanoid Whole-Body Control** — 总分 `8.24`（`regular_intake`）
- **[2612.38685] GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving** — 总分 `8.12`（`regular_intake`）
- **[2612.39582] Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks** — 总分 `8.02`（`regular_intake`）
- **[2612.38168] Diversity-Preserving RLVR via Information Projection** — 总分 `7.96`（`regular_intake`）
- **[2612.38163] Litchi: A Multiscale Agentic Simulator for Physical AI** — 总分 `7.88`（`regular_intake`）
- **[2612.31969] I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation** — 总分 `7.78`（`regular_intake`）
- **[2612.27577] FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving** — 总分 `7.72`（`regular_intake`）
- **[2612.37032] Touch-AoE: Joint Tactile and Geometric Modeling of Egocentric Hand Manipulation** — 总分 `7.62`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.31771]` CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading — 复算分 `7.58`（`below_intake_min_score(7.58<7.6)`）
- `[2612.37754]` EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.38437]` NUDGE: Efficient Structured Action Correction for Vision-Language-Action Models under Latency — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.37227]` Learning to Generalize across Visual Domains for Vision-Language-Action Models — 复算分 `7.50`（`below_intake_min_score(7.5<7.6)`）
- `[2612.38369]` HIVE: History-Initialized Visuomotor Evolution with a Compact Visual Bottleneck for Robotic Manipulation — 复算分 `7.48`（`below_intake_min_score(7.48<7.6)`）
- `[2612.29789]` DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling — 复算分 `7.46`（`below_intake_min_score(7.46<7.6)`）
- `[2612.39466]` Before the Question Arrives: Causal Evidence Budgeting for Streaming Video Understanding — 复算分 `7.44`（`below_intake_min_score(7.44<7.6)`）
- `[2612.30189]` CareDrive-V2: Single-Trajectory Refinement Across Driving Planners — 复算分 `7.40`（`below_intake_min_score(7.4<7.6)`）
- `[2612.28074]` UniPLM: Unified Physical Language Model for Autonomous Driving — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.38068]` WAM-Guard: Three Weak Signals Make a Stronger Failure Monitor for World Action Models — 复算分 `7.26`（`below_intake_min_score(7.26<7.6)`）
