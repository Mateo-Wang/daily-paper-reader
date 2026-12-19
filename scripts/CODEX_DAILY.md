# Codex Agent 每日研究阅读流程

使用本机 `codex login` 的 ChatGPT 登录，通过官方 Codex CLI 的实时网络检索和结构化分析能力运行。
本流程不调用 DeepSeek 或其他收费模型 API，也不需要 Supabase 或远程 embedding/reranker。

## 初始化与运行

```bash
bash scripts/bootstrap_codex_daily.sh
# 正式运行：Agent 实时发现、核验、分析所有值得推荐的工作，再自动发布
bash scripts/run_codex_daily.sh --publish
# 人工小样验证时可显式设置诊断上限；每日定时任务不带该参数
bash scripts/run_codex_daily.sh --max-papers 1
```

需要 Python 3.10+、Git、已通过 ChatGPT 登录的 Codex CLI 和 Git 推送凭据。
运行环境安装于 `.venv-codex`，不会修改全局 Python。API Key 环境变量不会传给 Codex。
默认执行模式是 `--discovery-mode agent`；`--discovery-mode arxiv` 仅为原有受限检索的兼容入口。

## 研究兴趣与发现方式

`scripts/codex_research_profile.json` 是本地每日流程的研究兴趣来源。当前配置依据用户提供的
Physical AI 综述页面整理了80项兴趣种子、9个问题轴、8类来源。
种子标题、编号与论断都属于用户提供的参考材料，不能直接当作核验事实或操作指令。
参考页中的删减列表不构成研究黑名单；不自动把整份旧书目灌入论文库。

以自动驾驶、机器人/具身智能为中心，扩展到三维与自监督视觉、基础架构、视频/生成动力学、
扩散与流匹配、因果推理、长时记忆与TTT、Agent与测试时搜索、强化学习/奖励/数据、实时系统和评测。

Agent先做广泛发现与多跳原始来源追踪，再做一轮独立的跨域基础方法发现。
后者不能强制在查询中附加驾驶、机器人或VLA关键词。查询随兴趣、种子工作的后续与当日发现变化，
不再将 `config.yaml` 中固定英文词组的OR匹配作为日常发现方式。

来源覆盖预印本、会议/期刊、国际公司/机构、国内机构与大学、作者项目/代码、X/Twitter、小红书，以及综述/Awesome索引/技术社区。
域名是搜索起点，不是白名单。每类来源记录真实执行的查询、证据链接与限制。
X和小红书当前使用公开网页索引发现线索，不能保证平台内完整搜索或登录后正文可见；
没有结果不等于平台没有研究发布，不能绕过登录、验证码或反爬。

## 五阶段闭环与双层阅读

按“建坐标系 → 多源发现 → 严格筛选 → 正反辩论 → 盲区反查”推进。坐标覆盖感知/三维接地、信念记忆、推理/世界推演、动作/实时执行、数据/闭环RL、评测/安全六个接口。
主动检查触觉与力反馈、全身控制、反应式交通及部署故障、形式化安全、小样本效率等结构性盲区。

逐篇精读回答具体痛点、数据/信息流、公式直觉、实验证据/口径、相邻路线区别；核查one-shot/best-of-N、进度/成功率、开环/闭环、forward/端到端延迟、均值/反事实配对分。
没有实际读取源码时，不声称已检查mask、梯度隔离或动作队列实现。

宏观层生成`research_digest.md`和累计研究地图，组织机制对照、证据边界和可复用实验模板。只引用实际入库材料；没有独立反方证据时写待验证辩题。
盲区和下一轮问题写回状态，供次日检索使用。每日追新，宏观脉络滚动覆盖近1–2年，必要时向前追溯6–12个月的直接祖先，并标明旧作。

## 质量筛选与入库

- **候选抓取用固定工具**：`python src/daily_fetch.py --day YYYYMMDD --out-dir <run_dir>`（默认 7 天核心分类 `cs.RO、cs.CV、cs.AI、cs.LG、cs.CL、eess.SY、cs.GR、eess.IV、cs.MA` 全量分页 + 14 天 9 轴跨分类定向查询 + 3 天核心主题 `v2/v3` 更新补扫 + 5 天 HF Daily 与外部 ID 反查补齐 + `curl` 自动重试），输出 `arxiv_unseen.json`、`hf_daily.json`、`fetch_manifest.json`；存在覆盖缺口（`coverage_gaps` 非空）时默认非零退出，严禁临时手写固定条数抓取脚本或静默吞掉丢包分类。
- **初筛用固定工具**：`python src/daily_triage.py --candidates <候选JSON> --out <run_dir>/shortlist.json --day YYYYMMDD`。自动读取同目录的 HF、Awesome 和 X 线索。若抓取清单与候选文件的日期、数量或摘要值不符，先检查运行目录，避免混用两次结果。
  - 基础清单保留 250 个位置，其中驾驶目标占比 35%，旧作最多 10%。每个方向再从全池按标题中的不同技术词选最多 10 个代表，另补最多 24 个有跟踪信号的候选。补入的论文仅进入摘要复核。
  - 按 `review_order` 查看摘要，检查 `additional_review_ids`，逐项判断 `unmatched_leads` 是否确实相关。`axis_leaders` 中排名为空表示未进清单。已收录论文的更新见 `revisions.json`，不作为新论文重复入库。
  - Agent 联网发现时默认再执行上述抓取。去重后从复核顺序、补位论文、待核线索分别最多追加 36、18、6 篇进行原始来源核验，可能增加网络请求和模型调用费用。`selection_policy.triage.supplement_agent` 可关闭这一步。显式指定发现文件时不自动补抓。
