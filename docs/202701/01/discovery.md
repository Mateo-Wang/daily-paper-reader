# 2027-01-01 论文发现与筛选记录

## 检索范围与待补查项

- 以北京时间 2027 年 1 月 1 日为选刊日。arXiv 的 9 个分类、10 个定向专题和 2 个修订查询均到达预设时间边界，另核对 cs.RO 与 cs.CV 公告。候选中最晚首发时间为 2026 年 12 月 30 日 18:59:49 UTC，不能据此推断元旦停刊。
- 公开检索补充 3 个编号。两份 Awesome 索引合计 498 个近期编号，六路机构 RSS 取得 1 条推送。同步检索会议、期刊、机构博客、项目页与社区。跨源追查的 2612.35153、2612.41454 和 2612.00657 已在精读库，2612.44403 和 2612.23828 经 --extra-ids 合并后确认已在历史遗珠，避免复记。旧版修订保留为原笔记线索。
- Hugging Face Daily 在 1 月 1 日返回 HTTP 400，12 月 28 至 31 日可读取，共 189 条。
- 批量补查 437 个编号，成功解析 436 个。12 月 30 日公告中的 2612.47097 仍未由批量接口解析，保留编号及公告日期供后续补查。
- 6 次 site:x.com 公开检索。4 条带日期的画像查询无命中，另 2 条返回过时个人页、回复页或趋势页，未见可归属原推的论文 ID。只说明本次索引覆盖，未访问登录后内容。 不能排除收录延迟。
- 小红书只返回招聘和帮助中心页面，知乎访谈和路线讨论仅用作线索。

## 复核与分层

去重后 3,164 篇，命中 2,053 篇。初筛 250 篇，追加复核 94 篇，共 344 篇。检查主排序前 50 篇、九轴各前 10 篇、19 条未匹配线索、177 条 HF 线索、3 项旧作修订及机构推送。

取得 24 篇全文，均为 arXiv v1，其中 2 篇于 12 月 29 日首发，22 篇于 12 月 30 日首发，按 UTC 计。全文由固定脚本抽取所有页。按正文、公式、实验、表格、局限和附录定向复核，未逐字核读全部476页或核对PDF图像。文本抽取可丢失上下标或列序。个人作者以arXiv列表为准，已对照首页及贡献者，Dobot首页仅见第一作者。 实验结果均据论文报告，未独立复现。

全量评分中位数 7.78，5 篇达到 8.5 分，无 9 分及以上论文，无评分警告。入选 16 篇，其中优先 6 篇、常规 10 篇。官方分层未产生候补。编辑将 8 篇已取得全文但未达到精读门槛的论文单独收进高质量候选库。

## 公开索引检索词

前 6 条限定 Twitter/X。第 1 至 4 条未返回结果，第 5 条返回个人及回复等页面，第 6 条返回趋势等页面。均未找到可归因的论文推文。后 9 条为其他公开来源。

1. `site:x.com ("autonomous driving" OR "driving world" OR "driving VLA" OR "NAVSIM" OR "Waymo" OR "Wayve") ("arxiv.org" OR "github.io" OR "paper" OR "release") after:2026-12-24 before:2027-01-02`
2. `site:x.com ("world action model" OR "world model" OR "VLA" OR "humanoid" OR "dexterous manipulation") ("arxiv.org" OR "github.io" OR "paper") after:2026-12-24 before:2027-01-02`
3. `site:x.com ("flow matching" OR "4D Gaussian" OR "VGGT" OR "test-time training" OR "RLVR" OR "GRPO") ("arxiv.org" OR "github.io") after:2026-12-24 before:2027-01-02`
4. `site:x.com (from:_akhaliq OR from:DrJimFan OR from:Waymo OR from:wayve_ai OR from:NVIDIAAI OR from:GoogleDeepMind OR from:physical_int OR from:OpenDriveLab) (arxiv OR paper OR model OR release) after:2026-12-24 before:2027-01-02`
5. `site:x.com (Tesla_AI OR Waabi_ai OR Figure_robot OR AIatMeta OR OpenAI OR Alibaba_Qwen OR ByteDance_Seed) robotics technical report December 2026`
6. `site:x.com (sergeylevine OR chelseabfinn OR yuke_zhu OR shuran_song OR karpathy OR ylecun) robot learning paper arxiv December 2026`
7. `site:arxiv.org autonomous driving world action model real-time latency VLA after:2026-12-27 before:2027-01-02`
8. `site:openreview.net OR site:proceedings.mlr.press 2026 robot policy asynchronous control inference delays closed loop`
9. `site:ieeexplore.ieee.org OR site:roboticsproceedings.org 2026 autonomous driving counterfactual evaluation closed loop`
10. `site:waymo.com OR site:wayve.ai OR site:research.nvidia.com driving world model December 2026 technical report`
11. `site:pi.website OR site:deepmind.google OR site:seed.bytedance.com December 2026 robot policy memory test time adaptation`
12. `site:github.com OR site:github.io world action model manipulation real time latency December 2026 arxiv 2612`
13. `site:xiaohongshu.com 2026 12月 具身智能 自动驾驶 世界动作模型 延迟 新论文`
14. `site:zhihu.com OR site:mp.weixin.qq.com 2026年12月 VLA 动作分块 失败 复现 综述`
15. `site:arxiv.org 3D geometry flow matching reinforcement learning verifiable rewards after:2026-12-25 before:2027-01-02`

## 原始来源追溯

- <https://seed.bytedance.com/en/blog/world-model-seedworld-launch> SeedWorld，2026-12-29。官网自报动作条件多步交互后做 RL，1× 到 64× 训练规模下真机成功率上升。发布页缺少对照协议细节，暂留线索。
- <https://ieeexplore.ieee.org/abstract/document/11741117> Time2Drive，IEEE 原页无法打开，12月28日遗珠已收。
- <https://wayve.ai/thinking/gaia-4/> GAIA-4，8月3日官网发布，作为驾驶世界模型背景。
- <https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/> Waymo World Model，2月6日官方文章，超窗背景。
- <https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/> Gemini Robotics 2.5，11月10日发布，超窗背景。
- <https://www.pi.website/blog/pi1> π1，12月16日发布，12月19日遗珠已收。
- <https://github.com/RCL-Robotics/Awesome-World-Action-Models> WAM Awesome 索引，仅用于发现和交叉检查。
- <https://proceedings.mlr.press/v306/huang26ca.html> Stable Asynchrony，PMLR 会议工作，面向语言模型异步 RL，缺少机器人执行延迟的直接证据。
