# 2026-12-31 论文发现与筛选记录

## 检索范围与待补查项

- 以北京时间 12 月 31 日为筛选日期。arXiv 的 9 个分类、10 个定向专题和 2 个修订查询均到达预设时间边界，另核对 cs.RO 与 cs.CV 公告。候选中最晚提交时间为 12 月 29 日 18:59:57 UTC。
- 公开检索补充 9 个外部编号，其中 3 个历史已见。Awesome 索引汇总 671 个近期编号，六路机构 RSS 取得 1 条推送。同步检索会议、期刊、机构博客、项目页与社区。
- Hugging Face Daily 12 月 31 日接口返回 HTTP 400，12 月 27 至 30 日可读取，共 136 条。当天接口缺口仍在。
- 批量补查 588 个编号，成功解析 587 个。12 月 30 日公告中的 2612.47097 未由批量接口解析。单独访问 https://arxiv.org/abs/2612.47097 核验题名 SlumMapVisionBR: A Dataset for Mapping Slums with Medium-Resolution Satellite Imagery，主题与本轮研究轴较远，未纳入精读。保留 pending_recheck 中的编号和公告日期，供后续批量补查。
- Twitter/X 公开索引共 10 条检索。仅搜索公开索引。1 次出现趋势聚合页，1 次指向帮助或平台内容，其他批次零命中。无论文推文可归因，不能排除收录延迟和登录限制。未访问登录墙。 未取得可归因的推文链接或 arXiv 编号。
- 小红书独立检索只见开发与商业文档，跨站批次有知乎线索，无可核验的小红书研究笔记。索引不是平台全量。GitHub 核验只涉及页面与文件清单，未实测代码。

## 复核与分层

去重后 3,135 篇，命中 2,135 篇。初筛 250 篇，追加复核 95 篇。检查前 50 篇、九轴各前 10 篇、21 条未匹配线索、127 条 HF 线索、4 项旧作修订及机构推送。

核验 21 篇全文，共 408 页。全量评分中位数 7.8，5 篇达到 8.5 分，无 9 分及以上论文，无评分警告。入选 16 篇，其中优先 6 篇、常规 10 篇。官方闸门未选出候补。编辑另收 44 条候选，含 5 条已核全文但未入选精读的工作及 39 条摘要线索。

MixWorld（2612.47093）第三作者按论文首页记为 Samuel M. Bateman。摘要页与 Atom 记录的姓氏少了末尾的 n。

## 公开索引检索词

以下按实际发出顺序列出 26 条检索词，其中 10 条限定 Twitter/X。合批返回的链接只在批次层面归因。

1. `site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release")`
2. `site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper")`
3. `site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io")`
4. `site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release)`
5. `site:x.com (from:Tesla_AI OR from:Waabi_ai OR from:Figure_robot OR from:AIatMeta OR from:OpenAI OR from:Alibaba_Qwen OR from:ByteDance_Seed) (robotics OR driving OR world model) paper December 2026`
6. `site:x.com (from:karpathy OR from:ylecun OR from:sergeylevine OR from:chelseabfinn OR from:shuran_song OR from:yuke_zhu) robot learning arxiv December 2026`
7. `site:arxiv.org/abs/2612 autonomous driving closed loop planning driving world model NAVSIM December 29 2026`
8. `site:arxiv.org/abs/2612 robot manipulation world action models VLA dexterity December 29 2026`
9. `site:openreview.net 2026 VLA execution latency asynchronous real-time action chunking robot`
10. `site:proceedings.mlr.press 2026 reinforcement learning failure data robotics reward policy`
11. `site:jmlr.org 2026 test time training memory adaptation agents`
12. `site:waymo.com OR site:wayve.ai 2026 December driving simulator closed loop evaluation counterfactual`
13. `site:pi.website OR site:research.nvidia.com December 2026 robot world action model latency VLA`
14. `site:seed.bytedance.com OR site:qwen.ai OR site:stanford.edu robotics 3D spatial representation vision action December 2026`
15. `site:github.com 2026 December awesome world action models driving trajectory video generation JEPA`
16. `site:github.io robot policy action reasoning alignment intervention VLA causality December 2026`
17. `site:xiaohongshu.com 2026年12月 自动驾驶 世界动作模型 具身智能 论文`
18. `site:zhihu.com 2026年12月 VLA 世界动作模型 综述 闭环评测 复现`
19. `site:x.com "2612." "robot" arxiv VLA December 2026`
20. `site:x.com "2612." driving world model NAVSIM arxiv`
21. `site:xiaohongshu.com 具身智能 VLA 真机 延迟 世界模型 论文 after:2026-12-20`
22. `site:github.com "world action models" awesome WAM December 2026 real-time`
23. `site:jmlr.org 2026 memory test-time adaptation online learning robotics`
24. `site:openreview.net "robot" "latency" asynchronous action chunks`
25. `site:x.com/sergeylevine robot paper arxiv December 2026`
26. `site:x.com/_akhaliq "arxiv.org" "VLA" after:2026-12-20`

## 原始来源追溯

- <https://seed.bytedance.com/en/blog/world-model-seedworld-launch> SeedWorld 2026-12-29，已补核上日未打开的字节官网。以 VLA 动作驱动模型滚动采样，用轨迹做 RL，报告 1× 至 64× 训练规模的真机趋势。无统一试次与细粒度消融，仅作机构自报。
- <https://research.nvidia.com/labs/gear/gr00t-2/> GR00T 2 11 月项目，联合视频与动作，先前已发现。发布预告不作代码可用性证明。
- <https://wayve.ai/thinking/gaia-4/> GAIA-4 8 月驾驶闭环仿真背景，前日已记录。
- <https://proceedings.mlr.press/v306/tian26o.html> ICML 2026 立场文章，失败行为对具身奖励数据的意义，非新实验。
- <https://choiszt.github.io/context-for-vla/> 规划器与 VLA 条件接口，已在 12/21 收录 2612.23105。
- <https://github.com/AFARI-Research/WA-JEPA> 知乎追溯至 AFARI 官方 WA-JEPA 源码仓库，2608.20974 走 extra-ids，未运行。
- <https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/> Waymo 2 月相机与激光雷达可控仿真，前日已发现。
- <https://research.nvidia.com/labs/lpr/vflash/> VFlash 官方介绍并行视觉基元，先前路线背景。
- <https://www.jmlr.org/papers/v27/25-0903.html> JMLR 序列模型中的测试时回归，联想记忆背景。
- <https://github.com/OpenWAM-Official/OpenWAM> OpenWAM 官方仓库自述 9 月已发布，聚合站更新不作首发。
- <https://pi.website/research/real_time_chunking> PI 原页未能打开，不采信。
