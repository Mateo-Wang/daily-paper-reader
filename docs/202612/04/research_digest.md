# 宏观研究脉络与盲区反查

今日九轴精读围绕三个核心科学矛盾展开：**高维物理保真 vs. 端侧毫秒级实时**、**特权/大算力事后常识 vs. 部署期裸传感约束**，以及**多模态表面高分 vs. 因果接地真实度**。

**一、路线分化：从单系统“一步看全”转向快慢异频解耦与潜空间结构约束**
生成式世界动作模型正加速剥离推理期昂贵像素合成循环，同时以 [Galaxea G0.5](https://arxiv.org/abs/2608.11739v1)、[Praxis-1](https://arxiv.org/abs/2612.04352v1) 为代表的大规模自回归流基座与视频预训练体系继续推高通用操作上限。面向端侧延迟瓶颈，[OSWAM](https://arxiv.org/abs/2610.35850v1) 与 [GlanceWAM](https://arxiv.org/abs/2608.23927v3) 分别通过首帧想象锚点加特权未来蒸馏及稀疏异步潜前瞻压低推演延迟；[DINO-WAM](https://arxiv.org/abs/2611.41489v1) 揭示视觉表征空间紧凑型设计的成败关键；[PACT-VLA](https://arxiv.org/abs/2610.28019v1) 与 [SageVLA-D0](https://arxiv.org/abs/2612.02556v1) 则围绕预提交观测 FlowRes 验真与 10Hz/40Hz 共享 KV+力矩双系统稳住高频交互控制。面对 3D 与长时一致性，[SomaWAM](https://arxiv.org/abs/2612.04358v1)、[DriveBlox](https://arxiv.org/abs/2612.04169v1) 与 [CodecMem](https://arxiv.org/abs/2612.04174v1) 用骨架扭矩码、代码积木实例记忆及多尺度稀疏视频编解码记忆锚定长程回环不失真。

**二、机制与证据：强化微调与反思走向“因果门控 + 无冗余算力分配”**
在策略微调端，[CHORD](https://arxiv.org/abs/2612.02746v1) 证明浅队列去噪链复用加 KL 刹停即可零重演提效十倍，[层阶反事实信用分配 RL](https://arxiv.org/abs/2612.03011v1) 借世界模型虚构归因理顺长链贡献，[SGE](https://arxiv.org/abs/2612.02941v1) 与 [STEER](https://arxiv.org/abs/2611.00718v1) 则各自借助无偏 IPW 缩放增益回归和无难度标签跨路由对比砍掉一半多余推理或四分之一冗长 CoT。[CritiqueWheel](https://arxiv.org/abs/2612.02720v1) 进一步利用 KL 信息瓶颈迫使特权错题教师回归视觉原始证据再蒸馏给无特权学生。

**三、反例、口径边界与审计敲响警钟**
多篇严谨审计同时刺破表面虚高分：[READ 协议](https://arxiv.org/abs/2612.01612v1) 曝光雷达+视觉驾驶 VLM 面对跨帧点云替换平衡响应仅约 63%；[SafeRoute-MoE](https://arxiv.org/abs/2612.03080v1) 揭露 77.6%–85.3% 极端危险样本因负载均衡发生 MoE 路由坍缩；[关键步归因审验](https://arxiv.org/abs/2612.03212v1)、[分块扩散报警器剖析](https://arxiv.org/abs/2612.02664v1) 与 [PhysVideo](https://arxiv.org/abs/2612.03471v1) 分别说明机械臂真正卡胜负集中在极少关键步、分块失败检测器常见盲区以及纯文生视频物理核验率低至 1.6%；跨平台指标（如 [EmbodiVerse](https://arxiv.org/abs/2612.04362v1) 与各类 NAVSIM/LIBERO 口径）不可直接混比。

**四、可复用受控实验模板**
建议优先开展三组低改动对照实验：(1) 用 [LoopVGGT](https://arxiv.org/abs/2611.38227v1) 在存量 3D 前馈建图头试跑 2 步阻尼闭环与双流中间缓存对齐；(2) 用 [NSC](https://arxiv.org/abs/2612.03665v1)、[CrashTransfer](https://arxiv.org/abs/2612.03058v1) 与 [Adversa-Plan](https://arxiv.org/abs/2612.03231v1) 验证噪声空间避障与真实事故记忆反事实校验对端到端碰撞率的联合收益；(3) 用 [READ](https://arxiv.org/abs/2612.01612v1) 替换算子及 [4RROW](https://arxiv.org/abs/2612.01686v1) 4D 轨迹测评审计多传感融合底座真实接地度。

[累计研究地图](#/research/README)

## 待核查盲区

- 高频腕部六维力/足底触觉与车载长程 VLA 多步语义记忆的端到端实车长周期闭环联调仍稀缺（现有工作多在桌面或独立仿真分头验证）。
- 多传感器融合（Camera+LiDAR+4D Radar）在暴雨浓雾及跨帧故意篡改故障条件下的闭环规划安全降级验证不足。
- 无边界超长城市场景下 TTT/实例 KV 记忆库的硬实时芯片算力与功耗带宽曲线缺少量产车规级板卡（Orin/Thor）压测。
- 零示范纯仿真 RL（如 Neso/DexFactory）在高度非刚性柔性物体（衣物、线缆、散落物）上的 Sim-to-Real 物理断崖尚待填补。
- 小红书与部分 X/Twitter 闭门技术讨论因登录与反爬边界未覆盖，后续需要依托作者开源代码仓及技术博客补充跟踪。

## 下一轮研究问题与查询

- 4D millimeter-wave radar occupancy VLA causal grounding under adverse weather closed-loop eval
- 车端 Orin/Thor 实时流匹配规划模型 1-2 步噪声空间 CBF-QP 安全护栏延迟实测
- whole-body humanoid Unitree G1 tactile wrench feedback closed-loop manipulation with deformable cloth/cables
- autonomous driving MoE safety expert isolation false-positive braking vs collision mitigation trade-off
- test-time training fast weight scene memory multi-kilometer loop closure consistency on Waymo/nuScenes
- 具身长记忆 VLA 在外部干扰与跨块场景突变下的动作摘要与快照重采样鲁棒性
