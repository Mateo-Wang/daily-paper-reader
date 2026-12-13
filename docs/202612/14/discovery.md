# 2026-12-14 多源发现与初筛记录

- **全量抓取与去重**：`daily_fetch.py` 完成 6 大 arXiv 分类（`cs.RO`/`cs.CL`/`eess.SY` 完整达截止窗）、9 轴跨分类定向查询（7 组全达截止窗）、核心主题 v2/v3 更新补扫、活跃 Awesome 仓库（321 篇近两月 ID）、5 大顶级实验室官方 RSS（DeepMind / Google Research / OpenAI / BAIR / NVIDIA Developer，26 篇）及 Twitter/X 线索合并，共得 **2,070** 篇未读候选。
- **覆盖边界与缺口如实记录**：本次抓取存在 7 项网络缺口——arXiv API 对 `cs.CV`（已翻 2 页至 12-09）、`cs.AI`（已翻 1 页至 12-10）、`cs.LG`（已翻 1 页至 12-09）深页请求发生 45 s 超时（上述日期前的近期论文已由昨日全量抓取与今日 7 组跨分类定向查询兜底）；`huggingface.co`（HF Daily/Trending 与 HF Blog RSS）在当前网络环境下出现 `SSL_ERROR_SYSCALL` 连接重置，故今日 HF 复核为 0。
- **固定初筛工具**：`daily_triage.py` 命中 1,534 篇，输出 250 篇候选清单（含驾驶 88 篇、旧作 25 篇、HF 复核 0 篇、X 线索 10 篇）。
- **Twitter/X 与多源社交覆盖**：执行 5 条 `site:x.com` 公开索引检索以及国际大厂官网（Waymo/Wayve/PI/NVIDIA/DeepMind/Seed/Qwen）与 OpenReview/知乎/小红书公开检索，提取 15 条 X 线索 arXiv ID（其中 10 篇未读进入 `x_watchlist`，4 篇 `2612.04896`/`2612.10187`/`2612.05206`/`2612.16918` 纳入全文核验，前 3 篇过闸入库）。受 X 登录墙与搜索索引延迟限制，仅覆盖公开索引可检索内容，未绕过登录或反爬；小红书未检索到可验证直链，NVIDIA Developer RSS 发现的 Halos SAFE 安全评测文章已归档至「高质量候选」。
- **全文核验与闸门结果**：在内存中并行提取 24 篇完整 PDF 正文（0 失败，未在仓库留存 `.pdf`/`.txt`），两两比较排序并按三维锚点校准后经 `codex_daily.assign_daily_tiers` 复算入库 **13 篇**（6 篇优先精读 + 7 篇常规精读，0 条分数通胀警告；全 24 篇中位数 7.77、≥8.5 占比 20.8%、≥9.0 为 0 篇），其余 11 篇高分遗珠连同 21 篇高潜力未精读候选（含 NVIDIA Halos SAFE）已一并归档至首页「高质量候选」板块。

## 入库精读（13 篇）
- **[2611.30007] One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding** — 总分 `8.78`（`priority_reading`）
- **[2611.29275] DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?** — 总分 `8.70`（`priority_reading`）
- **[2612.15069] Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models** — 总分 `8.64`（`priority_reading`）
- **[2612.07009] Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds** — 总分 `8.58`（`priority_reading`）
- **[2612.03732] AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT** — 总分 `8.50`（`priority_reading`）
- **[2611.25251] WEVO: World Model-Enabled VLA Optimization for Whole-Body Loco-Manipulation** — 总分 `8.44`（`priority_reading`）
- **[2612.04896] PAT: A Local Physical Agent That Teaches Its Own VLA** — 总分 `8.24`（`regular_intake`）
- **[2611.07939] WAM-Sim0.1: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation** — 总分 `8.16`（`regular_intake`）
- **[2611.38945] LandV: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture** — 总分 `8.08`（`regular_intake`）
- **[2612.10187] Acting Without Knowing: Multimodal Models Do Not Yet Understand the Consequences of Their Actions** — 总分 `8.00`（`regular_intake`）
- **[2611.19857] PanDWM: Panoramic 4D Driving World Models** — 总分 `7.88`（`regular_intake`）
- **[2612.06518] Beyond Visual Saliency: Physical Consistency-Guided Token Compression for Robust Vision-Language-Action Models** — 总分 `7.78`（`regular_intake`）
- **[2612.05206] Dual-Channel Human Intervention Learning and Variable Residual Authority for Frozen-VLA Residual RL** — 总分 `7.76`（`regular_intake`）

