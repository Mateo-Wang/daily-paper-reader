# 2026-12-11 多源发现与初筛记录

## 检索与多源覆盖
- **arXiv API**（`cs.RO` / `cs.CV` / `cs.AI`；`cs.LG` 遇瞬时 `IncompleteRead`）：抓取去重后 326 篇未见候选，经 `src/daily_triage.py` 初筛命中 222 篇（含驾驶 19 篇、旧作 0 篇）。
- **Hugging Face Daily Papers**：API 拉取 2026-12-11 2 篇（2026-12-10 遇 `IncompleteRead`），并辅以在线检索补充 2026-12 热门 WAM/3D 驾驶线索。
- **企业/实验室官网与社区检索**：覆盖 Waymo、Wayve、NVIDIA、DeepMind 官方动态（Waymo-AMD 合作与 Swiss Re 2.2 亿英里安全报告、Wayve-Valeo L2++ 合作、NVIDIA Alpamayo/Halos 更新，属行业/公关动态，留作线索未入论文库）；X/Twitter 与小红书受限于登录与索引覆盖，仅作公开检索线索，未绕过反爬。

## 全文精读与闸门筛选（12 选 6）
- 全部 12 篇候选均下载完整 PDF 并提取 `.txt` 全文核验；三维打分中位数 **7.78**，≥8.5 占比 **16.7%**（2/12），≥9.0 为 **0**，零分数通胀警告。
- **入库（6 篇）**：`2612.15210` GeoAuto (8.68)、`2612.13933` Speculative Rendering (8.56)、`2612.15277` Steer-S1 (8.42)、`2612.13865` HARP (8.32)、`2612.14180` Out of Nowhere (8.18)、`2612.15093` RoboLive (8.08)。
- **闸门拒绝（6 篇，均低于 7.6 门槛）**：`2612.15177` Atom-0.5 (7.48)、`2612.14646` RoboEscape (7.42)、`2612.14682` PACE (7.38)、`2612.16123` IGAC (7.32)、`2612.15629` OOD-Aware Planning (7.16)、`2612.14212` Physical AI Coach (6.84)。
