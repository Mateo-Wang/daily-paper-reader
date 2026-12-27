# 日报 · 2026-12-28

- 最近生成时间：2026-12-27 19:14:47 UTC
- 今日累计更新：2 次
- 今日累计推荐总数：28
- 精读区：28
- 速读区：0

## 今日简报（AI）
今天的具身智能、世界模型与自动驾驶前沿呈现出一条极其清晰的转向：**研究重心正从单纯堆砌模型规模与离线表征精度，转向对闭环决策全链路的因果解剖与局部精准干预**。在世界模型与规划侧，多篇工作共同撕开了“预测准不等于控得好”的隐性断层：基于 LeWM 的受控干预把同一候选池逐条真执行，直接暴露了动作编码零空间、执行裁剪、单帧隐速度和精英均值化四类失配，甚至出现固定池排序显著变好而闭环成功率反降的警示反例；JASPER 与 DualWM 同样从不同切面印证了这一鸿沟——前者在 40 项任务上测试期遮蔽未来平均仅损 1 个百分点，后者冻结视频主干虽保持相近离线误差，闭环到达率却从 16/20 断崖跌至 6/20；而在自动驾驶多路相机与多天气设定下，DreamJEPA 将像素解码换为带双层防塌缩的潜预测后大幅反超 DreamerV3，却在特权 BEV 地图上发生胜负反转，说明表征学习的目标必须与观测信噪比和决策相关性严格匹配。

围绕世界动作模型（WAM）的高昂算力与双目标干扰，今日几项机制创新从**推理时机、特征层级、接口校准与梯度释放**四个维度给出了高度互补的解法。PAD-WAM 用自适应定价的混合轨迹强化学习让策略自己决定何时跳过未来预测，在预测率与随机路由持平时依然靠状态感知路由净赢 4 个百分点；CPAR 以当前帧作锚一步回归未来并把视频中层几何与末层动态拆喂给轻量两级解码器；《Diagnose Before You Distill》则提醒社区在花大价钱跑蒸馏之前先查清少步推理的接口失配，单靠对齐噪声强度与时间标签、修正端点速度残差就能免训练提速十倍并反超蒸馏学生模型；DAGR-WAM 更进一步在训练初期仅用一行停梯度阻断随机动作网络回传视觉主干，不增任何推理开销即显著抬升跨扰动稳健性。与此同时，针对操作失败、跨域偏移与语言坐标捷径，CALM、DomainADEPT、相对方位词配 18 分钟自由运动以及极简单应性增强 SHARP 共同指向一个务实原则：先判断哪一环失效、哪一环可复用，再做最小限度的局部干预——无论是靠末段失败的几何支架方向纠偏、冻结源价值只训集成动力学，还是用腕部稳定视角配合低成本外摄单应性扰动，往往比全盘重训或重型三维渲染来得更准更稳。

面向真机落地的空间几何与闭环基准正在立起更严格的**可观测性与物理时钟纪律**。在三维建图与几何接地方向，StateVLA 明确拆分占用表面、射线已知自由空间与未观测盲区，VGGT-Confluence 将前端跨窗帧汇聚桥接与后端层级尺度约束分开验证，而异构跨楼层多机基准 NeuROAM 则揭露了弱网断联偶然滤掉跨楼层假回环后、重访覆盖暴跌却让轨迹 ATE 表面变小的统计陷阱。在全身与整车闭环评测上，人形基准 AWKN-Mark 用可撤销的阶段物理判据拉开了整任务同为零分的策略差距，并量化了仿真相对真机的系统性低估；跨车型自动驾驶横向控制基准则用 1,680 次试验暴露出高分采样控制器在皮卡上完赛率雪崩且求解全面突破 50 ms 预算的现实落差。值得注意的是，各工作汇报的耗时口径各不相同——CPAR 的 91.47 ms 是 A100 单次前向、CALM 的 102 ms 是帧到指令、横向控制基准的同步仿真则未将求解超期注入真实执行延迟——唯有把失败分母、覆盖率与真实物理时钟并列审视，才能避免被单一离线分数误导。

