# 宏观研究脉络与盲区反查

今日对 162 篇完整 PDF 全文进行三维反通胀标尺逐篇核验，并精选入库 47 篇覆盖全部 9 条研究轴的高置信度工作。贯穿今天整个技术版图的最强主旋律极其鲜明：**研究重心正全面从“盲目堆参数、卷单点开环高分与暴力多轮在线重训”，转向“用几何/物理不变量解耦表征与控制、用因果介入拆穿伪捷径与评测泡沫”**。

**1. 今日四篇优先精读：高动态迁移、零示教环境缩放、评测去泡沫与单步概率规划**
今天的四篇最高分工作恰好各自锚定了具身智能与世界模型的四道核心关口。灵巧操作迁移上，[RoboPSer](https://arxiv.org/abs/2611.41908v1) 用“真机失败脉冲微搜 + 逐接触点物理补偿调制 + 高频流残差微调”一举将高动态转笔直接迁移的 0% 成功率拉上 98%，连续转动超过 20 分钟；无示教泛化上，[RoMA](https://arxiv.org/abs/2611.41797v1) 通过编程智能体自动合成 5,000 个 SAPIEN 环境结合标定射线交汇几何与 GRPO，在零机器人示教下于 RoboLab-120（39.3%）正面胜过基于真机 DROID 示教的 π0.5 并全保留通用 VLM 推理智商；评测科学方面，[Success Rates Are Not Model Properties](https://arxiv.org/abs/2611.38676v1) 以 10,030 组受控实验证实在标准集均达 98% 的模型仅换用参考初态便拉开 67.3 pp 鸿沟、微调中性词和步长甚至直接翻转榜单排名；理论与世界模型端，[Planning as Likelihood Evaluation (S-JEPA)](https://arxiv.org/abs/2611.39990v1) 严格证出去噪分数匹配能量上界并将多步自回归 rollout 压成单次前向似然打分，规划暴快 16–40 倍的同时凭多视角 PoE 击败随机阻塞穿墙幻觉。

**2. 评测科学深水区与因果机制拆伪：揪出代码 Bug、平庸基线与“口是手非”**
今日在 `evaluation_science`、`reasoning_causality` 与 `memory_ttt` 三轴涌现出一整批极具杀伤力的反向诊断与纠偏工作。[Rewarding Success as Risk](https://arxiv.org/abs/2611.39445v1) 源码拆出 VLA-Arena 底层 Fall 判定存在坐标系错位与 +7cm 出生偏置且仅在成功时记罚，导致 26/30 榜单成绩失真、强弱排名倒挂；[Persistence Floors](https://arxiv.org/abs/2611.39709v1) 证明“直接复制上一帧”这一零参数基线在 28/38 个探针格点突破 $R^2=0.5$，在相对指标 `lift` 下甚至把多款世界模型打成负收益；[RM-CEM](https://arxiv.org/abs/2611.41001v1) 揭示高达 55% 冻结世界模型失败源于 CEM 采样率与 5 步块常值切换速率错配；[Ninety-Six Percent Correct](https://arxiv.org/abs/2611.41627v1) 算出过往 51 项机器人相关性研究无一能提供 $\le 5\,\text{pt}$ 路由决策遗憾保证；[IDSet-3D](https://arxiv.org/abs/2611.40685v1) 则查出 6/7 三维模型在视线穿透空旷区造出 >10% 虚空幻觉点。
因果与记忆机制方面同样针针见血：[Says Left, Reaches Right](https://arxiv.org/abs/2611.41640v1) 用 J-lens 证明混合 VLA 嘴里写的规划只靠 Attention、手上抓哪边却暗中听命于 GatedDeltaNet 循环记忆；[Online Residual Imitation](https://arxiv.org/abs/2611.40852v1) 揭示只需“禁向残差头喂入 `base_action`”即可根除因果混淆并在真机插座实现 53.3% 对 10.0% 的五倍反超；[T4CT](https://arxiv.org/abs/2611.40505v1) 斩断流匹配加噪动作剧透产生的插值捷径让真机记忆换杯从 16% 狂飙到 95%；[GOALPOST](https://arxiv.org/abs/2611.41101v1) 在 32/32 个世界模型适应设置中揭露 94% TTT 收益其实只来自等效无偏 MPC 目标重瞄；[ReflexMem](https://arxiv.org/abs/2611.38435v1) 则把 CPU 反射哨兵和状态按需读写拆开，拿下真机 60/60 全满分。

**3. 自动驾驶全栈闭环与 O(1) 渲染 / 3D-4D 几何建图跃升**
驾驶侧正向全传感器物理协同、常数复杂度多视生成与轻量化可插拔安全护栏加速演进。[AgentWorld](https://arxiv.org/abs/2611.22880v1) 将 `<agent_i>` 令牌、VGGT 4D 监督与 GRPO 融合将 nuScenes 平均碰撞压至 0.07%；[GenOne](https://arxiv.org/abs/2611.41524v1) 把多摄视频世界模型改造成“共享 3D 潜态演化 + SRT 光线按需多视渲染”，计算量锁定 $O(1)$ 常数并较 Cosmos-3 提速 10.4 倍；[Apollo World](https://arxiv.org/abs/2611.36445v1) 联动 2,048 知识盘 MeanFlow 与全传感器射线嵌入及 Gram 3DGS 修复支撑香港闭环路测；[BoschDreams-7V](https://arxiv.org/abs/2611.36334v1) 用角色解耦 LoRA 的 Antiphon Forcing 在 7 路同步流实现 10.85 FPS 超 209 秒不坍塌；[DRIFT](https://arxiv.org/abs/2611.24719v1) 以可拆卸 135M SmolLM2 与代理令牌跑进车载 Orin；[Curious-VLA](https://arxiv.org/abs/2603.06049v1) 用步进归一化与 ADAS 伯努利 RL 打破驾驶 VLA 窄策略（NAVSIM v1 90.3）；[GuardLTF](https://arxiv.org/abs/2611.40275v1) 以 1.8 GiB 纯视觉加风险决策层拿下 AlpaSim 第一并透明拆解 38/45 路沿压界痛点；[DELTA](https://arxiv.org/abs/2611.41687v1) 更凭区区 30 行在线查表补偿消除跨倾斜椭圆场 66% 误差与全部冲出赛道。
三维与四维感知建图底座同步升级：[Entity3R](https://arxiv.org/abs/2611.35909v1) 以双分辨与 200 查询槽在千帧长序实现快聚类 20 倍的端到端 3D 实例分解；[Flow4RT](https://arxiv.org/abs/2611.40995v1) 凭借双点图迁移与闭式 $SE(3)$ 刚性分解拿得 WorldTrack 总榜首；[Embodied-VGGT](https://arxiv.org/abs/2611.33964v1) 与 [VGGT-Long++](https://arxiv.org/abs/2611.41137v1) 分别靠地面相对尺度+分组共享 $Sim(3)$ 和尺度独立图优化+极线 LoRA 压低公里级漂移（后者 KITTI 降 68.3%、VBR 降 95.0% 且达 28.86 FPS）；[Stable3R](https://arxiv.org/abs/2611.41722v1) 用前瞻缓存回修和前缀相对位姿削减 Sintel ATE 超四成；[JEPA4R](https://arxiv.org/abs/2611.19771v1) 则用纯单深点云加 PAGE-4D 在 200 步维持 <1.1cm 误差。

**4. 具身操作、世界动作模型设计空间与实时执行算子协同精炼**
在机器人本体、生成世界动作模型、实时控制与强化扩展链路同样成果井喷。[HoloMotion-2](https://arxiv.org/abs/2611.41643v1) 与 [Terrain-Grounded Imagination](https://arxiv.org/abs/2611.41771v1) 将可微世界模型梯度直传引入全身人形与四足感知越障，前者跑进 Orin NX 9ms 且 G1 打赢 18 回合乒乓，后者比 PPO 省十倍步数夺 91.0%（并披露高软地/重负载跌倒局限）；代理外壳 [ATLAS](https://arxiv.org/abs/2611.39194v1) 与 [WB-RSI](https://arxiv.org/abs/2611.41697v1) 在冻结 ScaleBFM/SONIC 上借快慢自反思与主动感知双双拿下高难度全身跨楼梯/百次真机 90% 成功；[HOIWorld](https://arxiv.org/abs/2611.36535v1)、[E2EWAM](https://arxiv.org/abs/2611.41351v1)、[SVA-WAM](https://arxiv.org/abs/2611.40464v1) 与 [Partial Visual Evidence WAM](https://arxiv.org/abs/2611.41666v1) 系统补齐了剥离深度、动作条件未来块 DCT 正则、子目标 VAB 桥接以及像素单视角遮挡带来的 +50 pp OOD 暴涨。
实时执行和后训练数据方面形成密集可立即接入产线的组合拳：[ASAP](https://arxiv.org/abs/2611.41794v1) 用 MeanFlow+SDF-CBF 把生成安全规划从几十秒拉进 0.04s 实机实时；[RA-RT](https://arxiv.org/abs/2611.40946v1) 打通墙上物理时钟 `pending` 与 `run_if` 异步调度；[Act on the Low Frequencies](https://arxiv.org/abs/2611.41170v1)、[Eq.Bot](https://arxiv.org/abs/2611.40348v1)、[MOSAIC-VLA](https://arxiv.org/abs/2611.40787v1)、[Ground Your Steps](https://arxiv.org/abs/2611.34148v1) 与 [SPINDLE](https://arxiv.org/abs/2611.41225v1) 各自从低频 DCT 前缀、C4 外壳规范、合并令牌 `+log|G|` 还原、能量距离非均匀步长与 0.4ms CPU 本体觉 DOB 全面加速去噪与补偿；数据与奖励侧，[RAPID](https://arxiv.org/abs/2611.41658v1) 在单张 4090 上 1 小时把黑盒教师从 20.51% 拉到 89.72% 并砍算力 98.68%，[TRD](https://arxiv.org/abs/2611.12978v1) 省去 DMD 假模型将蒸馏显存从 80G 压至 45G，[SimScale](https://arxiv.org/abs/2611.41502v1) 靠自建智能体几何验真资产 1 示教扩展 16K 达 >96% 真机零样本，而 [RoboFailAtlas](https://arxiv.org/abs/2611.41560v1) 则通过 12.4 万失败图谱把结构化 PPO 与 PiPER 纠偏推上新高。

[累计研究地图](#/research/README)

## 待核查盲区

- 社媒社区实时讨论盲区：X/Twitter 与小红书存在登录墙与反爬拦截，无法免登录读取一线开发者围绕今日热点代码仓（如 RoMA、RM-CEM、GOALPOST）的真实踩坑反馈。
- 高分评测与审计工作的真机耦合盲区：Success Rates Are Not Model Properties、Rewarding Success as Risk 与 IDSet-3D 的数千次诊断全部落在仿真环境（LIBERO/VLA-Arena/MatrixCity），仿真配置敏感度与真实电机滞后/传感器噪声的交互效应仍待验证。
- 产业界专有数据黑盒壁垒：Apollo World（55k 场景）与 BoschDreams-7V（664h 及带密码保护页面）虽给出亮眼端到端闭环数字，但核心权重与专有传感数据闭源，外部难以复刻等价基线。
- 几何先验前置条件制约：RoboPSer（光学动捕训练帧）、ASAP（精准障碍椭球 SDF）、HOIWorld（已知交互物体 3D CAD 网格）与 Embodied-VGGT（稳定局部地面估计）在脱离各自前置传感假定时的长尾失效退化仍需实测摸底。
- 单步/非参适应与纯深度的边界：GOALPOST 验证的无静差目标重瞄无法取代摩擦力急剧反转下的非线性动力学重辨识，而 JEPA4R 纯深度点云前端对玻璃反光和语义颜色指令仍需多模态轻融合。

## 下一轮研究问题与查询

- 如何在带有混合注意力与线性循环态（如 GatedDeltaNet）的 VLA 中，把激活补丁与记忆换杯测试纳入微调后自动化回归门禁，防止“嘴上 CoT 与身体动作”脱钩？ (adaptive query: VLA activation patching causal check CoT action divergence GatedDeltaNet)
- 在结合 S-JEPA 单步似然与 RM-CEM 速率匹配采样的基础上，如何以无梯度 Offset-Free GOALPOST 目标重瞄联合局部摩擦力辨识应对强动态碰撞任务？ (adaptive query: S-JEPA rate-matched CEM offset-free MPC test-time adaptation world model)
- 面对高顺应松软地面、超重负载及透明反光未知物体，Terrain-Grounded Imagination 与 JEPA4R/SimScale 如何联合可微触觉与弹性形变资产扩大真机越野与操作安全边界？ (adaptive query: differentiable contact world model compliant terrain tactile point cloud asset scaling)
- 将 MeanFlow + SDF-CBF（ASAP）、TRD 无假网单步蒸馏与 MOSAIC-VLA 对数令牌还原联合整合进 7 视角驾驶与双臂人形实时控制器时，边缘端（Orin）端到端闭环延迟帕累托前沿能压到多少毫秒？ (adaptive query: MeanFlow CBF TRD distillation token merging +log|G| Jetson Orin latency)
- 在自动驾驶闭环评价（AlpaSim/nuPlan/Bench2Drive）中，结合 GuardLTF 路沿越界统计与 VLA-Arena 空策略体检契约，建立可自动隔离成功-风险耦合与道路边界漏检的高敏诊断套件 (adaptive query: autonomous driving closed-loop benchmark off-road failure null-policy audit)
