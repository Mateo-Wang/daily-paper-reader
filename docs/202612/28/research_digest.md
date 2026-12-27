# 2026-12-28 研究摘要（Research Digest）

今天的具身智能、世界模型与自动驾驶前沿呈现出一条极其清晰的转向：**研究重心正从单纯堆砌模型规模与离线表征精度，转向对闭环决策全链路的因果解剖与局部精准干预**。在世界模型与规划侧，多篇工作共同撕开了“预测准不等于控得好”的隐性断层：基于 LeWM 的受控干预把同一候选池逐条真执行，直接暴露了动作编码零空间、执行裁剪、单帧隐速度和精英均值化四类失配，甚至出现固定池排序显著变好而闭环成功率反降的警示反例；JASPER 与 DualWM 同样从不同切面印证了这一鸿沟——前者在 40 项任务上测试期遮蔽未来平均仅损 1 个百分点，后者冻结视频主干虽保持相近离线误差，闭环到达率却从 16/20 断崖跌至 6/20；而在自动驾驶多路相机与多天气设定下，DreamJEPA 将像素解码换为带双层防塌缩的潜预测后大幅反超 DreamerV3，却在特权 BEV 地图上发生胜负反转，说明表征学习的目标必须与观测信噪比和决策相关性严格匹配。

围绕世界动作模型（WAM）的高昂算力与双目标干扰，今日几项机制创新从**推理时机、特征层级、接口校准与梯度释放**四个维度给出了高度互补的解法。PAD-WAM 用自适应定价的混合轨迹强化学习让策略自己决定何时跳过未来预测，在预测率与随机路由持平时依然靠状态感知路由净赢 4 个百分点；CPAR 以当前帧作锚一步回归未来并把视频中层几何与末层动态拆喂给轻量两级解码器；《Diagnose Before You Distill》则提醒社区在花大价钱跑蒸馏之前先查清少步推理的接口失配，单靠对齐噪声强度与时间标签、修正端点速度残差就能免训练提速十倍并反超蒸馏学生模型；DAGR-WAM 更进一步在训练初期仅用一行停梯度阻断随机动作网络回传视觉主干，不增任何推理开销即显著抬升跨扰动稳健性。与此同时，针对操作失败、跨域偏移与语言坐标捷径，CALM、DomainADEPT、相对方位词配 18 分钟自由运动以及极简单应性增强 SHARP 共同指向一个务实原则：先判断哪一环失效、哪一环可复用，再做最小限度的局部干预——无论是靠末段失败的几何支架方向纠偏、冻结源价值只训集成动力学，还是用腕部稳定视角配合低成本外摄单应性扰动，往往比全盘重训或重型三维渲染来得更准更稳。

面向真机落地的空间几何与闭环基准正在立起更严格的**可观测性与物理时钟纪律**。在三维建图与几何接地方向，StateVLA 明确拆分占用表面、射线已知自由空间与未观测盲区，VGGT-Confluence 将前端跨窗帧汇聚桥接与后端层级尺度约束分开验证，而异构跨楼层多机基准 NeuROAM 则揭露了弱网断联偶然滤掉跨楼层假回环后、重访覆盖暴跌却让轨迹 ATE 表面变小的统计陷阱。在全身与整车闭环评测上，人形基准 AWKN-Mark 用可撤销的阶段物理判据拉开了整任务同为零分的策略差距，并量化了仿真相对真机的系统性低估；跨车型自动驾驶横向控制基准则用 1,680 次试验暴露出高分采样控制器在皮卡上完赛率雪崩且求解全面突破 50 ms 预算的现实落差。值得注意的是，各工作汇报的耗时口径各不相同——CPAR 的 91.47 ms 是 A100 单次前向、CALM 的 102 ms 是帧到指令、横向控制基准的同步仿真则未将求解超期注入真实执行延迟——唯有把失败分母、覆盖率与真实物理时钟并列审视，才能避免被单一离线分数误导。

