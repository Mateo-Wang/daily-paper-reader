# 日报 · 2026-12-17

- 最近生成时间：2026-12-17 07:35:20 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：13
- 精读区：13
- 速读区：0

## 今日简报（AI）
今日研究围绕**世界动作模型潜空间与接口重塑、原生视觉语言控制与高效后训练，以及世界模型与智能体闭环评测的科学审计**三条主线纵深展开。在世界模型究竟该在何种空间与接口上落地这一核心分歧上，**LaDrive** 证明在冻结通用 VFM 上用场景预测、动作规划与特征重建三梯度联合塑形超紧致潜空间，仅靠单前视零标注即可在 NAVSIM、HUGSIM、AlpaSim 与 Odyssey 四大闭环基准击败百亿参数或视频像素世界模型；**WindowWorld0** 从大规模双臂预训练审计中得出呼应结论——视频与动作梯度近似正交（余弦仅 0.003），修好分视角独立编码、2+2 异频时间窗与实测法兰相对位姿带来的真机收益（+23.0 pp）远超追加七千小时遥操数据；**HWM-0** 则从规模上限探索十万小时统一世界建模与模态对齐 RoPE，横扫十项仿真（含三项灵巧手榜）并量化人手视频缩放律，但真机组合任务的“高进度低完成”也暴露了大底座的收尾瓶颈；在车端部署侧，**BADAS-3-Edge** 凭借 2,000 万段行车记录仪先验与双相位共享权重 KV 缓存流，首次把四任务世界模型塞进 2.9 W / 1 GB 芯片实现 8 Hz 三小时零超时运行；**DriveRSI** 则探索在单 MoT 架构内融合策略、模拟器与评估器并做动态失败重挖 Flow-GRPO，产出极具实战价值的防崩塌配方。

在策略架构与强化学习后训练范式上，**SPAR** 打通了无动作头原生 VLM 从回放数据引擎、45B 具身 CPT、22 词元运动学短思维链共微调、周期免疫 FDPO 强化学习到状态保护混合量化 CUDA 巨核的全生命周期，不仅将系统二空间推理内化为单卡 92 ms 零思维链控制，还用 16 基准审计揭露了多款工业 VLA 的通用能力塌陷；**MCL-VLA** 以仅 +4% 耗时在轻量驾驶 VLA 尾部嵌入因果多选查询与 0.11% 参数冻结假设后训练打分器，登顶 Bench2Drive 与 Fail2Drive 纯视觉 VLA 并以 1/16 参数在实景 AlpaSim 超越 10.5B Alpamayo；**Track Action Model（TAM）** 直接重塑 3D 视频点追踪器为参考锚定动作策略，借全程联合稠密轨迹监督在物体大幅位姿偏移与 LIBERO-PRO 位置互换上实现断层外推；**ReOPD** 以极简的主从符号共识化解师生梯度冲突，让 1B 剪枝学生以 2.1 倍速在仿真与双臂真机全面反超 4B 教师；**MemoryDP** 则用 14.5M 三层轻量记忆配合跨集记忆交换因果验真，攻克千步级状态歧义操作。

在智能体边界与世界模型可信度审计上，三项工作共同拉高了领域的科学准绳。**REINS** 开源了智能体驾驶脚手架，证明未经驾驶微调的 Gemini 4 Neon 借代码沙盒即可刷新 Bench2Drive 纯图像纪录并成为 Fail2Drive 长尾泛化唯一零退化方法，更用受控消融坐实“讲清车身控制胜过完美感知”；与此同时，**Correlation Is Not Agreement（TwinTrial）** 经 419 次配对真机审计揭穿高聚合排序相关性（τ=1.00）背后潜藏着近半单次裁决错误、八成画面清晰的“干净假失败”以及反预测的 VLM 裁判置信度（AUROC 0.37）；**Can a Driving World Model Take Both Exits?** 则从数学可辨识性出发，用三阶段反事实审计揭露双出口基准存在全区间通关的闭眼捷径，且生成后纯显示贴图即可让运动观测器凭空制造虚假交互，为下一代世界模型基准划定了必须先过的反捷径底线。

## 精读区
1. [LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models](/202612/17/2612.25437-ladrive-end-to-end-driving-can-be-simpler-than-you-think-with-world-action-models) （8.8/10）
2. [Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment](/202612/17/2612.22941-scaling-native-robot-control-in-foundation-models-from-pre-training-to-real-time-deployment) （8.7/10）
3. [MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models](/202612/17/2612.17896-mcl-vla-multiple-choice-driving-with-vision-language-action-models) （8.6/10）
4. [Track Action Model: Repurposing a 3D Point Tracker as a Generalizable Manipulation Policy](/202612/17/2612.22942-track-action-model-repurposing-a-3d-point-tracker-as-a-generalizable-manipulation-policy) （8.6/10）
5. [Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators](/202612/17/2612.26425-correlation-is-not-agreement-rethinking-world-models-as-robot-policy-evaluators) （8.5/10）
6. [Reins: Agentic Autonomous Driving](/202612/17/2612.22840-reins-agentic-autonomous-driving) （8.4/10）
7. [Leaping Beyond the Teacher via Reinforced On-Policy Distillation for Robotic Manipulation](/202612/17/2612.26675-leaping-beyond-the-teacher-via-reinforced-on-policy-distillation-for-robotic-manipulation) （8.3/10）
8. [Can a Driving World Model Take Both Exits? Shortcut Certificates, Interaction Thresholds, and Observer Error](/202612/17/2612.20678-can-a-driving-world-model-take-both-exits-shortcut-certificates-interaction-thresholds-and-observer) （8.2/10）
9. [BADAS-3-Edge: A Driving World Model That Runs on the Dashcam](/202612/17/2612.25011-badas-3-edge-a-driving-world-model-that-runs-on-the-dashcam) （8.1/10）
10. [WindowWorld0: The Interface Between Video Prediction and Robot Control](/202612/17/2612.22650-windowworld0-the-interface-between-video-prediction-and-robot-control) （8.0/10）
11. [DriveRSI: Recursive Self-Improvement of World Action Models for End-to-end Autonomous Driving](/202612/17/2612.22613-driversi-recursive-self-improvement-of-world-action-models-for-end-to-end-autonomous-driving) （7.9/10）
12. [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](/202612/17/2612.24933-hwm-0-technical-report-scaling-robot-learning-through-unified-world-modeling) （7.8/10）
13. [MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation](/202612/17/2612.20459-memorydp-memory-augmented-causal-diffusion-policy-for-state-ambiguous-manipulation) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
