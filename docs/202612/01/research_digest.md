# 宏观研究脉络与盲区反查

今天完成 83 篇全文本 PDF 审计并精选入库 55 篇论文，贯穿自动驾驶、具身操作、世界模型与评测科学的核心张力高度一致：**“表观连贯/离线高分”与“真实闭环因果/长期记忆/可验证收益”正在系统性脱钩**。按四条关键矛盾拆解今日范式分化：

**1. 闭环驾驶与具身 RL：从“重仿真渲染/模仿过拟合”转向“轻量语义自博弈 + 少量真实表征对齐”**
端到端驾驶长期困于高保真仿真算力昂贵与纯模仿学习协变量漂移之间。[ARGUS](https://arxiv.org/abs/2611.37876v1) 给出极具穿透力的解法：先在栅格化语义相机中跑 600 亿步多车自博弈 RL 拿到强交互策略，再仅用 2.2–25 小时真实日志与冻结 DINOv3/v2 特征完成跨模态蒸馏，在 AlpaSim、nuPlan、HUGSIM 与 NavSafe-∞ 四大闭环基准上将教师留存率从 66% 拉升至 95%。同一思路在评测与规划侧形成共振：[Pisco Sour](https://arxiv.org/abs/2611.37909v1) 将离线日志回放升级为高反应性闭环交互评测，[GeoWAM](https://arxiv.org/abs/2608.23486v3)、[EponaX](https://arxiv.org/abs/2611.35081v1) 与 [AETHER](https://arxiv.org/abs/2611.37062v1) 分别从几何先验、多模态轨迹生成与时空世界动力学补齐长尾规划，[SafeDriveVLA](https://arxiv.org/abs/2610.20609v1) 与 [PseudoWorld](https://arxiv.org/abs/2611.37459v1) 则把安全约束与伪真实世界模型拉入训练闭环。具身操作侧同样呈现“RL 真机扩展 + 轻量微调”合流：[RL Generalist Scaling](https://arxiv.org/abs/2611.06905v1) 证明真机强化学习可规模化提升通用策略，[Simple Flow Gradient](https://arxiv.org/abs/2611.37096v1) 与 [Single-Layer RL](https://arxiv.org/abs/2611.37735v1) 分别从流匹配梯度与单层适配打通 VLA 高效后训练，而 [Robotic Reward Models](https://arxiv.org/abs/2611.20741v1) 与 [LEAF](https://arxiv.org/abs/2611.36670v1) 系统梳理并补齐了奖励信号可靠性。

**2. 世界模型记忆与几何表征：外置不可变锚点与尺度/物理显式约束**
自回归视频世界模型在相机折返时普遍失忆。[CamCanvas](https://arxiv.org/abs/2611.36476v1) 形式化证明了长序列下的“回访盲区”，并通过只写一次的外置全景/3D 画布与 `t=0` 逐帧绑定，将 RE10K 与 HM3D 回访 AUC 从 0 推至 96.2/96.3；[MatNWM](https://arxiv.org/abs/2611.36153v1) 反直觉地证明少步数多尺度世界模型规划优于盲目堆叠采样步，[GroundedDream](https://arxiv.org/abs/2611.36926v1)、[LeWAM](https://arxiv.org/abs/2610.12818v1) 与 [World-R0](https://arxiv.org/abs/2611.37003v1) 则围绕几何锚定与潜空间动力学压缩发力。三维基础模型方面，[VGGT-μ](https://arxiv.org/abs/2611.36151v1) 与 [Lacuna](https://arxiv.org/abs/2611.37348v1) 直击度量尺度与遮挡补全，[PhasorPT](https://arxiv.org/abs/2611.37160v1)、[TrackCast](https://arxiv.org/abs/2611.37954v1) 与 [Freeze](https://arxiv.org/abs/2611.36350v1) 推进长程点追踪与冻结表征复用，[Recurrent Event Vision](https://arxiv.org/abs/2611.37880v1) 则把递归记忆引入高动态事件流。

**3. 具身操作架构与实时执行：从“盲目多模态堆料”转向“度量/力触觉精确注入与算子级提速”**
操作策略端分化出清晰的结构主义路线：[CogACT2](https://arxiv.org/abs/2611.37948v1)、[Metric-VLA](https://arxiv.org/abs/2611.37830v1)、[RALLY](https://arxiv.org/abs/2611.37676v1) 与 [COMPASS](https://arxiv.org/abs/2611.37941v1) 强调动作表征、度量空间与场结构对齐；[M-WAM](https://arxiv.org/abs/2611.37674v1)、[ALV](https://arxiv.org/abs/2611.37854v1)、[ω-0](https://arxiv.org/abs/2608.06375v2)、[CIALLO](https://arxiv.org/abs/2611.13732v1) 与 [SAVE-WAM](https://arxiv.org/abs/2611.36361v1) 探索世界动作协同与数据高效泛化；触觉与力控方面，[How Force Enters Matters](https://arxiv.org/abs/2611.36786v1)、[MXI-ReTac](https://arxiv.org/abs/2611.37034v1) 与 [VPLA](https://arxiv.org/abs/2611.36143v1) 揭示力/触觉注入位置决定接触鲁棒性，而 [Less Fusion, Same Action](https://arxiv.org/abs/2611.37247v1) 给出犀利反例：大量跨模态融合层对最终动作输出近乎冗余。推理加速上，[SOAR](https://arxiv.org/abs/2611.30363v2)、[SGHAQuant](https://arxiv.org/abs/2611.37100v1)、[Diff4Diff](https://arxiv.org/abs/2611.36272v1)、[Cache or Denoise Less?](https://arxiv.org/abs/2611.19709v1) 与 [DPMPC](https://arxiv.org/abs/2611.37845v1) 共同证明缓存策略、4-bit Hadamard 量化与可微控制必须与去噪/闭环步长联合权衡。

**4. 推理真依赖、技能防退化与评测科学反例**
今日最具警示意义的发现来自方法与评测的底层审计：[Temporal Grounding Audit](https://arxiv.org/abs/2611.37452v1) 揭露 10 个时序定位视频推理模型中有 9 个对定位片段的真实依赖反而不如基座 VLM，且纯答案奖励 `R_ans` 会系统侵蚀证据依赖；[Self-Regression-Test (SRT)](https://arxiv.org/abs/2611.36802v1) 用版本化冻结回归套件防住智能体技能修复中的静默退化，将保留准确率拉升 8.3–11.4 pp；[The Cost of Conversation](https://arxiv.org/abs/2611.36473v1) 量化了多轮对话中的上下文退化代价；[PCW](https://arxiv.org/abs/2611.36808v1)、[LEAP](https://arxiv.org/abs/2611.36564v1)、[MeT](https://arxiv.org/abs/2611.37432v1)、[ProCAP](https://arxiv.org/abs/2611.37624v1) 与 [RLD](https://arxiv.org/abs/2611.37814v1) 推进代码世界与潜动力学纠偏；[PACE](https://arxiv.org/abs/2611.37108v1)、[MUTE](https://arxiv.org/abs/2611.35392v1)、[Embodied AI Progress Audit](https://arxiv.org/abs/2611.37509v1)、[LandMarkVLN Audit](https://arxiv.org/abs/2611.36423v1) 与 [The Right Kind of Wrong](https://arxiv.org/abs/2611.36563v1) 则用随时有效序贯检验与错误结构拆解补齐评测底座。下一步对照实验应优先检验：（1）在具身/驾驶后训练中引入 `R_IoU` 式证据依赖约束与冻结技能回归契约；（2）以栅格语义自博弈 + 少量 DINO 特征对齐替代全像素 RL 闭环的算力回报比。

[累计研究地图](#/research/README)

## 待核查盲区

- 全尺寸实车开放道路下的多轮自博弈 RL 策略蒸馏安全性验证（ARGUS 当前主要在 AlpaSim/nuPlan/HUGSIM/NavSafe-∞ 闭环仿真验证，真车长尾极端天气与非机动车博弈仍待检验）
- 外置全景/3D 画布（CamCanvas）在强动态多智能体场景（移动车辆、变形物体、手臂自遮挡）下的增量写更新冲突与一致性维护
- 真实多指灵巧手与人形全身高速动态交互（如 POINT 以外的非结构化双臂/全身接触任务）中力触觉闭环的跨本体迁移
- 边缘车载芯片（Orin / 昇腾等）上 4-bit ViT/DiT 量化与扩散缓存联合部署的真实闭环端到端延迟收益（避免反量化回退导致的伪加速）
- X/Twitter 与小红书登录墙内一线研究者的实时复现排坑与非正式消融讨论无法直接抓取，存在社区实践细节滞后盲区

## 下一轮研究问题与查询

- 动态场景（移动交通参与者与可形变物体）下的世界模型外置 3D/4D 记忆画布如何避免首写固化与重影冲突？ (adaptive query: dynamic 4D memory canvas world model moving agents deformable objects consistency)
- 栅格语义自博弈 RL + 少量真实日志 DINO 特征对齐在复杂城市无保护左转与实车闭环中的安全边界在哪里？ (adaptive query: rasterized self-play RL real-world visual alignment autonomous driving closed-loop)
- 如何在具身 VLA 强化学习后训练中联合优化结果奖励与证据/注意力真依赖约束，防止奖励黑客侵蚀视觉接地？ (adaptive query: VLA RL post-training visual grounding reliance reward shaping anti-hacking)
- 技能持续演化与测试时适应中，如何为连续物理操作策略构建轻量级冻结回归契约（SRT）以防止旧技能灾难遗忘？ (adaptive query: continual robot policy skill regression test frozen contract catastrophic forgetting)
- 流匹配与扩散策略在真机闭环中，W4A4/W4A8 Hadamard 量化与特征缓存的帕累托最优折中点如何标定？ (adaptive query: flow matching diffusion policy 4-bit Hadamard quantization caching closed-loop latency)
