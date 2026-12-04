# 宏观研究脉络与盲区反查

今日入库的 45 篇全文核验文献集中围绕一个核心科学矛盾展开：**表征冗余与闭环失配**——当驾驶与具身大模型靠离线日志刷高开环分时，真实物理部署却频频在地点记忆幻觉、盲区外生噪声、长程状态遗忘以及毫秒级控制延迟上摔跟头。

**一、评测审计与闭环真相的全面祛魅**。过去隐而不显的榜单水分被多条硬核基准同日拆穿：在驾驶侧，[GeoSplit-NAVSIM](https://arxiv.org/abs/2611.28177v2) 证实在 200 米地理隔离与同场景 NSIT 对照下，即便关掉辅助地图监督，端到端规划器仍在视觉盲区背诵街景地形，虚高 3.4–6.1 PDMS；[QG-3DGC](https://arxiv.org/abs/2612.05038v1) 用同 `(r, |φ|)` 配对清洗 SemanticKITTI 问答并按近轴 Beer-Lambert 物理光程分离固有环境盲区 `U_env` 与模型无知 `U_model`，揭露 72B 通用大模型在物理盲区近乎随机猜想（51.76% AUROC）。在具身与世界模型侧，[WBench-Long](https://arxiv.org/abs/2612.05396v1) 实测 17 个世界模型跨越 1 小时的往返重访，证实视觉画质仅与长程空间记忆弱相关（静止基线竟刷出 76.38 分），10 分钟后最强模型重访通过率也跌至 19.39%；[ManiGuard](https://arxiv.org/abs/2608.17386v1) 用 LTLf 自动机按参与度拆解安全违规，指出零样本基线约八成安全来自“不动弹的空安全”，且仿真仅能排序策略优劣（SSR `r=0.88`）而非直接预测真机违规绝对频次（`r=0.09`）；[VLM-VLA-Bench](https://arxiv.org/abs/2612.05699v1) 则用反事实激活补丁将 VLM 向 VLA 的因果迁移锚定在中段第 14 层前后，并暴露多视角时序相关性滑坡（`r=0.845 → 0.694`）。

**二、世界动作模型（WAM）的去噪瘦身与记忆重构**。面对“重建全像素反拖闭环控制”这一争议，[MinSu-WAM](https://arxiv.org/abs/2612.05187v1) 率先用 nuScenes 850 场景统计证实 73.80% 的 3D 体素属于规划无关的外生背景，从而彻底放弃观察解码器、改用安全代价加权双模拟空间，与依靠无 EMA 的 SIGReg 防坍缩及一步均值流把训练成本狂降 88.1% 至 190 卡时的 [Latent-WAM++](https://arxiv.org/abs/2611.10632v1)、规划条件化沙盘重排 [ActWorld-JEPA](https://arxiv.org/abs/2611.16579v1) 及 21M 超小循环参数 [LoopDrive](https://arxiv.org/abs/2612.06316v1) 一道转向轻量紧致潜表征；同时 [CLoSe-WAM](https://arxiv.org/abs/2612.05381v1) 用“在线闭环纠偏+反事实孪生对+4 周期转向增益校准”把 16B 驾驶 WAM 闭环分由 50.1 拉到 75.8。在视频模拟器端，[VivaWorld](https://arxiv.org/abs/2611.33591v1)、[AnyFlow 2.0](https://arxiv.org/abs/2612.05524v1) 与从零不到 50 卡时练出 8.81 FPS 互动沙盘的 [WDDQ](https://arxiv.org/abs/2612.06312v1) 分别从 3D 物体锚定、33B 单阶段曲率蒸馏和 4×32 深压缩破局。

**三、具身表征统一、推理提速与闭环 RL 协同**。视觉编码与动作接口正在从重型混拼走向精准解耦：[SdLIP](https://arxiv.org/abs/2612.02243v1) 用单塔内 32 个侧边语义 Token 保护 DINOv3 几何；[PVGT](https://arxiv.org/abs/2612.03790v1) 按注意力头数对齐亚补丁双向旁路；面向灵巧手与人形负载的 [UA-WAM](https://arxiv.org/abs/2612.03374v1)、[WAX](https://arxiv.org/abs/2612.06185v1)、[Zero-Tracker](https://arxiv.org/abs/2612.05294v1) 与 [Thor2](https://arxiv.org/abs/2612.05666v1) 借助运动学正逆对偶与统一语义空间打破硬件异构隔离，[SeeingTouch](https://arxiv.org/abs/2612.06044v1) 与 [TACMI](https://arxiv.org/abs/2612.05625v1) 则分别用夹爪物理光斑与外部触觉记忆重排零改造赋予纯视觉策略精巧力觉。推理与记忆层，[SPECWAM](https://arxiv.org/abs/2612.05210v1)、[Trailblazer](https://arxiv.org/abs/2612.01806v1)、[0-Flow](https://arxiv.org/abs/2612.04832v1) 与折叠式 W2A4 量化 [TwoBitsOneDemo](https://arxiv.org/abs/2611.41603v2) 打通边缘毫秒响应，而 [S²Mem](https://arxiv.org/abs/2612.06133v1)、[MemE-WAM](https://arxiv.org/abs/2612.03426v1)、[PSM](https://arxiv.org/abs/2612.05151v1) 与 [WISES](https://arxiv.org/abs/2612.04886v1) 验证了有界状态门控与训练期潜跃迁专家的长时效率；[C2R](https://arxiv.org/abs/2612.04922v1)、[AWARE](https://arxiv.org/abs/2612.05733v1)、[DuAG](https://arxiv.org/abs/2612.03855v1) 及零训练主动探测 [Rethinking Active Perception](https://arxiv.org/abs/2612.03306v1) 揭示先锚定后反思优于盲目前缀唠叨。最终在数据与强化闭环侧，[GR-RL](https://arxiv.org/abs/2512.01801v3)、[INSYNC](https://arxiv.org/abs/2612.04415v1)、[TTPO](https://arxiv.org/abs/2612.05579v1)、[Agentic Data Curation](https://arxiv.org/abs/2612.06252v1)、[Fast-RUA](https://arxiv.org/abs/2612.06021v1) 与 [EviPilot](https://arxiv.org/abs/2612.05163v1) 将代码沙盒、世界状态验证与潜转向强化融合；[CASC](https://arxiv.org/abs/2612.04466v1)、[WAIT](https://arxiv.org/abs/2612.06308v1) 与免 SMT 单步认证的 [SNCBF](https://arxiv.org/abs/2403.19332v1) 共同搭建了从 K/V 内省预警（13% 进程即警）到连续随机控制数学安全屏障的全链路防线。

[累计研究地图](#/research/README)

## 待核查盲区

- 触觉与精密力反馈同全身高动态移动（如移动双臂带着 40kg 推车边看视触觉反馈边通过窄门）仍缺少端到端联合真机闭环评测，SeeingTouch/TACMI 与 Thor2 目前分别孤立优化末端或足腿负载。
- 物理真机可复现的地理隔离与跨城市长程安全审计尚未打通闭环验证：GeoSplit 揭示开环记忆虚高，CLoSe-WAM 与 WBench-Long 指明闭环漂移与 10 分钟后遗忘坍塌，但二者尚未交叉结合于带反应式车流的真车安全路测。
- VLA 内省预警（CASC/WAIT）与形式化随机控制屏障（SNCBF）仍停留在“旁路排序或低维运动学拦截”阶段，尚未见到将实时 K/V 风险置信与 Lipschitz 严格屏障共同可微并入百亿参数 WAM 策略在线 RL 微调的闭环架构。
- 代码代理沙盒（Fast-RUA / EviPilot）与高频率流式动作（0-Flow / SPECWAM）在杂乱可变形软体高频闭环中缺少系统延迟-精度融合准则与统一实机对比。

## 下一轮研究问题与查询

- How to combine whole-body force-aware control (Thor2/Zero-Tracker) with tactile feedback (SeeingTouch/TACMI) in mobile bimanual manipulation?
- Closed-loop geographical-disjoint evaluation of driving World Action Models under reactive multi-agent traffic (GeoSplit + NavSafe/HUGSIM)
- Integrating VLA introspective failure features (WAIT/CASC) with stochastic neural control barrier functions (SNCBF) for safe online RL
- Unified latency-accuracy Pareto frontier comparing persistent Python 3D code-as-policy agents vs cached flow-matching VLAs on deformable tasks
- 具身长程记忆基准（RMBench/RoboMME）下稀疏关键帧银行（S²Mem）与多尺度潜跃迁（MemE-WAM）的超长时程对比消融