## 今日入选论文速览（28 篇）
- **Learning from Last-Mile Failures in Fine-Grained Robotic Manipulation** (`2612.30370`, 8.86/10)：把末段失败轨迹接入世界动作模型对比去噪引导，无需步级标注即大幅拉升真机精细操作成功率
- **Demystifying Cross-Domain Policy Adaptation with World Models** (`2612.31964`, 8.68/10)：拆清跨域适配中价值迁移与规划采集各自贡献，用动力学集成和栓系微调大幅拉升真机适应率
- **Everett: Exact and Efficient State Restoration for Autoregressive World Models** (`2612.40198`, 8.66/10)：利用层间依赖三角形与分层锚点实现视频世界模型毫秒级无损回滚，比全重算提速高达 26 倍。
- **How World Models Misjudge Actions: A Case Study of LeWM** (`2612.32755`, 8.64/10)：把同一候选动作池逐条真执行并分层干预，彻底拆穿世界模型离线误差与闭环规划脱节的四大病根
- **NaviWAM: Coupled World-Action Prediction for Embodied Navigation** (`2612.30565`, 8.62/10)：用共享双流预测器把下一帧特征预测与导航轨迹耦合训练，推理期零额外开销，RxR-CE 冲上 63.6 SR。
- **A Few Minutes of Robot Motion Make Location Words Usable for a VLA** (`2612.23524`, 8.56/10)：揭穿 VLA 刷榜全靠背固定坐标，用相对方位词配 18 分钟无抓取运动拉升换位成功率
- **GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving** (`2612.28461`, 8.56/10)：用射线几何先验与双向交互单阶段联合生成环视相机和激光雷达，nuScenes FID/FVD 压低至 2.72/8.83。
- **WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control** (`2612.32725`, 8.52/10)：在固定全身底层控制器上让智能体自演化出 188 项人形技能，LLM 耗时骤降 92 倍并在宇树 G1 真机闭环落地。
- **DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras** (`2612.37926`, 8.48/10)：以 JEPA 潜预测配双层防塌缩替换像素解码，在多路相机驾驶中大幅反超 DreamerV3
- **Tail2Drive: A Collaborative Benchmark for Long-Tail Driving** (`2612.29206`, 8.46/10)：法雷奥推出含 75 个极端长尾场景的 CARLA 闭环基准，六款顶尖驾驶策略成功率暴跌至不足 9.3%。
- **KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees** (`2612.19717`, 8.42/10)：将机器人世界模型 GRPO 后训练组织成物理感知自适应前缀树，单卡提速近 6 倍且保持梯度逐位精确。
- **PAD-WAM: Predict As Needed in World Action Model** (`2612.14844`, 8.42/10)：让世界动作模型用强化学习按状态动态开关未来预测，省下四成预测算力且大幅拉升真机成功率
- **Diagnose Before You Distill: Few-Step World-Action Models Without Training** (`2612.17052`, 8.38/10)：拆穿世界动作模型少步退化的三大接口失配，免训练修复即提速十倍并反超蒸馏学生模型
- **AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation** (`2612.41209`, 8.32/10)：构建人形全身移动操作阶段级物理评测与撤销计分机制，实测仿真到真机排序一致性
- **DAGR-WAM: Delayed Action-Gradient Release for World Action Models** (`2612.14879`, 8.20/10)：在世界动作模型联训前期阻断动作梯度回传视觉主干，不增任何推理开销即把跨扰动成功率拉升 6 点
- **VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction** (`2612.36944`, 8.14/10)：借 VGGT 参考帧汇聚标记做免训练跨窗桥接，配层级稀疏尺度约束压低千帧漂移
- **Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs** (`2612.25825`, 8.12/10)：仅用毫秒级二维单应性扰动外摄并固定腕摄，免三维重建让 VLA 跨视角追平重型合成法
- **PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport** (`2612.34562`, 8.08/10)：小米汽车等团队用高斯传输打通视频扩散与 4DGS 重建，稀疏单目即可渲染任意视角与时刻的动态场景。
- **NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements** (`2612.40204`, 8.02/10)：发布异构多机跨楼层协同 SLAM 与真实通信基准，揭示断联滤假回环致误差反降陷阱
- **Cross-Vehicle Benchmarking of Lateral Path-Tracking Controllers for Autonomous Driving: Tracking Accuracy, Steering Oscillation, and Computational Feasibility** (`2612.24035`, 7.96/10)：跨皮卡与跑车实测十款横向控制器 1,680 局，揭露采样优化全员超期与跨车型失稳
- **RoboForcing: Streaming Action-Conditioned World Models across Embodiments** (`2612.28590`, 7.94/10)：把人手和机械爪动作统一投影为 2D 关键点轨迹，用 30B MoE 蒸馏 4 步流式世界模型，手部误差直降近七成。
- **SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes** (`2612.34448`, 7.82/10)：把分段高斯渐进融合成全局背景与规范动态车体，并加梯度条件精修，Waymo 16 秒 FID 降到 48.46。
- **CPAR: Current-Anchored Future Prediction with Progressive Action Refinement for World Action Models** (`2612.35237`, 7.80/10)：用当前隐状态作锚一步回归未来并分层注入轻动作解码器，把世界动作模型前向耗时压到百毫秒内
- **JASPER: Joint Action-State Prediction with Embedding Regularization** (`2612.40588`, 7.76/10)：以活编码器、无动作条件未来流与双项防塌缩改造流匹配 WAM，可在无动作标注视频上联合获益
- **Logo Is All You Need? Shortcut Learning and Score Inflation in Preference-Tuned Video Evaluators** (`2612.33148`, 7.74/10)：390 对视频因果审计揭露 VideoScore-v1.1 存在水印/灰块捷径，贴个半透明 Logo 竟能让质量分虚高 1.07 分。
- **DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network** (`2612.29191`, 7.72/10)：让视频扩散首步同步预测 DINOv2 特征，单网络兼顾特征空间规划并改善腕部视频生成
- **DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling** (`2612.29789`, 7.70/10)：将世界模型拆分为冻结上下文编码器与持续适应动力学适配器，破解扩散策略在在线强化学习中的条件漂移难题。
- **StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models** (`2612.34336`, 7.62/10)：动作解码全程保留点云支撑并解耦任务语义与等变几何场，大幅增强 VLA 复合抗扰能力
