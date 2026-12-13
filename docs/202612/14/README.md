# 日报 · 2026-12-14

- 最近生成时间：2026-12-13 16:19:24 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：13
- 精读区：13
- 速读区：0

## 今日简报（AI）
今日研究沿着**世界模型几何解耦与可信度审计、具身数据与闭环强化学习、以及端侧测试时适应**三条主线齐头并进。在物理世界底座的真实性与持久性审计上，**DriveOddsBench** 以预注册精确秩检验与自编码器对齐读数实测 11 款驾驶世界模型，揭穿全员严重低估不确定性且缩放无法自然改善概率校准；**Acting Without Knowing** 跨千余交互物理任务揭示前沿多模态模型“会解题但不懂后果”，新动作迁移甚至逊于静止猜测。与之呼应，**One Latent World** 将紧凑极坐标潜网格与直接射线解码解耦，跨异构激光雷达实现零样本感知跃升；**ONTO（Being Before Seeing）** 以“先立 3D 几何骨架、后挂载体素面外观记忆”的范式将 20 分钟长程重访闭环 PSNR 推升至 22.5–24.6 dB；**WAM-Sim0.1**、**LandV** 与 **PanDWM** 则分别从三层持久化记忆叠加在线流匹配 RL、30/10 非对称视频-无 VAE 雷达双向互惠对齐，以及双半幅全景带配多光心 4D 高斯抬升三条路径推进可控多模态驾驶仿真。

在具身操作的数据缩放、分层协同与真机闭环后训练上，**Lend Me Your Hands** 通过严格单变量受控实验厘清第一视角人类视频配方，证明逐帧相机系、SKEL 解剖学臂关节与免标定后置 PRoPE 可令 17.5k 小时纯人类预训练在零机器人预训练下逼近机器人预训练近九成增益；**WEVO** 利用 3DGS 仿真冷启动与 11 小时失败 Play 中期训练对齐 20 条真机轨迹，在视频世界模型内跑通闭环稠密 DICE-RL，将 Unitree G1 真机成功率从 23.3% 跃升至 75.0%（同时反证直接仿真 RL 会崩至 10.0%）；**PAT** 将云端编排蒸馏至本地 FP8 模型并以无工具在策略自举配回放微调 VLA，在八大基准与盲测真机上大幅超越脚本演示与 RECAP；**DC-HIL + VRA** 则把人工接管精准路由至冻结 VLA 的残差监督、接管前反事实降权与自适应权限边界，单卡将真机精密插孔与移位压杆成功率推上 70%–80%。

在端侧推理加速与三维测试时适应上，**AdaVGGT** 冻结前馈几何主干、仅对深度与位姿头注入低秩 LoRA 并跨重叠时间块因果延续优化器动量，在 KITTI Odometry 上将追踪误差直降 66% 至 6.15 m 并全面超越 ORB-SLAM3，同时详尽剖析了未标定内参引发的光度退化陷阱；**PCP** 则以仅 1.9 ms 的标定动作投影先验与多阶滑窗协方差取代传统视觉显著性剪枝，砍掉七成 VLA 视觉令牌实现 1.5 倍端侧提速，并在真机视觉扰动下反向超越未剪枝原模型。

## 精读区
1. [One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding](/202612/14/2611.30007-one-latent-world-for-heterogeneous-lidars-a-scan-pattern-agnostic-4d-world-model-via-direct-ray-deco) （8.8/10）
2. [DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?](/202612/14/2611.29275-driveoddsbench-are-driving-video-world-models-aligned-with-real-world-odds) （8.7/10）
3. [Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models](/202612/14/2612.15069-lend-me-your-hands-exploring-egocentric-only-pretraining-of-world-action-models) （8.6/10）
4. [Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds](/202612/14/2612.07009-being-before-seeing-persistent-video-worlds-on-geometric-scaffolds) （8.6/10）
5. [AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT](/202612/14/2612.03732-adavggt-self-supervised-test-time-adaptation-of-vggt) （8.5/10）
6. [WEVO: World Model-Enabled VLA Optimization for Whole-Body Loco-Manipulation](/202612/14/2611.25251-wevo-world-model-enabled-vla-optimization-for-whole-body-loco-manipulation) （8.4/10）
7. [PAT: A Local Physical Agent That Teaches Its Own VLA](/202612/14/2612.04896-pat-a-local-physical-agent-that-teaches-its-own-vla) （8.2/10）
8. [WAM-Sim0.1: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation](/202612/14/2611.07939-wam-sim01-world-anchored-memory-meets-online-rl-for-consistent-and-realistic-driving-simulation) （8.2/10）
9. [LandV: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture](/202612/14/2611.38945-landv-multimodal-world-modeling-for-autonomous-driving-via-modality-aligned-asymmetric-dual-stream-a) （8.1/10）
10. [Acting Without Knowing: Multimodal Models Do Not Yet Understand the Consequences of Their Actions](/202612/14/2612.10187-acting-without-knowing-multimodal-models-do-not-yet-understand-the-consequences-of-their-actions) （8.0/10）
11. [PanDWM: Panoramic 4D Driving World Models](/202612/14/2611.19857-pandwm-panoramic-4d-driving-world-models) （7.9/10）
12. [Beyond Visual Saliency: Physical Consistency-Guided Token Compression for Robust Vision-Language-Action Models](/202612/14/2612.06518-beyond-visual-saliency-physical-consistency-guided-token-compression-for-robust-vision-language-acti) （7.8/10）
13. [Dual-Channel Human Intervention Learning and Variable Residual Authority for Frozen-VLA Residual RL](/202612/14/2612.05206-dual-channel-human-intervention-learning-and-variable-residual-authority-for-frozen-vla-residual-rl) （7.8/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
