# 日报 · 2027-01-03

- 最近生成时间：2027-01-02 19:01:56 UTC
- 今日累计更新：1 次
- 今日累计推荐总数：12
- 精读区：12
- 速读区：0

## 今日简报（AI）
今日精读的十二篇工作共同指向一个越来越锋利的具身与驾驶核心命题：当系统走出单帧短时闭环，如何精准筛选真正该传递、该记忆、该监督的信息，并在真实延迟与计算预算下兑现控制收益。围绕**长程历史与推理如何按需到达动作层**这一主线，四项工作给出了互补解法：**OnCue** 把已完成子任务的语言编号直接当成历史画面与目标位置编码的索引地址，在阶段切换时精准召回，避开全历史堆砌带来的干扰；**WoRV-0** 在仿真专家首次看见证据的当下写入无剧透多轮对话，并用带独立重观测期限的关键姿态压低文本控制词元开销；在空间建图侧，**Khronos-2** 利用控制点耦合随观测时间间隔指数衰减的性质消去位姿链，先对齐再删重，把长期重访网格压缩八成以上同时保留变化证据；而 **A2G** 更进一步反思测试时大模型的必要性，将常见卡顿与犹豫离线编译为带边界门控的可执行策略图，以零在线规划调用换回更高导航成功率。四条路线共同表明，存得少、读得准与调用省是三笔独立账，必须同步核算执行频率、视点增长与单回合墙钟耗时。

第二条主线直指**世界模型与具身策略究竟该监督什么、留出什么去预测**。**OpenLAM** 沿着无动作视频规模化推进，用 1B–14B 跨本体潜动作编码器离线提取帧间变化，为世界模型和真实 VLA 提供共享辅助速度流，并揭示出离线探测指标与真机闭环随规模演化的错位；**ASTER** 则坚持显式物理接口，只输入施动体 3D 点轨迹与相机几何而不剧透被作用物体，配合“换轨迹审计”与“终态/过程分离评分”验证视频世界模拟器是否真正学懂物理因果；落在高速动态控制与抗干扰导航上，**AutoStriking** 让共享编码器在训练期兼职预测未击球时的自由球轨、部署时零开销卸掉预测头，打通足式网球多拍对拉；**FoveaNav** 则用轨迹误差反向训练高斯软注视权重，在锁住关键目标的同时留出外围避障视野，于 850 次真机试验中击穿背景剧变下的行为克隆捷径。

第三条主线回归**通信、感知与策略交接中的时效性与因果对齐**。**V2X-NeSy** 在车路协同 3D 感知里借自车轻量可见性信标，在发送端完成时延外推、几何配准与软演绎剪枝，只发自车推不出的对象核心，以极窄带宽对抗丢包与漂移；**OGAM-VO** 为稀疏图块补入一条一维极线双目边并改用定长数组存图，把合成训练出的亚 0.6% 尺度精度实时搬上嵌入式 Jetson；而 **MidMotion** 与 **ARMS** 则把严谨的因果账本带进实时中断与多 VLA 路由——前者把真实 GPU 延迟折算成旧动作继续滑行的物理时间，精准定位原生视听策略与模块化分离级联各自的死穴；后者锁定同一次纠偏后的状态分叉成对续跑来训练切换路由器，并诚实摊开报警误伤率，为多策略协同与安全接管树立了更务实的工程标准。

## 精读区
1. [Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation](/202701/03/2612.49986-remember-what-matters-on-demand-memory-for-long-horizon-robotic-manipulation) （8.9/10）
2. [Learning Task-Relevant Gaze for Robust Visual Navigation](/202701/03/2612.42457-learning-task-relevant-gaze-for-robust-visual-navigation) （8.8/10）
3. [OpenLAM: A Latent Action Foundation Model for World Modeling and Robot Control](/202701/03/2612.49308-openlam-a-latent-action-foundation-model-for-world-modeling-and-robot-control) （8.7/10）
4. [ASTER: Interaction Pretraining for Video World Simulator](/202701/03/2612.49319-aster-interaction-pretraining-for-video-world-simulator) （8.5/10）
5. [ARMS: Alarm-triggered Routing with Matched Supervision for Frozen Vision-Language-Action Policies](/202701/03/2612.50263-arms-alarm-triggered-routing-with-matched-supervision-for-frozen-vision-language-action-policies) （8.4/10）
6. [V2X-NeSy: Learning What Not to Transmit in Cooperative 3D Perception](/202701/03/2612.42001-v2x-nesy-learning-what-not-to-transmit-in-cooperative-3d-perception) （8.3/10）
7. [AutoStriking: Agile and Autonomous Robot Tennis with Onboard Perception](/202701/03/2612.50881-autostriking-agile-and-autonomous-robot-tennis-with-onboard-perception) （8.3/10）
8. [Who Gets to Interrupt? A Measured-Latency Diagnostic Study of Simulated Audio-Visual Manipulation](/202701/03/2612.49881-who-gets-to-interrupt-a-measured-latency-diagnostic-study-of-simulated-audio-visual-manipulation) （8.1/10）
9. [Real-Time Stereo Visual Odometry with Learned Stereo Edges on Sparse Patches](/202701/03/2612.50580-real-time-stereo-visual-odometry-with-learned-stereo-edges-on-sparse-patches) （8.0/10）
10. [Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory](/202701/03/2612.41628-khronos-2-lifelong-spatio-temporal-metric-semantic-slam-with-bounded-memory) （7.9/10）
11. [WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations](/202701/03/2612.47164-worv-0-native-robot-control-with-memory-and-reasoning-from-simulated-demonstrations) （7.8/10）
12. [Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation](/202701/03/2612.49133-do-we-need-agents-at-test-time-rethinking-agentic-vision-and-language-navigation) （7.7/10）

## 速读区
- 本次无速读推荐。

---
使用键盘方向键可在日报/论文之间快速切换。
