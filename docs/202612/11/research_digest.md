# 2026-12-11 研究脉络简报

2026-12-11 共初筛 222 篇未见候选，全文精读 12 篇并经三维锚点校准与代码闸门筛选，最终入库 6 篇（驾驶 4 篇、具身机器人 2 篇；优先精读 3 篇）。今日主线高度聚焦于**零额外推理延迟的 3D 几何内化与闭环 RL 算力加速**：GeoAuto（8.68）以训练期输出级点图与类别无关占据监督显著提升纯视觉驾驶 VLA 规划且推理期零开销；Speculative Rendering（8.56）将投机解码引入生成式驾驶仿真闭环 GRPO 采样，削减 42% H100 算力成本；Steer-S1（8.42）通过 6,500 小时可引导预训练与 GPM 打通前沿 VLM 与 WAM 的高效协同；此外，HARP+FLUTE（8.32）、Out of Nowhere（8.18）与 RoboLive（8.08）分别在事后反思改进、Euro NCAP 风格遮挡儿童压力测试以及 VLM 注意力免解码实时操作上给出扎实实证。

## 今日入库一览

| 论文 | 赛道 | 综合分 | 推荐层级 | 核心机制与启发 |
| :--- | :--- | :---: | :---: | :--- |
| [2612.15210 GeoAuto：面向自动驾驶 VLA 的输出级几何监督](/202612/11/2612.15210-geoauto-output-level-geometry-supervision-for-driving-vlas.md) | Autonomous Driving | 8.68 | 优先精读 | 在训练期用离线 LiDAR 与 3D 框构建像素级点图、类别无关占据体素和场景流作为输出级几何监督，推理期彻底移除全部几何头，使纯视觉驾驶 VLA 以零额外延迟获得显著规划提升。 |
| [2612.13933 面向生成式驾驶仿真器的可扩展轨迹采样：投机渲染](/202612/11/2612.13933-scalable-rollout-generation-for-generative-driving-simulators.md) | Autonomous Driving | 8.56 | 优先精读 | 借鉴大模型投机解码思想，在生成式驾驶仿真闭环 RL 采样中让仿真器提前并行渲染未来观测，并通过状态验证器复用命中帧，将单步仿真延迟从 364 ms 降至 138 ms、GRPO 采样算力成本降低 42%。 |
| [2612.15277 Steer-S1：通过可引导预训练扩展世界-动作模型](/202612/11/2612.15277-steer-s1-scaling-world-action-models-via-steerability-pretraining.md) | Embodied Robotics | 8.42 | 优先精读 | 构建 6,500 小时对齐子任务指令、目标框与 2D 末端轨迹的 SteerData 语料，并提出引导进度建模（GPM），让世界-动作模型既能独立精细操作又能高效响应外部前沿 VLM 引导，在 RoboDojo 上减少 96% 以上 VLM token 且提速最高 22 倍。 |
| [2612.13865 HARP：事后反思自主改进机器人策略](/202612/11/2612.13865-harp-hindsight-reflection-autonomously-improves-robot-policies.md) | Autonomous Driving | 8.32 | 推荐阅读 | 提出事后 VLM 反思框架 HARP 与测试时前瞻验证器 FLUTE，把失败或高风险驾驶 rollout 转化为子任务级语言纠偏以在线更新高层策略，在 Bench2Drive 与 Fail2Drive 困难子集上分别带来 8.5% 与 17.5% 的性能提升。 |
| [2612.14180 凭空出现：面向驾驶模型压力测试的几何接地免训练弱势道路使用者插入](/202612/11/2612.14180-out-of-nowhere-geometry-grounded-training-free-insertion-of-vulnerable-road-users-for-stress-testing.md) | Autonomous Driving | 8.18 | 推荐阅读 | 提出无需训练的几何接地视频扩散插入管线与 Euro NCAP 风格基准 OoN-Bench，通过遮挡车潜变量锁定实现逼真儿童冲出测试；实测 4 个开源驾驶模型在儿童可见 1 秒后仅 35–71% 能感知到，且规划轨迹几乎不因儿童出现而避让。 |
| [2612.15093 RoboLive：通过潜空间接地实现视觉-语言模型的实时机器人操作](/202612/11/2612.15093-robolive-real-time-robot-manipulation-with-vision-language-models-through-latent-grounding.md) | Embodied Robotics | 8.08 | 推荐阅读 | 提出 Latent2Target 轻量级视觉探针，在冻结通用 VLM 完成 prefill 后直接从内部注意力图读取连续动作目标（免 token 解码、比解码框快 17 倍），配合 20 Hz 伺服与 5 Hz 接地的双速率框架，在动态抓取与不暂停 LIBERO-PRO 上大幅领先现有具身智能体并零样本迁移至真机。 |
