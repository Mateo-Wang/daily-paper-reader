# 2026-12-26 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、10 条跨分类定向查询、2 条近 3 天更新查询、`cs.RO` 公告补检（583 条）与 `cs.CV` 公告补检（1,200 条）、4 天 HF Daily + Trending（221 篇）、活跃 Awesome 仓库（530 篇）、6 大顶级实验室官方 RSS（17 篇，0 错误）与外部 ID 反查（726/726 全部解析），共获 **4,390** 篇去重未读 arXiv 候选。唯一例行覆盖缺口已如实记录于当日审计：运行时刻 UTC 仍处 2026-12-25，导致 `huggingface.co/api/daily_papers?date=2026-12-26` 返回 HTTP 400。
- **Twitter/X 与多源检索及覆盖边界**：围绕 `x_social.seed_queries` 与重点实验室/研究者名单执行了 8 条 `site:x.com` 公开索引检索（其中 4 条因搜索引擎瞬时无摘要返回错误而简化重试，未绕过登录墙或验证码），并同步检索顶级实验室官网、OpenReview/GitHub Pages 与小红书公开索引（严格遵守 X `from:` 检索墙与小红书反爬边界）。从公开索引提取 `2612.15210`（GeoAuto）、`2612.11112`（ActionTTT）与 `2612.11989`（HumanoidDojo）写入 `x_ids.json`，其中未读条目 `2612.11989` 进入 `x_watchlist` 并完成全文核验（最终作为高质量遗珠归档至候选库）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,826 篇，输出 352 篇初筛清单（含新增复核 102 篇、待核线索 28 篇、驾驶 91 篇、旧作 25 篇、HF 复核 206 篇、X 线索 1 篇，并核对了 `revisions.json` 中的 2 篇修订 `2612.38396`/`2612.30404`）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表、待核线索与实验室 RSS 后选出 26 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **26/26** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **16 篇**（6 篇优先精读 + 10 篇常规入库，0 条分数通胀警告；全 26 篇中位数 **7.8**、≥8.5 占比 **19.2%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同当日其余 35 篇高价值候选与实验室官方技术博客一并归档至首页「高质量候选」板块。

## 入库精读（16 篇）
- **[2612.40796] ORIGIN-0: Embracing Action-Centric Physical AI Pretraining** — 总分 `8.88`（`priority_reading`）
- **[2612.41410] GeoPlan: Geometric Foundation Model as a Planner** — 总分 `8.84`（`priority_reading`）
- **[2612.41437] RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents** — 总分 `8.70`（`priority_reading`）
- **[2612.39884] SwiftRTC: Accelerating Real-Time Chunking in World Action Models Without Retraining** — 总分 `8.64`（`priority_reading`）
- **[2612.40603] GRAM: Geometric Relational Action Model for Robotic Manipulation** — 总分 `8.58`（`priority_reading`）
- **[2612.40339] Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes** — 总分 `8.42`（`priority_reading`）
- **[2612.40964] MoRA-World: A World Robots Can Practice In** — 总分 `8.36`（`regular_intake`）
- **[2612.40291] SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving** — 总分 `8.22`（`regular_intake`）
- **[2612.40749] What Drives On-Policy Self-Distillation? From Privileged Information to Epistemic Contrast** — 总分 `8.16`（`regular_intake`）
- **[2612.40660] SteerWBC: Precise and Steerable Whole-Body Control for Humanoids** — 总分 `8.16`（`regular_intake`）
- **[2612.41456] One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction** — 总分 `8.02`（`regular_intake`）
- **[2612.40194] VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB** — 总分 `7.94`（`regular_intake`）
- **[2612.40652] Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model** — 总分 `7.86`（`regular_intake`）
- **[2612.40741] R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation** — 总分 `7.74`（`regular_intake`）
- **[2612.40440] Contact Force on Demand: A Factored Diffusion Policy with Closed-Loop Compliant Execution** — 总分 `7.64`（`regular_intake`）
- **[2612.41273] Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections** — 总分 `7.62`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.40558]` SuTaR: Surrogate-Guided Tactile Residual Learning for Vision-Language-Action Models — 复算分 `7.56`（`recommendation_not_admitted`）
- `[2612.11989]` HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks — 复算分 `7.52`（`recommendation_not_admitted`）
- `[2612.40834]` WorldPACE: Physically Aligned Post-Training for Reliable World Modeling — 复算分 `7.48`（`recommendation_not_admitted`）
- `[2612.40948]` SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation — 复算分 `7.42`（`recommendation_not_admitted`）
- `[2612.41130]` FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction — 复算分 `7.34`（`recommendation_not_admitted`）
- `[2612.09675]` TopoKin: Multi-agent traffic simulation via topology-guided attention and kinematics-constrained tokenization — 复算分 `7.30`（`recommendation_not_admitted`）
- `[2612.37536]` Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents — 复算分 `7.06`（`recommendation_not_admitted`）
- `[2612.24487]` Policy-Conditioned Future-Failure Monitoring for Learned Driving Policies in Vulnerable Road User Interactions — 复算分 `7.02`（`recommendation_not_admitted`）
- `[2612.41084]` World2Code: Rethinking the Role of Video Diffusion in Code World Models — 复算分 `6.78`（`recommendation_not_admitted`）
- `[2612.40282]` Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving — 复算分 `6.76`（`recommendation_not_admitted`）
