# 宏观研究脉络与盲区反查

今天集中核验 33 篇全文本论文后，可以清晰看到自动驾驶与具身智能正经历一场从“端到端玄学调包”回归**结构分解、界面解耦与统计铁律**的机制纠偏。按核心矛盾拆解四条主线：

**1. 世界模型与多模态底座：什么该当训练监督，什么才配进动作控制接口？**
长期以来，世界动作模型与多模态 VLA 陷入“全量特征硬塞进共享主干”的误区，结果被光照纹理、静态触觉形变或先验污染带偏。三项核心工作从不同模态给出了同一解法——**把重构/对齐留作训练期孤立监督，把动作接口锁死在不可替代的结构信号上**：[SeGo-WAM](https://arxiv.org/abs/2611.35609v1) 用非对称注意力掩码把 RGB 外观预测与动作专家完全隔离，在推理期零精度损失砍掉 RGB 支路并提速 30.8%；[La-JEPA](https://arxiv.org/abs/2611.08156v2) 直接放弃像素 VAE，在 V-JEPA 2.1 时空表征中原生训练双塔策略，比视频生成 WAM 快 2–5 倍并揭露官方 LIBERO-Plus 文本指令泄露；[TacInno](https://arxiv.org/abs/2611.26405v3) 则以条件 VQ-VAE 减去 97% 可被视觉与动作预测的触觉挤压，只监督“触觉新息”，并用单向遮罩把训练目标与推理期剥离。同方向上，[SGMR](https://arxiv.org/abs/2611.35591v1) 证实直接向 VLM 共享层注入 3D 教师对齐会破坏原生语言先验，[FOCUS](https://arxiv.org/abs/2611.35840v1) 用训练期渐退注意力偏置自蒸馏替代输入层硬画框，[LingBot-Touch](https://arxiv.org/abs/2611.12806v1) 与 [BirdDreams](https://arxiv.org/abs/2611.14815v1) 则分别用指尖球面 5D RoPE 与共生成正交 BEV 打通了异构触觉与反事实闭环驾驶。然而，[Counterfactual JEPA Audit](https://arxiv.org/abs/2610.02860v1) 泼来一盆必读冷水：41.5% 动作差异甚至没跨过像素栅格量化，潜空间低 MSE 和高有效秩也会掩盖动作通路旁路；而 [VideoCoS](https://arxiv.org/abs/2611.35375v1) 划清了显式三维代码与隐式视频的临界线——视角推理稳赢，计数排序与非刚体物理稳输。

**2. 物理接触、流形与实时执行：从“均匀平滑”转向“尖锐边界与积分守恒”**
在精密插拔与高速闭环中，端到端“黑盒连续动作块”正在显露硬伤：[Models Matter](https://arxiv.org/abs/2611.35929v1) 用两年 72.6 万次真机试验直白证实，缺本体—阻抗—工艺结构的深度 RL 在亚毫米公差下系统崩溃且损毁硬件；[Boundary Fragility](https://arxiv.org/abs/2611.35684v1) 把分块与后训练失效锁定在接触自锁时延、指垫压缩死区和 RL 开局分支塌缩三处边界，靠局部干预而非全局缩块修复；[CarryQ](https://arxiv.org/abs/2611.35389v1) 改写离散分词误差目标，以 4 行无参进位换取末端积分漂移大降；[AngularFM](https://arxiv.org/abs/2611.35721v1) 揭示欧氏 $\sin/\cos$ 流匹配因穿盘遭 $1/r$ 放大，改用单位圆标量角速度正交积分；自动驾驶越野接口 [FastRoverVLA](https://arxiv.org/abs/2611.26242v1) 在 16–20 倍加速同时，用纯运动持久基线与灰图对照证明开环基准往往被自车状态惯性统治。

**3. 异步记忆、长程协同与形式安全**
长程与多智体协作聚焦“有界记忆与历史重放”：[EM-WAM](https://arxiv.org/abs/2611.35690v1) 与 [MemJev](https://arxiv.org/abs/2611.35688v1) 用 GDN 递归状态实现恒定显存与 158 ms 决策（同时诚实暴露对无效动作和精细插入的乏力）；[APLaW-V2X](https://arxiv.org/abs/2611.35487v1) 以 1,057 字节令牌加源时刻重放同化迟到路侧报文；安全端 [LBS](https://arxiv.org/abs/2611.13227v1) 把整条行为走廊阻挡交给潜空间软障碍重择模态，而非仅靠路径 CBF-QP 死顶；全身与灵巧控制方面，[Perceptive SONIC](https://arxiv.org/abs/2611.35752v1) 与 [COACT](https://arxiv.org/abs/2611.35808v1) 分别用冻结 BFM+前瞻净空和粗细 SDF 重定向推进，但二者均揭示严苛无碰撞或外部追踪依赖的落地缺口。

**4. 评测科学、复现与可验证进化边界**
本轮最大共识在于“严禁在循环内自裁”：[SealedLoop](https://arxiv.org/abs/2611.33794v1) 借助循环外密封裁判与随时有效投注序列检验拆穿自改进假增益与跨城迁移退化；[Robotics Transfer Census](https://arxiv.org/abs/2611.35605v1) 审计 185 项迁移主张发现仅 8.1% 报离散度、作者独立复现为 0；[Expected Gaussian IG](https://arxiv.org/abs/2611.36030v1) 拆穿生成式弯曲路径假增益；[LongWM-Bench](https://arxiv.org/abs/2611.36088v1) 证实短视窗与表观连贯掩盖了长程失忆与零自发物理演化；[CrashDojo](https://arxiv.org/abs/2611.35682v1) 用事故先验与绝对时钟修正对抗仿真中的他车自杀式跑偏；[RoboFACTS](https://arxiv.org/abs/2611.35798v1) 以契约门控挡住将误差拉高 7%–28% 的静默坏试验。结合以上反例，下一阶段实验必须把**去文本泄露清洗、纯运动惯性对照、等幅状态扰动比值、密封验证池与全轨迹物理碰撞审计**固定为基线常规检查。

[累计研究地图](#/research/README)

## 待核查盲区

- 高速与强交互驾驶场景下多代闭环自改进与真实交通流中的 SealedLoop 密封裁判样本预算瓶颈（当前实车仅验证单步 IL->RL 且在封闭无障碍弯道）
- 非视觉外部追踪下的机载视觉全身协同搬运与人形全向无磕碰（collision-free）台阶攀爬（Perceptive SONIC 无磕碰代理仅 28.06%，COACT 真机依赖 VIVE Tracker）
- 异步分布式数采与长程递归记忆下的“无视觉闪烁静默失效”及长序列精确计数记忆（EM-WAM 在 Press Button No-op 仅 15%，Ordered Card 落后全历史策略）
- 车载与边缘端的 DiT/视频 WAM 低比特量化（QuoRem 仅在 20–28 步静态文生图验证，尚未覆盖视频时间注意力或少步蒸馏模型）与电容式/手掌触觉传感表征覆盖度
- 跨社交平台（X/Twitter 与小红书）登录后实时一线学者动态的直接获取受限，存在最新开源仓库微调技巧追踪滞后盲区

## 下一轮研究问题与查询

- 闭环交通仿真中如何实现高对抗反应式汇入（C5 merge）与多车博弈而不退化为日志回放？ (adaptive query: reactive traffic merge cut-in world model closed-loop benchmark)
- 无需 VIVE 等外部动捕、仅靠机载视觉/深度的人形全身协同操作与多点接触规划近期有何实车突破？ (adaptive query: onboard vision humanoid loco-manipulation multi-contact whole-body control)
- 如何针对时空视频 DiT 与动作 DiT（如 Wan2.2 / Cosmos / Fast-WAM）做跨帧注意力与 AdaLN 均值的低比特动态精度切换？ (adaptive query: video diffusion transformer W4A4 dynamic precision quantization edge deployment)
- 如何测量并保证多模态 VLA/AC-JEPA 在物理状态分叉下的方向对齐反事实动作因果性与跨帧传感器真实年龄鲁棒性？ (adaptive query: counterfactual action sensitivity directional alignment sensor age async VLA)
- 面向零可验证真值或开放长程具身任务的无验证器测试时进化与密封顺序验收机制如何加速收敛？ (adaptive query: verifier-free test-time scaling anytime-valid sequential evaluation embodied)