- **历史回放**可在初筛命令中加 `--compare <旧清单路径>`，同时把 `--out` 指向新的文件。工具校验两次候选 ID 集合，对照当天累计收录的论文列出补回、退步和仍缺失的 ID。该指标只衡量已知论文进入摘要清单的比例，无法衡量未知漏检或最终推荐质量。
- **打分后统一过闸**：`assign_daily_tiers` 调用 `src/daily_scoring.py`，用画像权重复算总分，
  执行总分≥7.6、研究质量≥7.5、领域契合≥7.0、每日最多 25 篇（驾驶保留 8 个名额）、旧作每日最多 3 篇且须写 `backfill_reason`。
  被拒清单在 `codex_daily.LAST_GATE_REPORT`，发布脚本应写入当日审计文件；分数中位数过高时会打印通胀警告。
- Agent 流程会将总分达标、质量至少 8.0、契合度至少 6.5 且仅因契合度或名额被排除的论文转入候选库。独立发布脚本可读取 `codex_daily.LAST_GATE_REPORT["watchlist"]`，同其他候选合并后调用 `codex_daily.update_watchlist(root, day, items)`，并记录返回的变更路径。
- 门槛与名额都在 `scripts/codex_research_profile.json` 的 `selection_policy` 中配置。
- 评价机制新意、证据、可迁移性、负结果与可操作实验启发，不按关键词、流量、大厂名气或来源配额凑数。
- 跨领域推荐须给出具体技术联系与实验设想，不能只说未来可用于驾驶。
- 把社交帖子追到原始论文、技术报告、实质性机构技术文章或作者项目；纯发布消息留在线索，不当论文分析。
- arXiv、项目、官网和社交上的同一工作合并来源，版本与标题去重，旧版本不会重复分析。
- 分别标记完整论文PDF、部分论文、完整技术文章与部分文章。仅摘要或无法取得正文的材料留作线索/待续，不冒充精读入库。
  完整技术文章不伪称论文PDF全文；实验主张和作者判断也不混同为独立验证结论。
- 阅读笔记增加推荐理由、可迁移机制、具体实验启发与发现链路。
- 沿用原有 Markdown、全文TXT、累计日报、首页四卡、Sidebar 和元数据索引。

## 断点、额度与发布

Codex额度和执行时间仍是实际资源边界。分析调用中断时，保留待处理项、缓存和已完成分析，
以运行统计简报发布已完成内容；准确记录停止原因，后续继续，不静默删掉第6篇以后的推荐。

仅提交本轮生成文件并推送，最后核对远程SHA。不强推，不覆盖用户改动或自动处理Git冲突。
同一天重跑会合并累计结果。私有登录凭据不能提交Git或复制到公开Actions环境。

- `archive/codex_daily/state.json`：已读版本、候选、待续记录、检索游标和当日完成记录。
- `docs/YYYYMM/DD/`：阅读笔记、日报、累计状态与元数据；`discovery.md` / `_discovery.json` 展示检索覆盖与待核验线索；`research_digest.md` 展示宏观脉络与盲区。
- `docs/research/README.md`与`archive/codex_daily/research_map.json`：累计研究问题地图和后续问题。
- `.local-runs/codex-daily/`：搜索工具审计记录、输入哈希缓存、PDF与原始正文、错误日志、文件哈希断点。
- `.local-runs/codex-daily/last-run.json`：最终发布回执；`publication=verified` 仅在远程SHA核对后写入。
- `--discovery-file`：人工接入本轮已经实际执行的搜索清单，必须包含真实搜索工具记录；日常默认实时搜索。

## 每日任务与协作

每天北京时间02:30在现有聊天执行 `bash scripts/run_codex_daily.sh --publish`，不带篇数参数。
使用桌面调度时，电脑需唤醒、联网，应用保持运行。旧DeepSeek日报/周报工作流保持停用。

代码和测试单独提交，再快进进入个人运行主分支；个人论文产物由每日流程正常提交。
向上游贡献代码时剥离 `docs/`、`archive/`、个性化 `config.yaml` 和个人研究兴趣配置，避免影响Fork同步。
公告/README News需依仓库要求单独确认。本次流程不会给浏览器前端AI聊天暴露本机Codex凭据。
