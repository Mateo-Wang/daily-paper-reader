# 日报 · 2026-11-28

- 最近生成时间：2026-11-28 14:42:38 UTC
- 今日累计更新：2 次
- 今日累计推荐总数：2
- 精读区：2
- 速读区：0

## 今日简报（AI）
今日共收录2篇全文分析论文，均聚焦视觉—语言—动作（VLA）模型在具身任务中的可靠性提升。第一项工作构建失败驱动的数据飞轮，以失败地图闭环生成含行人、车辆和标志的3D场景，并通过配对控制缓解“逢险就停”；仿真及小规模实车实验显示安全指标改善，但主要收益来自遮挡前预减速，对行人出现后的响应仍较弱，跨场景与跨平台泛化尚未得到证实。Cairn 则保持VLA冻结，以所持物体的SE(3)全程轨迹作为测试时先验，通过意图筛选、候选轨迹修正和阻尼高斯—牛顿校正引导动作流去噪；作者报告LIBERO-Shift成功率从24.5%提升至95.1%，但实机验证仅覆盖三项立方体任务。两项研究分别体现了后训练数据闭环与测试时几何约束的潜力，同时其真实环境中的任务多样性和泛化边界仍是值得重点检验的问题；本批次没有仅摘要或部分全文证据。

## 精读区
1. [A Failure-Driven Data Flywheel for Post-Training Vision-Language-Action Models](/202611/28/2611.34698v1-a-failure-driven-data-flywheel-for-post-training-vision-language-action-models) （9.9/10）
2. [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas) （9.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。


[查看检索覆盖、来源限制与待核验线索](#/202611/28/discovery)

[宏观脉络、正反证据与盲区反查](#/202611/28/research_digest)
