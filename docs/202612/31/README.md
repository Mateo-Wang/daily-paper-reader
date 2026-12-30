# 日报 · 2026-12-31

- 最近生成时间：2026-12-30 19:07:10 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：16
- 精读区：16
- 速读区：0

## 今日简报（AI）
今天的研究高度聚焦于把世界动作模型（WAM）与视觉-语言-动作策略（VLA）真正推向**高速、抗扰、可控的物理闭环**。在执行与推理延迟这条主线上，四篇代表工作拆开了截然不同的瓶颈位置：**ChunkResume** 揪出零推理延迟下伺服追踪滞后仍会引发的“动作块进度回退”，靠免训练块间对齐续接在真机显著提速增稳；面对 WAM 多步去噪耗时，**InstantWAM** 跨块继承未执行后缀并重加噪为单步修正，**ED-WAM** 盯紧单块内即将执行前缀的位姿与夹爪收敛触发早停，**DASH** 则以多卡并行 Picard 迭代配合跨模态动作灵敏度裁定压缩串行深度，三条路线分别在跨块复用、单卡自适应与多卡低延迟上形成鲜明互补。

围绕“未来预测信号究竟该如何服务决策”，今天的工作从正反两面校准了世界模型的设计直觉。在端到端自动驾驶侧，**SimpleAD** 用“动作调制先验 + 观测校正”的无感知滤波框架证明，直接在规划先验上叠加特征重建反而会钝化动作敏感度；**AlterVLA** 则转向单前视多时距潜特征差分与“先真值接口、后预测对齐、再强化微调”的四阶段流水线。在具身 WAM 侧，**2612.45950** 用遮蔽与值破坏实验坐实了分布外泛化对预测未来的强依赖，并以同频基 3D Action RoPE 补齐跨模态位置对齐；**ReCAST-WAM** 更揭开了共享因果视频 VAE 会把首帧增强杂物泄漏进未来监督目标的隐蔽缺陷，仅靠分路独立编码就在三款 WAM 主干与双本体真机上实现大幅抗干扰跃升；**OmniNWM-fast** 与 **MixWorld** 则分别把世界模型推向可自由换视点的实时 4D 驾驶仿真与仿真实测混训驱动的策略排序及 Best-of-N 搜索。

另一条贯穿驾驶与操作的主线是如何给外挂推理、记忆与多模态输入划清**控制权限与注入边界**。**DriveSys²** 让通用慢系统大模型在完全委托、仅改路径、仅调速与完全接管间按需切权，在保住冻结驾驶模型高频避障直觉的同时大幅攻克闭环长尾难题；**PG-QRSAC** 在车人博弈中先于训练中段拆掉向下限速帽让分位数评价器吃透失败下尾、部署时再挂回，破解了安全掩码删失回放的老问题。在具身接口端，**BIND-VLA** 靠正交归一化与固定预算上界根治记忆门控退化，**TCR-ARM** 用全局上下文加门控局部精修双触觉通路与路线感知预训练显著拉升富接触真机操作，**Deixis** 与 **DuoFrame** 则分别以“取放两点语言瓶颈”和“机器人坐标系仅替换动作块平移均值”切开语义指代、宏观定位与底层精细微操，为构建稳健可解释的分层策略提供了清晰样板。

## 精读区
1. [Resume, Don't Restart: Replanning without Progress Regression in Action-Chunked Robot Policies](/202612/31/2612.46317-resume-dont-restart-replanning-without-progress-regression-in-action-chunked-robot-policies) （8.9/10）
2. [ReCAST-WAM: Rethinking Conditioning and Supervision Targets for Robust World-Action Modeling](/202612/31/2612.46953-recast-wam-rethinking-conditioning-and-supervision-targets-for-robust-world-action-modeling) （8.8/10）
3. [TCR-ARM: Tactile Context Representation and Action Refinement for Contact-Rich Robotic Manipulation](/202612/31/2612.46047-tcr-arm-tactile-context-representation-and-action-refinement-for-contact-rich-robotic-manipulation) （8.7/10）
4. [DriveSys$^2$: How General-Purpose Agents Share Control with Driving Models](/202612/31/2612.46665-drivesys2-how-general-purpose-agents-share-control-with-driving-models) （8.6/10）
5. [When the Gate Does Not Gate: Bounded Memory Injection with Normalized Direction for Vision-Language-Action Models](/202612/31/2612.46477-when-the-gate-does-not-gate-bounded-memory-injection-with-normalized-direction-for-vision-language-a) （8.5/10）
6. [InstantWAM: Instant World Action Model via Asymmetric One-Step Decoding](/202612/31/2612.46840-instantwam-instant-world-action-model-via-asymmetric-one-step-decoding) （8.4/10）
7. [SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving](/202612/31/2612.46121-simplead-exploring-temporal-modeling-in-scene-centric-end-to-end-autonomous-driving) （8.3/10）
8. [MixWorld: Sim-and-Real Co-Training for Robotic World Models](/202612/31/2612.47093-mixworld-sim-and-real-co-training-for-robotic-world-models) （8.3/10）
9. [From In-Distribution to Out-of-Distribution: Rethinking Inference and RoPE in World-Action Models](/202612/31/2612.45950-from-in-distribution-to-out-of-distribution-rethinking-inference-and-rope-in-world-action-models) （8.1/10）
10. [Accelerating World Action Models at Test Time via Parallel Sampling](/202612/31/2612.46000-accelerating-world-action-models-at-test-time-via-parallel-sampling) （8.0/10）
11. [ED-WAM: Execution-Aware Adaptive Denoising for World Action Models](/202612/31/2612.46225-ed-wam-execution-aware-adaptive-denoising-for-world-action-models) （7.8/10）
12. [OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving](/202612/31/2612.46525-omninwm-fast-real-time-interactive-4d-world-modeling-for-autonomous-driving) （7.8/10）
13. [Deixis: Following Counterfactual Robot Instructions through Two Points](/202612/31/2612.46275-deixis-following-counterfactual-robot-instructions-through-two-points) （7.7/10）
14. [DuoFrame: Steering Vision-Language-Action Models Towards Robust Spatial Grounding](/202612/31/2612.46521-duoframe-steering-vision-language-action-models-towards-robust-spatial-grounding) （7.7/10）
15. [AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving](/202612/31/2612.46243-altervla-a-vision-language-action-model-with-latent-temporal-change-prediction-for-autonomous-drivin) （7.6/10）
16. [Game-Guided Distributional Reinforcement Learning With Asymmetric Speed Capping for Vehicle-Pedestrian Interaction](/202612/31/2612.46303-game-guided-distributional-reinforcement-learning-with-asymmetric-speed-capping-for-vehicle-pedestri) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
