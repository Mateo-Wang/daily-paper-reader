# 日报 · 2026-12-23

- 最近生成时间：2026-12-23 04:49:46 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：15
- 精读区：15
- 速读区：0

## 今日简报（AI）
今日研究沿着**自动驾驶生成规划与推理的底层安全审计、面向长程与接触物理的世界动作模型演化，以及具身智能体实时运行框架与高效三维重建**三条主线纵深推进。在自动驾驶方向，六篇工作密集拷问了“看似稳健实则脆弱”的隐蔽失效根源：**Stable but Wrong** 从极小极大秩下界证明与大规模坐标系反转实验拆穿了单轨迹流匹配速度方差的虚假安全感，提出表示不变预测修正与物理安全余量反向雅可比估计，同时诚实证出零梯度固定物理尺度在闭环重规划中依然以更低延迟占优；**REnF** 通过四类驾驶 VLA 的因果替换揭露模型“自车状态捷径盖过有效推理”的共性病灶，以配对对比解码与纯相机排序门控 VLATS 在极端反应场景全面拉升 12%–36%；**Learning Occlusion-Aware Driving with Self-Play** 用严谨的因子对照打破“仅遮挡观测即可学会防御驾驶”的迷思，证明必须在盲区边界注入逼近幽灵冲突并输入环视遮挡距离图才能在真实舒适度约束下大幅压低碰撞；**Do World Models Help VLMs Anticipate Driving Risks?** 在 9 组世界模型与视觉语言模型矩阵中证出潜词元拼接足以媲美像素解码，却也揭示仅通用视频底座 Cosmos 能零样本跨库迁移，而域内 F1 提升隐含危险召回下滑的代价；**AutoRSI** 借未来运动编码检索与误差加权残差打分器免采新数据刷新 NAVSIM 双榜，**Driving-LRM** 则以动态补丁稀疏体素提升把前馈驾驶 4D 高斯重建与 3D 场景流推上新台阶。

在世界动作模型（WAM）与具身操作策略方向，五篇工作从速度、接触物理、长程记忆与规模化离线强化学习四个维度补齐关键拼图。**SlotWorld** 用共享初始化的 3–6 个单位超球面对象槽联合端到端动力学，把世界模型推演速度拉升至每秒二十万步，实现单卡 29 秒想象强化学习并在真机气垫球击败训练 15.6 小时的视频底座；**FoCo-WAM** 针对接触力自相关捷径提出静止动作参照的反事实差分监督与在线刚度收缩校准，将其封装为冻结大模型可调用的 MCP 物理推演工具，把双臂五指真机插充电器成功率从 30% 提至 70%；**REARVIEW** 面向长程人形全身操作提出动作监督门控槽记忆与无标注直通 Gumbel 单潜帧前瞻，在恒定显存与异步解耦下于天工真机大涨 24.3 分；**DexWLA** 将第一视角人类视频预训练扩至 32,000 小时并结合全模态特权世界建模，定量发现人类视频对 22 自由度灵巧手的迁移红利达到平行夹爪的 2.4 倍；**Rehearsal** 则搭建起 256 卡近线性扩展的 SGLang 离线 MBRL 系统，依托每视角独立编码世界模型 Saros 与关键帧短视域评分准则优化 RIMPO，在 200 项真机任务上实现 25.1 个百分点的大幅跃升。

在具身运行框架、闭环记忆理论与基础三维几何加速方面，四篇工作直击系统级瓶颈。**Action Error Is Not Consequence** 从率失真理论推导出以动作灵敏度、闭环增益与物理间隙加权的闭环逆注水法则，证出最小化平均开环动作误差会保留错误记忆，在双夹具仿真中打出 62.5 个百分点的比特分配反转；**Where Thought Meets the World** 首次将具身智能体运行框架（Harness）形式化为 S2–S1–S0 三层闭环与接地、连续性、经验转化三大鸿沟，并通过对 26 项主流基准的系统审计揪出安全指标普遍缺位与暂停时钟掩盖真实延迟的共性顽疾；**LiveRUA** 以仅占 0.99% 参数的冻结视觉 LoRA 监控器配首词元阻尼软刹与变量保留代码回滚，零误报实现 90 次 6-DoF 真机零样本打断；**Relay3R** 则在免训练前提下彻底拆开“进入冻结三维骨干的锚帧”与“贡献像素观测的全部帧”，借助双锚光流 PnP 与遮挡感知深度接力为 VGGT、π³ 与 MapAnything 带来 3 至 5 倍提速并可正交叠加内部词元加速器。

## 精读区
1. [Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving](/202612/23/2612.34088-stable-but-wrong-revisiting-flow-matching-uncertainty-in-autonomous-driving) （8.8/10）
2. [SlotWorld: A Fast Object-Centric World Model for Robot Learning](/202612/23/2612.32619-slotworld-a-fast-object-centric-world-model-for-robot-learning) （8.7/10）
3. [Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF](/202612/23/2612.31971-does-reasoning-autonomously-drive-enforcing-reasoning-in-vlas-with-renf) （8.7/10）
4. [Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More](/202612/23/2612.30369-learning-occlusion-aware-driving-with-self-play-seeing-less-does-not-teach-more) （8.6/10）
5. [FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents](/202612/23/2612.34891-foco-wam-force-enhanced-counterfactual-world-action-models-for-llm-based-robot-agents) （8.5/10）
6. [Action Error Is Not Consequence: Closed-Loop Memory Allocation for Vision-Language-Action Policies](/202612/23/2612.35054-action-error-is-not-consequence-closed-loop-memory-allocation-for-vision-language-action) （8.4/10）
7. [Where Thought Meets the World: Anatomy of Embodied Agent Harnesses](/202612/23/2612.33998-where-thought-meets-the-world-anatomy-of-embodied-agent-harnesses) （8.3/10）
8. [REARVIEW: A Memory-Augmented World-Action Model with Key-Moment Lookahead for Humanoid Whole-Body Manipulation](/202612/23/2612.35153-rearview-a-memory-augmented-world-action-model-with-key-moment-lookahead-for-humanoid-who) （8.2/10）
9. [Driving-LRM: 4D Large Reconstruction Model for Driving Scenes](/202612/23/2612.35513-driving-lrm-4d-large-reconstruction-model-for-driving-scenes) （8.1/10）
10. [Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction](/202612/23/2612.32227-relay3r-rethinking-frame-participation-in-feed-forward-3d-reconstruction) （8.0/10）
11. [DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation](/202612/23/2612.35449-dexwla-scaling-embodied-foundation-models-for-agentic-dexterous-manipulation) （7.9/10）
12. [Rehearsal: Scalable World Model-Based Reinforcement Learning for Embodied Intelligence](/202612/23/2612.34257-rehearsal-scalable-world-model-based-reinforcement-learning-for-embodied-intelligence) （7.9/10）
13. [LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents](/202612/23/2612.34811-liverua-towards-real-time-physically-interactive-robot-use-agents) （7.8/10）
14. [Do World Models Help Vision Language Models Anticipate Driving Risks](/202612/23/2612.34715-do-world-models-help-vision-language-models-anticipate-driving-risks) （7.7/10）
15. [AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving](/202612/23/2612.34776-autorsi-recursive-self-improvement-for-end-to-end-autonomous-driving) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
