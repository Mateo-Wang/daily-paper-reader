# 日报 · 2026-12-12

- 最近生成时间：2026-12-11 18:59:08 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：13
- 精读区：13
- 速读区：0

## 今日简报（AI）
今日研究高度聚焦于**物理智能从“离线刷分”走向“真实闭环可用”的四条关键攻坚主线**。在后训练对齐上，**FlowRDM** 将流模型的不可微奖励优化统一为特征空间分布匹配，通过同状态动作对比在闭环驾驶（每起责任事故里程提升 45.5%）、物理世界模型与人形控制上全面突破；**TwinWM** 则借训练期标定数字孪生与 60 步接触加权离线偏好优化把毫米级物理接触刻进 33B 视频生成器，并提出渲染—漂移误差分解，直接揭穿了闭环世界模型中“渲染幻觉掩盖策略漂移”的假象。

围绕世界-动作模型（WAM）与视觉主干的实时化，**SWIFT** 将慢速 Video DiT 移出控制关键路径并配合 18 ms 门控新鲜度载体与连续 RoPE，在四大驾驶基准全面领跑的同时实证了千毫秒同步 WAM 的闭环崩塌；**WM4VLA** 则以相反视角在 VLA 前端串入 31.3 ms 跳步世界模型预测执行时刻画面，显著缓解异步视觉陈旧；通用基础侧 **CausalViT** 通过恒定显存的 KDA+MoTA 因果视觉塔与查询无关稀疏剪枝，为连续多帧视觉流提供了可复用的低冗余编码范式。

在自动驾驶 VLA 安全审计与系统底座上，**Clutch** 与 **ReactBench-AD** 形成镜像互证——前者横评六款 VLA 揭示“思维链在主动动作时有益、常规直行时反而致损”并用生成后后果路由与反事实监督打通对齐，后者以像素级三维反事实基准证明主流 VLA/WAM 对突发障碍几乎失明且常规 RL 会侵蚀急刹本能，而 **DriveSurgeon** 展示了零梯度编辑 265 个死神经元权重即可精准热修冻结驾驶策略；基础设施与开放世界智能体方面，**SpatialRT** 以纯 CUDA 渲染打破无头集群视觉并发高墙，**AGT** 与 **DriveForge** 分别推进野外受遮挡 4D 重建与多视角实时视频仿真，**PyRUA-Coder 1.0** 与 **RAEM** 则分别以代码残差语境和事后召回情景记忆拓展了跨本体实时操控与长程操作边界。

## 精读区
1. [Flow Model Post-Training as Representation Distribution Matching](/202612/12/2612.16508-flow-model-post-training-as-representation-distribution-matching) （8.8/10）
2. [SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving](/202612/12/2611.23813-swift-slow-world-instant-freshness-and-timely-action-for-asynchronous-autonomous-driving) （8.7/10）
3. [Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs](/202612/12/2612.06901-clutch-reasoning-by-consequence-with-selective-chain-of-thought-for-driving-vlas) （8.6/10）
4. [A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models](/202612/12/2612.08422-a-twin-knows-what-pixels-dont-video-generators-as-physically-grounded-robot-world-models) （8.5/10）
5. [ReactBench-AD: Do Driving VLAs and World-Action Models React to Imminent Hazards in Their Path?](/202612/12/2611.20011-reactbench-ad-do-driving-vlas-and-world-action-models-react-to-imminent-hazards-in-their-path) （8.4/10）
6. [SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation](/202612/12/2612.14607-spatialrt-over-200x-acceleration-for-photorealistic-embodied-simulation) （8.4/10）
7. [AGT: Amodal 4D Reconstruction from Obstructed Driving Videos](/202612/12/2612.12136-agt-amodal-4d-reconstruction-from-obstructed-driving-videos) （8.3/10）
8. [Real-Time VLAs with World Model Foresight](/202612/12/2612.17132-real-time-vlas-with-world-model-foresight) （8.2/10）
9. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](/202612/12/2612.17172-pyrua-coder-10-towards-a-real-time-open-world-robot-use-agent) （8.1/10）
10. [DriveSurgeon: LLM Agents Repair Autonomous Driving Policies by Weight Space Editing](/202612/12/2612.16385-drivesurgeon-llm-agents-repair-autonomous-driving-policies-by-weight-space-editing) （8.0/10）
11. [DriveForge: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation](/202612/12/2612.03708-driveforge-an-open-foundation-for-multi-camera-driving-video-synthesis-and-real-time-simulation) （7.7/10）
12. [CausalViT: A Native Causal Vision Encoder at Million-Token Scale](/202612/12/2612.11463-causalvit-a-native-causal-vision-encoder-at-million-token-scale) （7.7/10）
13. [RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation](/202612/12/2612.12668-raem-retrieval-aware-episodic-memory-with-hindsight-credit-assignment-for-long-horizon-robotic-manip) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
