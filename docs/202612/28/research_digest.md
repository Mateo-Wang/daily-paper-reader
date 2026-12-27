# 2026-12-28 研究摘要（Research Digest）

今日研究围绕**世界模型底层系统算力突破、几何感知多模态驾驶仿真与超长序列 3D/4D 重建，以及具身全身自演化与评测防捷径审计**三条核心脉络全面推进。在世界模型推理与后训练系统底层，**Everett**（UCLA+DiDi+Intel）发掘滚动自回归视频模型在层粒度的固定跨度依赖三角形，以极简谱系锚点与分层隐状态物化实现任意历史块逐位无损回滚，将首帧恢复延迟压低高达 11 倍、较重算快 26 倍且可回溯历史扩容 24–1,441 倍；**KeyTree** 则把交互式机器人世界模型的 GRPO 后训练组织成物理感知自适应前缀树，借无拷贝 RoPE 重基、投机分叉与空间噪声预测头将 1B DROID 世界模型训练提速 9.3–10.0 倍、整轮更新提速近 6 倍且保持重要性比严格等于 1.0；而在离线到在线扩散策略适应上，**DiPA-WM**（UC Davis+TRI）把世界模型拆分为冻结上下文编码器与持续在线更新动力学适配器，从源头化解扩散去噪条件漂移并在 MuJoCo、双臂操控与 CARLA 驾驶导航全线提升多款扩散/流匹配策略。

在自动驾驶多模态生成、长程三维重建与长尾安全评测上，**GMWorld**（北大深研院+引望智能）通过射线几何先验（RGP）、双向几何交互（BGI）与可靠性精修（RGR）单阶段联合生成环视相机与 32×1024 LiDAR，以 2.72 FID / 8.83 FVD 刷新 nuScenes 表现并推出 X-Metric 跨模态几何一致性评测；**VGGT-Confluence** 揭示 VGGT 参考帧 Camera/Register token 的“帧汇”现象，免训练构建选择性跨窗通信与分层尺度锚点，在 4,541 帧 KITTI 全序列将平均 ATE 压至 15.891 m、峰值显存省 66.2%；**PixWorld4D**（小米汽车+上交+CMU）以光流+深度驱动的高斯传输双向耦合 Wan2.2 视频生成与 4DGS 重建，全面领先 DyCheck/TUM-Dynamics 与 TAPVid-3D；**SceneGrow**（同济+51Sim）结合可见性感知全局高斯增长与离线高斯教师蒸馏精修，把 Waymo 16 秒新视角 FID 降至 48.46 并零样本迁移 Argoverse 2；评测端，法雷奥 **Tail2Drive** 推出 75 个极端非标长尾场景的协作式 CARLA 1.0 闭环基准，六款在 Bench2Drive 拿到 67–89% 的顶尖端到端与 VLA 策略在长尾中成功率断崖跌至 1.3–9.3%。

在具身导航、跨本体流式世界模型、人形自演化与视频裁判审计方面，**NaviWAM**（北大+Galbot，ICLR 2027）用共享双流预测器耦合导航轨迹与下一帧潜特征预测，既能吸收无动作视频做离线域自适应（VLNVerse 零动作标注提分 6.91/7.07 点），又在部署期关闭视频流零开销推理，RxR-CE 冲上 63.6/52.5；**RoboForcing** 把人手与多本体机械爪统一投影为图像平面 2D 关键点轨迹，借 30B/2.9B 稀疏 MoE 与双向教师自推演分布对齐将 4 步流式生成反超 40 步因果教师 0.45 dB 且手部控制误差较 Cosmos3 狂降近七成；**WBC-Agent**（USC）在冻结 ScaleBFM 全身控制器上经 1,372 智能体小时自演化出 188 项带回归保护的人形技能，在线 LLM 耗时直降 92 倍并在宇树 G1 真机闭环落地；最后，**Logo Is All You Need?** 以 390 对视频因果审计揭露 VideoScore-v1.1 贴一枚半透明水印或中性灰块即可虚高 +1.07 分的严重捷径漏洞，并给出零掉点的补丁不变微调修复方案。

## 今日入选论文速览（12 篇）
- **Everett: Exact and Efficient State Restoration for Autoregressive World Models** (`2612.40198`, 8.66/10)：利用层间依赖三角形与分层锚点实现视频世界模型毫秒级无损回滚，比全重算提速高达 26 倍。
- **NaviWAM: Coupled World-Action Prediction for Embodied Navigation** (`2612.30565`, 8.62/10)：用共享双流预测器把下一帧特征预测与导航轨迹耦合训练，推理期零额外开销，RxR-CE 冲上 63.6 SR。
- **GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving** (`2612.28461`, 8.56/10)：用射线几何先验与双向交互单阶段联合生成环视相机和激光雷达，nuScenes FID/FVD 压低至 2.72/8.83。
- **WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control** (`2612.32725`, 8.52/10)：在固定全身底层控制器上让智能体自演化出 188 项人形技能，LLM 耗时骤降 92 倍并在宇树 G1 真机闭环落地。
- **Tail2Drive: A Collaborative Benchmark for Long-Tail Driving** (`2612.29206`, 8.46/10)：法雷奥推出含 75 个极端长尾场景的 CARLA 闭环基准，六款顶尖驾驶策略成功率暴跌至不足 9.3%。
- **KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees** (`2612.19717`, 8.42/10)：将机器人世界模型 GRPO 后训练组织成物理感知自适应前缀树，单卡提速近 6 倍且保持梯度逐位精确。
- **VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction** (`2612.36944`, 8.14/10)：发现 VGGT 帧汇注意力现象，免训练构建跨窗通信与分层尺度锚点，4,541 帧 KITTI 驾驶重建零漂移。
- **PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport** (`2612.34562`, 8.08/10)：小米汽车等团队用高斯传输打通视频扩散与 4DGS 重建，稀疏单目即可渲染任意视角与时刻的动态场景。
- **RoboForcing: Streaming Action-Conditioned World Models across Embodiments** (`2612.28590`, 7.94/10)：把人手和机械爪动作统一投影为 2D 关键点轨迹，用 30B MoE 蒸馏 4 步流式世界模型，手部误差直降近七成。
- **SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes** (`2612.34448`, 7.82/10)：把分段高斯渐进融合成全局背景与规范动态车体，并加梯度条件精修，Waymo 16 秒 FID 降到 48.46。
- **Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators** (`2612.33148`, 7.74/10)：390 对视频因果审计揭露 VideoScore-v1.1 存在水印/灰块捷径，贴个半透明 Logo 竟能让质量分虚高 1.07 分。
- **DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling** (`2612.29789`, 7.70/10)：将世界模型拆分为冻结上下文编码器与持续适应动力学适配器，破解扩散策略在在线强化学习中的条件漂移难题。
