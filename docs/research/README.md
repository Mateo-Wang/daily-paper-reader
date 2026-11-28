# 研究问题地图

以自动驾驶和具身智能为中心，记录实际阅读过的机制、证据与跨域启发。

## driving

端到端驾驶、交互决策、轨迹规划、闭环纠偏与安全，特别关注迁移和失败恢复

- [A Failure-Driven Data Flywheel for Post-Training Vision-Language-Action Models](#/202611/28/2611.34698v1-a-failure-driven-data-flywheel-for-post-training-vision-language-action-models)（中心研究；full_text）。框架以3D Gaussian Splatting重建真实驾驶场景，插入任务实体并控制交互条件与难度；规则专家生成目标轨迹，以渲染观测—未来轨迹对监督训练。每轮在固定开发集上按条件和难度统计事件失败率，按失败率加下限归一化分配下一轮数据配额；生成数据与原始任务数据、历史样本混合。目标场景还配有移除触发因素的控制场景，用于识别无差别制动或停车。[PDF page 3–5] [原始来源](https://arxiv.org/abs/2611.34698v1)

## robotics

VLA、跨本体操作与导航、人机协作，关注可泛化的控制能力

- [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](#/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas)（中心研究；full_text）。把末端执行器动作经固定抓取关系映射为被持物体位姿，以对象级几何轨迹作为可插拔约束引导生成策略，而不修改基础策略权重。 [原始来源](https://arxiv.org/abs/2611.34914v1)

## representation_geometry

自监督视觉、三维几何、空间智能、多模态表征与架构接口：什么信息被保留、损失或隔离

- [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](#/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas)（中心研究；full_text）。把末端执行器动作经固定抓取关系映射为被持物体位姿，以对象级几何轨迹作为可插拔约束引导生成策略，而不修改基础策略权重。 [原始来源](https://arxiv.org/abs/2611.34914v1)

## action_realtime

动作表示、扩散/流匹配/一致性与一步生成、蒸馏、异步执行、真实观测年龄和实时系统

- [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](#/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas)（中心研究；full_text）。把末端执行器动作经固定抓取关系映射为被持物体位姿，以对象级几何轨迹作为可插拔约束引导生成策略，而不修改基础策略权重。 [原始来源](https://arxiv.org/abs/2611.34914v1)

## reasoning_causality

快慢系统、语言/潜推理、因果干预、可验证中间态、推理—动作对齐及反例审计

- [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](#/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas)（中心研究；full_text）。把末端执行器动作经固定抓取关系映射为被持物体位姿，以对象级几何轨迹作为可插拔约束引导生成策略，而不修改基础策略权重。 [原始来源](https://arxiv.org/abs/2611.34914v1)

## evaluation_science

闭环/真机评测、弱基线、防捷径、OOD/反事实可靠性、成本和复现；也欢迎推翻热门假设的扎实负结果

- [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](#/202611/28/2611.34914v1-cairn-object-centric-3d-trajectory-priors-for-steering-frozen-vlas)（中心研究；full_text）。把末端执行器动作经固定抓取关系映射为被持物体位姿，以对象级几何轨迹作为可插拔约束引导生成策略，而不修改基础策略权重。 [原始来源](https://arxiv.org/abs/2611.34914v1)
