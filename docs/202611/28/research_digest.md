# 宏观研究脉络与盲区反查

科学矛盾：具身系统既要从失败中持续适应长尾，又要避免后训练破坏既有能力；同时，纯策略生成在几何变化下脆弱，而外部约束虽可即时纠偏，却可能只在感知、抓取和任务阶段均已正确时有效。现有中心证据因此分成两条互补路线。

路线一是“失败驱动的数据飞轮”。该工作将真实驾驶场景重建为3D环境，插入行人、车辆和标志，按固定开发集中的条件化失败率分配下一轮数据，并保留原始与历史样本；配对移除危险因素的控制场景，用来惩罚“逢险就停”。其证据支持：定向生成、反事实配对和闭环后训练能改善所测安全指标；但收益主要来自遮挡前预减速，目标出现后的反应仍弱，且小规模实车中开放环检查点优于闭环检查点，说明开放环轨迹拟合、闭环行为与真实部署不能互相替代。[原文](https://arxiv.org/abs/2611.34698v1)

路线二是“冻结策略＋对象级3D轨迹先验”。Cairn把所持物体的SE(3)全程路线作为测试时约束，由冻结VLA筛选、修正候选路线，再以优化引导动作流去噪。自建LIBERO-Shift上增益很大且标准任务未见明显遗忘，但第三方LIBERO-PRO总体增益较小；实机仅覆盖三项立方体搬运，并依赖正确抓取和单次搬运阶段。因此中心证据是对象级几何先验可提升特定分布偏移下的避障，而非已证明对开放世界操作、长时任务或移动平台普适。[原文](https://arxiv.org/abs/2611.34914v1)

两者不能按成功率直接比输赢：驾驶与桌面操作的动力学、裁判、训练预算、闭环频率、危险定义及场景来源均不同；Cairn的95.1%来自自建变化集，飞轮结果又混合开放环、仿真闭环和小样本实车口径。当前没有独立材料支持把“后训练”与“测试时约束”组织成正反辩论，合理辩题应标为待验证：同等感知、算力和观测年龄下，失败定向微调与冻结策略在线约束，谁更能兼顾新场景安全、旧任务保持和实时性？

可复用受控实验：固定同一基础VLA、传感器记录、任务划分与端到端延迟预算，设置原模型、失败重采样后训练、测试时轨迹约束、二者组合四组；训练数据量与场景难度分层配平。每个危险场景配置移除触发物的反事实对，并分别报告one-shot成功、碰撞/无差别停车、干预后反应时、旧任务遗忘、观测年龄、计算量及跨平台迁移。进一步加入点云噪声、抓取误差、动态对象突现和接口丢帧，才能判定收益来自真实反应能力、提前保守行为，还是理想化几何与执行接口。

[累计研究地图](#/research/README)

## 待核查盲区

- 触觉、接触力及其与视觉/本体感觉的异步融合尚无入库证据；现有对象轨迹约束默认抓取关系可用。
- 人形全身运动—操作耦合、平衡约束与接触切换未被覆盖。
- 动态交通参与者突现后的反应能力、观测丢帧、控制队列积压和实车接口故障缺少系统消融。
- 形式化安全屏障、最坏情形保证、对抗感知与分布外鲁棒边界没有中心证据。
- 示范量、失败样本多样性与小样本微调效率未在统一预算、种子和基线下受控比较。
- 两篇材料均未提供可据此声称已核验代码实现的证据；Cairn代码与数据仍属承诺公开。

## 下一轮研究问题与查询

- ("tactile force feedback" OR 触觉 力反馈) asynchronous multimodal fusion VLA latency ablation
- ("whole-body control" OR 全身控制) humanoid loco-manipulation VLA contact switching benchmark
- ("reactive driving" OR 反应式驾驶) sudden pedestrian appearance observation age dropped frames actuator delay closed-loop
- ("deployment interface failure" OR 部署接口故障) robot policy queue backlog sensor desynchronization watchdog ablation
- ("control barrier function" OR 形式化安全屏障) VLA robotic manipulation adversarial robustness safety guarantee
- ("few-shot post-training" OR 小样本微调) VLA demonstration count data diversity matched compute seed ablation
- frozen VLA test-time trajectory guidance versus failure-driven fine-tuning matched latency data budget
- counterfactual paired evaluation indiscriminate braking hazard removal embodied policy
