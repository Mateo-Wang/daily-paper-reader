# 2026-12-23 多源发现与初筛记录

- **全量抓取与去重**：运行 `src/daily_fetch.py` 完整扫描 9 大 arXiv 分类（`cs.RO`/`cs.CV`/`cs.AI`/`cs.LG`/`cs.CL`/`eess.SY`/`cs.GR`/`eess.IV`/`cs.MA`，全部完整抵达 7 天截止窗口，0 失败）、10 条跨分类定向查询、2 条近 3 天更新查询、`cs.RO`/`cs.CV` 公告补检（共 496+1,103 条）、5 天 HF Daily/Trending、活跃 Awesome 仓库（421 篇）、6 大顶级实验室官方 RSS（41 篇，0 错误）与外部 ID 反查（546/546 全部解析），共获 **4,131** 篇去重未读 arXiv 候选、`hf_daily.json` 129 篇。唯一覆盖缺口为运行时刻 UTC 仍处 2026-12-22，`huggingface.co/api/daily_papers?date=2026-12-23` 返回 HTTP 400（尚未发布），已如实记录于当日审计文件。
- **社交平台与覆盖边界如实记录**：围绕 `x_social.seed_queries` 与重点实验室/核心研究者账号执行了 6 条 `site:x.com` 公开索引检索，并同步检索小红书、OpenReview 与顶级实验室官网博客；全程严格遵守 X 登录墙、高级 `from:` 检索算子限制与小红书反爬边界，未绕过任何登录墙或验证码。从公开索引提取 5 条 arXiv 线索写入 `x_ids.json`（4 条未见论文进入 `x_watchlist` 复核，其中 `DexWLA` 经全文核验入选精读，其余 3 篇同步归档高质量候选；实验室官方博客如 BAIR Population Serving、BAIR Hardening Neural Networks for Space、DeepMind Real-time Security Oversight、NVIDIA/HF Microduck 与 LiquidAI LFM3-DFlash2 同步归档高质量候选）。
- **固定初筛工具**：`src/daily_triage.py` 命中 2,641 篇，输出 352 篇初筛清单（含新增复核 102 篇、待核线索 34 篇、驾驶 91 篇、旧作 25 篇、HF 复核 120 篇、X 线索 4 篇）。
- **全文核验与闸门结果**：通览 shortlist 前 50、9 轴 Top-10、X 复核表、HF 复核表、待核线索与实验室 RSS 后选出 25 篇高潜力候选，调用 `src/daily_fulltext.py` 在内存中并行提取 **25/25** 篇完整 PDF 正文（0 失败，仓库与 `docs/` 不留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **15 篇**（6 篇优先精读 + 9 篇常规入库，0 条分数通胀警告；全 25 篇中位数 **7.80**、≥8.5 占比 **20.0%**、≥9.0 为 **0** 篇）。其余 **10 篇**遗珠连同 30 篇当日高价值候选（含实验室官方技术博客）共 **40 篇**归档至首页「高质量候选」板块。

## 入库精读（15 篇）
- **[2612.34088] Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving** — 总分 `8.76`（`priority_reading`）
- **[2612.32619] SlotWorld: A Fast Object-Centric World Model for Robot Learning** — 总分 `8.72`（`priority_reading`）
- **[2612.31971] Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF** — 总分 `8.66`（`priority_reading`）
- **[2612.30369] Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More** — 总分 `8.58`（`priority_reading`）
- **[2612.34891] FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents** — 总分 `8.50`（`priority_reading`）
- **[2612.35054] Action Error Is Not Consequence: Closed-Loop Memory Allocation for Vision-Language-Action Policies** — 总分 `8.40`（`priority_reading`）
- **[2612.33998] Where Thought Meets the World: Anatomy of Embodied Agent Harnesses** — 总分 `8.28`（`regular_intake`）
- **[2612.35153] REARVIEW: A Memory-Augmented World-Action Model with Key-Moment Lookahead for Humanoid Whole-Body Manipulation** — 总分 `8.18`（`regular_intake`）
- **[2612.35513] Driving-LRM: 4D Large Reconstruction Model for Driving Scenes** — 总分 `8.08`（`regular_intake`）
- **[2612.32227] Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction** — 总分 `7.96`（`regular_intake`）
- **[2612.35449] DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation** — 总分 `7.90`（`regular_intake`）
- **[2612.34257] Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence** — 总分 `7.86`（`regular_intake`）
- **[2612.34811] LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents** — 总分 `7.80`（`regular_intake`）
- **[2612.34715] Do World Models Help Vision Language Models Anticipate Driving Risks** — 总分 `7.72`（`regular_intake`）
- **[2612.34776] AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving** — 总分 `7.64`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（10 篇）
- `[2612.32448]` Reasoning under a cover text: the "last-loop" memory of a looped transformer can make its chain of thought silent about its computation — 复算分 `7.56`（`below_intake_min_score(7.56<7.6)`）
- `[2612.35168]` When Visual Signals Fade: Detecting Failures in Vision-Language-Action Models — 复算分 `7.54`（`below_intake_min_score(7.54<7.6)`）
- `[2612.35146]` Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents — 复算分 `7.50`（`below_intake_min_score(7.5<7.6)`）
- `[2612.27170]` You Only Denoise Once: $L_1$ Fine-Tuning for One-Step Action Prediction in World Action Models — 复算分 `7.46`（`below_intake_min_score(7.46<7.6)`）
- `[2612.22378]` MRAS-WM: Test-Time Adaptation of Frozen World Models for Predictive Action Selection — 复算分 `7.40`（`below_intake_min_score(7.4<7.6)`）
- `[2612.21380]` DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.32725]` WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control — 复算分 `7.30`（`below_intake_min_score(7.3<7.6)`）
- `[2612.23959]` ParkFlow: Stabilization-Aware Flow Matching for End-to-End Autonomous Parking — 复算分 `7.04`（`below_intake_min_score(7.04<7.6)`）
- `[2612.35065]` DyFlow: Learning Motion-aware Representations for Vision-Language-Action Flow Policies — 复算分 `6.86`（`below_intake_min_score(6.86<7.6)`）
- `[2612.32028]` PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials — 复算分 `6.60`（`below_intake_min_score(6.6<7.6)`）
