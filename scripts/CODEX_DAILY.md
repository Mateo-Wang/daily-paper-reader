# Codex 订阅版每日论文流程

使用本机 `codex login` 的 ChatGPT 登录状态，通过官方 `codex exec` 分析论文。
本流程不调用 DeepSeek，也不需要 OpenAI API Key、Supabase 或远程 embedding/reranker。
Codex 使用量受当前账户额度限制，额度不足会终止并保留断点。

## 初始化与运行

```bash
bash scripts/bootstrap_codex_daily.sh
# 先只生成本地结果
bash scripts/run_codex_daily.sh --max-papers 1
# 正式每日运行：默认最多5篇，发布到个人仓库的 main
bash scripts/run_codex_daily.sh --publish
```

需要 Python 3.10+、Git、已通过 ChatGPT 登录的 Codex CLI，及 Git 推送凭据。
`bootstrap_codex_daily.sh` 安装独立 `.venv-codex`；不修改全局 Python。
可用 `--model` 选择账号可用模型；默认由 Codex CLI 选择。API Key 环境变量不会传给 Codex。

## 每日流程

1. 从 `config.yaml` 中启用的 arXiv 订阅读取关键词与研究意图。
2. 检索 arXiv 的标题/摘要，按更新时间增量抓取并重叠一天；首次回溯9天。
   首次发布时间、更新时间、版本分别保留；相同或更旧版本不会重复分析。
3. Codex 根据标题/摘要分批评分。低于7分不入选，其他候选跨天结转。
4. 每天北京时间日期下累计最多5篇；下载PDF并逐页提取全文，生成中文分析。
5. 全文/部分全文/仅摘要分别标记。仅全文分析归入精读；其他归入速读，不能伪称读完全文。
6. 复用原项目渲染器生成论文Markdown、全文TXT、累计日报、首页四卡、侧边栏和元数据索引。
7. 仅提交本轮生成列表内文件并推送，最后核对远程提交SHA。不强推，不自动处理冲突。

论文详情保留现有YAML元信息并增加 `analysis_backend`、`evidence_level`、`source_url` 等依据字段。
分析要求区分作者主张与评论，对关键数值注明PDF页码/章节/表号，未说明的信息不能补写。

## 文件与断点

- `docs/YYYYMM/DD/`：论文、日报、`_daily_state.json`、`papers.meta.json`。
- `archive/codex_daily/state.json`：检索游标、已读版本、待处理论文、当日分析记录。
- `archive/codex_daily/YYYYMMDD.json`：可提交的运行统计；不包含自指的提交SHA。
- `.local-runs/codex-daily/`：输入哈希缓存、PDF、断点文件哈希、错误日志、最终发布回执。
- `.local-runs/codex-daily/last-run.json`：只有远程SHA核对通过后才记录 `publication=verified`。

调用结果按输入与Schema缓存。中断后重新执行相同命令可复用结果；文件哈希与断点一致时才允许
恢复未提交的运行产物。检测到个人改动或远程冲突会退出，保留文件供处理。
检索异常、分页异常或筛选漏项不会推进抓取游标。

## 定时与仓库协作

已选择每天北京时间02:30，方向为现有自动驾驶、机器人/具身智能订阅，最多5篇/天。
由Codex应用的任务管理功能配置，不另装系统cron。应用调度时电脑及应用需保持运行、网络可用。
任务执行命令是 `bash scripts/run_codex_daily.sh --publish`。
停用个人仓库旧的DeepSeek每日工作流，避免重复生成；无需删除或上传任何登录文件。

代码与测试提交先单独评审，再快进进入运行分支；每日个性化产物直接提交个人运行分支。
若未来要向上游贡献代码，必须剥离 `docs/`、`archive/` 和个性化配置，避免影响Fork同步。
本机登录资料始终留在Codex自己的凭据存储中，不能提交至Git或复制到公开Actions环境。

网页前端原有“AI问答”仍是独立功能，本次每日流水线迁移不为浏览器提供Codex凭据。
浏览器如需使用本机Codex，应另接受控的本地后端。
