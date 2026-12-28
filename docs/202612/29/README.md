# 日报 · 2026-12-29

- 最近生成时间：2026-12-28 19:02:43 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：12
- 精读区：12
- 速读区：0

## 今日简报（AI）
今日收录的研究围绕一条高度收敛的核心命题展开：**在世界模型与 VLA 从“离线拟合”迈向“真实闭环控制”的临界点上，训练、规划、推理与评测各阶段的代理指标究竟在哪一步与真实控制成败分道扬镳？** 表征与动力学层面的三项工作从不同切面撕开了代理指标失灵的真相：外力感知世界模型微调研究（2612.38820）用反事实撤力分叉证明，当运行日志隐去人手拉扯时，预测误差越降越低反而意味着动力学已吞掉外力、测力能力崩塌，而微调期挂接自举估力支路并在部署置零即可保住 100% 检出；JEPA 操作表征分析（2612.39328）打破了“防塌缩与高进度可读性即利于控制”的惯性假设，指出在微调期撤掉各向同性高斯正则、让动作监督端到端重塑接触后的细粒度判别特征，才是轻量策略反超重型动作头的关键；CLEAR（2612.33052）则针对多路径示范引发的视觉一果多因歧义，将几何约束的场景效果隐变量与条件化动作轨迹隐变量拆解接力，大幅削减真机执行犹疑。

沿着“有限预算规划”与“实时反馈纠偏”两条工程主线，多篇研究正把世界模型与大模型策略从离线理想假设拉回硬约束的物理闭环。在潜空间规划侧，牛津与 Mila 的世界模型后训练工作（2612.29520）跳出预测误差代理，直接以秩一镜像零阶优化对齐不可微的 CEM 规划闭环，在搜索预算收紧三十倍时仍让成功率近乎翻倍；ECP（2612.37206）另辟蹊径，在不改模型权重的前提下将单回合执行停滞转化为带安全半径约束的禁忌记忆，实现同起点零损伤脱困；CoWM（2612.28519）则用共享轻量化 DiT 融合少步流匹配提案与并行未来打分，让同一套权重在云端显卡与树莓派间按延迟预算弹性切换。在冻结 VLA 的实时纠偏与跨硬件适配侧，TacFRS（2612.30045）利用流匹配自带的可逆 ODE 将慢视觉动作块反演成结构噪声，无缝接通高频触觉重解码；延迟语言指令研究（2612.32650）首次量化了前置起手对特定冻结检查点的依赖以及解码耗时击穿收益的硬边界；CrossTTT（2612.30624）则证明用几秒钟无任务自运动经元学习逆动力学更新低维本体码，即可显著缓解换装陌生机械臂带来的视动双漂移。

在自动驾驶与具身导航的评测方法论上，今日三项高强度实证工作共同指向同一原则——**用严格配对与分项审计刺穿汇总均值的遮羞布**。CURB（2612.34413）以阶段×地点误差矩阵审视城市轨迹预测的持续学习，揭露单一高速并道场景即可主导无缓存方法的绝大部分退化且峰值藏在终态之前，而平均反向迁移指标甚至会给出与最终精度相反的排序；MEIGA（2612.34399）用同步双支架实拍剥离真实相机振动与曝光退化，表明所有主流 VLM 均出现掉点，且端侧小模型通过均衡混合采样微调即可在整体退化指标上追平大模型；对 NVIDIA Alpamayo 2 Edge 与 ROS 2 Nav2 的 540 次足式闭环实测（2612.31680）更是敲响警钟——端到端零样本 VLA 对相机配置高度敏感，且简单外挂反应式激光雷达安全盾非但未能兜底，反因速度截断冲突拉高了碰撞与跌倒风险。这些工作彼此呼应，标志着领域正从单纯追逐单榜均分，转向对物理因果、时延账本与最坏场景回归的精细解剖。

## 精读区
1. [Fine-Tuning World Models Without Losing Their Sense of External Forces](/202612/29/2612.38820-fine-tuning-world-models-without-losing-their-sense-of-external-forces) （8.9/10）
2. [Post-training World Models for Control](/202612/29/2612.29520-post-training-world-models-for-control) （8.8/10）
3. [When World Models Stall: Execution-Conditioned Planning in Latent Space](/202612/29/2612.37206-when-world-models-stall-execution-conditioned-planning-in-latent-space) （8.6/10）
4. [TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models](/202612/29/2612.30045-tacfrs-plug-in-flow-reversal-for-high-frequency-tactile-revision-of-vla-models) （8.5/10）
5. [Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation](/202612/29/2612.39328-beyond-representation-collapse-how-action-learning-reshapes-jepa-features-for-robot-manipulation) （8.5/10）
6. [CURB: A Continual Learning Benchmark for Vehicle Motion Forecasting in Urban Scenarios](/202612/29/2612.34413-curb-a-continual-learning-benchmark-for-vehicle-motion-forecasting-in-urban-scenarios) （8.3/10）
7. [Counterfactual Recoverability of Frozen Vision-Language-Action Policies under Delayed Language Instructions](/202612/29/2612.32650-counterfactual-recoverability-of-frozen-vision-language-action-policies-under-delayed-language-instr) （8.3/10）
8. [CLEAR: Combining Scene Changes and Action Trajectories for Robot Control](/202612/29/2612.33052-clear-combining-scene-changes-and-action-trajectories-for-robot-control) （8.2/10）
9. [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](/202612/29/2612.31680-can-nvidia-alpamayo2-edge-robotics-replace-nav2-lessons-from-testing-a-vision-language-action-model) （8.1/10）
10. [CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model](/202612/29/2612.28519-cowm-budget-adaptive-latent-planning-with-action-coherent-world-model) （7.9/10）
11. [Benchmarking Multimodal-Language Models for Autonomous Driving in Real-World Conditions](/202612/29/2612.34399-benchmarking-multimodal-language-models-for-autonomous-driving-in-real-world-conditions) （7.8/10）
12. [CrossTTT: Cross-Embodiment Adaptation via Task-Agnostic Test-Time Training](/202612/29/2612.30624-crossttt-cross-embodiment-adaptation-via-task-agnostic-test-time-training) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