## 精读区
1. [Learning from Last-Mile Failures in Fine-Grained Robotic Manipulation](/202612/28/2612.30370-learning-from-last-mile-failures-in-fine-grained-robotic-manipulation) （8.9/10）
2. [Demystifying Cross-Domain Policy Adaptation with World Models](/202612/28/2612.31964-demystifying-cross-domain-policy-adaptation-with-world-models) （8.7/10）
3. [Everett: Exact and Efficient State Restoration for Autoregressive World Models](/202612/28/2612.40198-everett-exact-and-efficient-state-restoration-for-autoregressive-world-models) （8.7/10）
4. [How World Models Misjudge Actions: A Case Study of LeWM](/202612/28/2612.32755-how-world-models-misjudge-actions-a-case-study-of-lewm) （8.6/10）
5. [NaviWAM: Coupled World-Action Prediction for Embodied Navigation](/202612/28/2612.30565-naviwam-coupled-world-action-prediction-for-embodied-navigation) （8.6/10）
6. [A Few Minutes of Robot Motion Make Location Words Usable for a VLA](/202612/28/2612.23524-a-few-minutes-of-robot-motion-make-location-words-usable-for-a-vla) （8.6/10）
7. [GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving](/202612/28/2612.28461-gmworld-geometry-aware-multimodal-generation-for-autonomous-driving) （8.6/10）
8. [WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control](/202612/28/2612.32725-wbc-agent-scaling-self-improving-agents-for-humanoid-whole-body-control) （8.5/10）
9. [DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras](/202612/28/2612.37926-dreamjepa-scaling-observation-fidelity-from-traffic-maps-to-cameras) （8.5/10）
10. [Tail2Drive: A Collaborative Benchmark for Long-Tail Driving](/202612/28/2612.29206-tail2drive-a-collaborative-benchmark-for-long-tail-driving) （8.5/10）
11. [KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees](/202612/28/2612.19717-keytree-efficient-rl-post-training-for-interactive-robot-world-models-with-adaptive-prefix-trees) （8.4/10）
12. [PAD-WAM: Predict As Needed in World Action Model](/202612/28/2612.14844-pad-wam-predict-as-needed-in-world-action-model) （8.4/10）
13. [Diagnose Before You Distill: Few-Step World-Action Models Without Training](/202612/28/2612.17052-diagnose-before-you-distill-few-step-world-action-models-without-training) （8.4/10）
14. [AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation](/202612/28/2612.41209-awkn-mark-a-stage-level-benchmark-for-whole-body-humanoid-loco-manipulation-with-real-to-sim-validat) （8.3/10）
15. [DAGR-WAM: Delayed Action-Gradient Release for World Action Models](/202612/28/2612.14879-dagr-wam-delayed-action-gradient-release-for-world-action-models) （8.2/10）
16. [VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction](/202612/28/2612.36944-vggt-confluence-frame-sinks-as-bridges-for-consistent-long-sequence-3d-reconstruction) （8.1/10）
17. [Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs](/202612/28/2612.25825-rethinking-high-fidelity-view-synthesis-simple-homography-augmentation-for-viewpoint-robust-vlas) （8.1/10）
18. [PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport](/202612/28/2612.34562-pixworld4d-unified-video-generation-and-4d-reconstruction-through-gaussian-transport) （8.1/10）
19. [NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements](/202612/28/2612.40204-neuroam-a-dataset-for-large-scale-heterogeneous-multi-robot-slam-with-real-communication-measurement) （8.0/10）
20. [Cross-Vehicle Benchmarking of Lateral Path-Tracking Controllers for Autonomous Driving: Tracking Accuracy, Steering Oscillation, and Computational Feasibility](/202612/28/2612.24035-cross-vehicle-benchmarking-of-lateral-path-tracking-controllers-for-autonomous-driving-tracking-accu) （8.0/10）
21. [RoboForcing: Streaming Action-Conditioned World Models across Embodiments](/202612/28/2612.28590-roboforcing-streaming-action-conditioned-world-models-across-embodiments) （7.9/10）
22. [SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes](/202612/28/2612.34448-scenegrow-progressive-feed-forward-reconstruction-of-temporally-consistent-driving-scenes) （7.8/10）
23. [CPAR: Current-Anchored Future Prediction with Progressive Action Refinement for World Action Models](/202612/28/2612.35237-cpar-current-anchored-future-prediction-with-progressive-action-refinement-for-world-action-models) （7.8/10）
24. [JASPER: Joint Action-State Prediction with Embedding Regularization](/202612/28/2612.40588-jasper-joint-action-state-prediction-with-embedding-regularization) （7.8/10）
25. [Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators](/202612/28/2612.33148-logo-is-all-you-need-shortcut-learning-and-score-inflation-in-preference-tuned-video-evaluators) （7.7/10）
26. [DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network](/202612/28/2612.29191-dualwm-feature-space-planning-and-video-generation-from-a-single-diffusion-network) （7.7/10）
27. [DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling](/202612/28/2612.29789-dipa-wm-diffusion-policy-adaptation-with-continual-world-modeling) （7.7/10）
28. [StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models](/202612/28/2612.34336-statevla-persistent-3d-state-learning-for-geometry-grounded-vision-language-action-models) （7.6/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