## 未过精读闸门但已沉淀至「高质量候选」的遗珠（11 篇）
- `[2611.20107]` SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving — 复算分 `7.58`（`below_intake_min_score(7.58<7.6)`）
- `[2612.08146]` OccCopy: History-Anchored Token Copying for Occupancy World Models — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.14495]` Hybrid Episodic-Recurrent Memory-Augmented Vision-Language-Action Models for Long-Horizon Manipulation — 复算分 `7.52`（`below_intake_min_score(7.52<7.6)`）
- `[2612.13170]` ActRefiner: Spatially Grounded Action Conditioning for Precise Action Following in World Models — 复算分 `7.5`（`below_intake_min_score(7.5<7.6)`）
- `[2612.09598]` Credit Where Credit Is Due: Milestone-Guided Reinforcement Learning for Vision-Language-Action Models — 复算分 `7.46`（`below_intake_min_score(7.46<7.6)`）
- `[2612.08135]` Waypoint-2: A Separable Causal Video World Model for Real-Time Streaming on Consumer Devices — 复算分 `7.36`（`below_intake_min_score(7.36<7.6)`）
- `[2612.05243]` StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting — 复算分 `7.34`（`below_intake_min_score(7.34<7.6)`）
- `[2612.16918]` MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos — 复算分 `7.32`（`below_intake_min_score(7.32<7.6)`）
- `[2612.08782]` TASC: Trajectory-Aware Spatiotemporally Coherent Scene Evolution in Plan-Conditioned Driving World Models — 复算分 `7.14`（`below_intake_min_score(7.14<7.6)`）
- `[2612.04460]` ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning — 复算分 `7.12`（`below_intake_min_score(7.12<7.6)`）
- `[2612.03209]` AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models — 复算分 `6.76`（`below_intake_min_score(6.76<7.6)`）

## 2026-12-14 补采与缺口清零记录（Run 2，02:30 CST）
- **覆盖缺口清零**：复跑 `daily_fetch.py` 全部成功（`gaps=0`），`cs.CV` / `cs.AI` / `cs.LG` 全量分页及 `huggingface.co`（HF Daily 5 天 + Trending 共 144 篇、HF Blog RSS）均已完整恢复，去重后未读候选增至 **2,939** 篇；`daily_triage.py` 命中 1,931 篇，输出 250 篇清单（驾驶 88、旧作 25、HF 复核 134、X 线索 11）。
- **Twitter/X 与多源线索补充**：追加执行 6 条公开索引检索（覆盖 `site:x.com` 驾驶/WAM/VLA/机器人方向、`arxiv.org/abs/2612` 公开索引、大厂官网与 OpenReview/知乎/小红书），`x_ids.json` 扩展至 22 条 arXiv ID（新增 `2612.15093`/`2612.15277`/`2612.16278`/`2612.14607`/`2612.10561`/`2612.12818`/`2612.07966` 等线索）；X 登录墙与检索收录延迟限制仍如实保留，未绕过登录或反爬。
- **全文核验权限边界与高质量候选沉淀**：拟对 22 篇新增高潜力候选做内存 PDF 全文提取时，自定义提取脚本的免沙箱执行被权限策略拒绝。严格遵守「无正文不得冒充全文精读入库」底线，本轮不新增精读条目（完整保留 Run 1 已核验的 13 篇精读笔记与累计状态），将本轮缺口清零后新发现的 17 篇高潜力未精读候选（含 `ForeseeDrive`、`ResWAM`、`DexWM-Bench`、`HumanoidDojo`、`WAM-Policy`、`EleNav`、`RoboDeliberator`、`RoboAct-WorldVLA`、`A Simple World Action Model`、`SAVER`、`STLoD-GS`、`ECOS`、`Code Any Shape`、`SAMTok-v2` 等）通过 `candidates_watchlist.py` 归档至 `docs/candidates/index.json`（当日高质量候选累计 49 篇）。
