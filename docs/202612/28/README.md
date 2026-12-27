# 日报 · 2026-12-28

- 最近生成时间：2026-12-27 19:09:04 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：12
- 精读区：12
- 速读区：0

## 今日简报（AI）
今日研究围绕**世界模型底层系统算力突破、几何感知多模态驾驶仿真与超长序列 3D/4D 重建，以及具身全身自演化与评测防捷径审计**三条核心脉络全面推进。在世界模型推理与后训练系统底层，**Everett**（UCLA+DiDi+Intel）发掘滚动自回归视频模型在层粒度的固定跨度依赖三角形，以极简谱系锚点与分层隐状态物化实现任意历史块逐位无损回滚，将首帧恢复延迟压低高达 11 倍、较重算快 26 倍且可回溯历史扩容 24–1,441 倍；**KeyTree** 则把交互式机器人世界模型的 GRPO 后训练组织成物理感知自适应前缀树，借无拷贝 RoPE 重基、投机分叉与空间噪声预测头将 1B DROID 世界模型训练提速 9.3–10.0 倍、整轮更新提速近 6 倍且保持重要性比严格等于 1.0；而在离线到在线扩散策略适应上，**DiPA-WM**（UC Davis+TRI）把世界模型拆分为冻结上下文编码器与持续在线更新动力学适配器，从源头化解扩散去噪条件漂移并在 MuJoCo、双臂操控与 CARLA 驾驶导航全线提升多款扩散/流匹配策略。

在自动驾驶多模态生成、长程三维重建与长尾安全评测上，**GMWorld**（北大深研院+引望智能）通过射线几何先验（RGP）、双向几何交互（BGI）与可靠性精修（RGR）单阶段联合生成环视相机与 32×1024 LiDAR，以 2.72 FID / 8.83 FVD 刷新 nuScenes 表现并推出 X-Metric 跨模态几何一致性评测；**VGGT-Confluence** 揭示 VGGT 参考帧 Camera/Register token 的“帧汇”现象，免训练构建选择性跨窗通信与分层尺度锚点，在 4,541 帧 KITTI 全序列将平均 ATE 压至 15.891 m、峰值显存省 66.2%；**PixWorld4D**（小米汽车+上交+CMU）以光流+深度驱动的高斯传输双向耦合 Wan2.2 视频生成与 4DGS 重建，全面领先 DyCheck/TUM-Dynamics 与 TAPVid-3D；**SceneGrow**（同济+51Sim）结合可见性感知全局高斯增长与离线高斯教师蒸馏精修，把 Waymo 16 秒新视角 FID 降至 48.46 并零样本迁移 Argoverse 2；评测端，法雷奥 **Tail2Drive** 推出 75 个极端非标长尾场景的协作式 CARLA 1.0 闭环基准，六款在 Bench2Drive 拿到 67–89% 的顶尖端到端与 VLA 策略在长尾中成功率断崖跌至 1.3–9.3%。

在具身导航、跨本体流式世界模型、人形自演化与视频裁判审计方面，**NaviWAM**（北大+Galbot，ICLR 2027）用共享双流预测器耦合导航轨迹与下一帧潜特征预测，既能吸收无动作视频做离线域自适应（VLNVerse 零动作标注提分 6.91/7.07 点），又在部署期关闭视频流零开销推理，RxR-CE 冲上 63.6/52.5；**RoboForcing** 把人手与多本体机械爪统一投影为图像平面 2D 关键点轨迹，借 30B/2.9B 稀疏 MoE 与双向教师自推演分布对齐将 4 步流式生成反超 40 步因果教师 0.45 dB 且手部控制误差较 Cosmos3 狂降近七成；**WBC-Agent**（USC）在冻结 ScaleBFM 全身控制器上经 1,372 智能体小时自演化出 188 项带回归保护的人形技能，在线 LLM 耗时直降 92 倍并在宇树 G1 真机闭环落地；最后，**Logo Is All You Need?** 以 390 对视频因果审计揭露 VideoScore-v1.1 贴一枚半透明水印或中性灰块即可虚高 +1.07 分的严重捷径漏洞，并给出零掉点的补丁不变微调修复方案。

## 精读区
1. [Everett: Exact and Efficient State Restoration for Autoregressive World Models](/202612/28/2612.40198-everett-exact-and-efficient-state-restoration-for-autoregressive-world-models) （8.7/10）
2. [NaviWAM: Coupled World-Action Prediction for Embodied Navigation](/202612/28/2612.30565-naviwam-coupled-world-action-prediction-for-embodied-navigation) （8.6/10）
3. [GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving](/202612/28/2612.28461-gmworld-geometry-aware-multimodal-generation-for-autonomous-driving) （8.6/10）
4. [WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control](/202612/28/2612.32725-wbc-agent-scaling-self-improving-agents-for-humanoid-whole-body-control) （8.5/10）
5. [Tail2Drive: A Collaborative Benchmark for Long-Tail Driving](/202612/28/2612.29206-tail2drive-a-collaborative-benchmark-for-long-tail-driving) （8.5/10）
6. [KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees](/202612/28/2612.19717-keytree-efficient-rl-post-training-for-interactive-robot-world-models-with-adaptive-prefix-trees) （8.4/10）
7. [VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction](/202612/28/2612.36944-vggt-confluence-frame-sinks-as-bridges-for-consistent-long-sequence-3d-reconstruction) （8.1/10）
8. [PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport](/202612/28/2612.34562-pixworld4d-unified-video-generation-and-4d-reconstruction-through-gaussian-transport) （8.1/10）
9. [RoboForcing: Streaming Action-Conditioned World Models across Embodiments](/202612/28/2612.28590-roboforcing-streaming-action-conditioned-world-models-across-embodiments) （7.9/10）
10. [SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes](/202612/28/2612.34448-scenegrow-progressive-feed-forward-reconstruction-of-temporally-consistent-driving-scenes) （7.8/10）
11. [Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators](/202612/28/2612.33148-logo-is-all-you-need-shortcut-learning-and-score-inflation-in-preference-tuned-video-evaluators) （7.7/10）
12. [DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling](/202612/28/2612.29789-dipa-wm-diffusion-policy-adaptation-with-continual-world-modeling) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
