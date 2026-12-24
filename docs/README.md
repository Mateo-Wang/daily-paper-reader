<section class="dpr-home-hero dpr-home-panel" aria-label="每日研究概览">
  <div class="dpr-home-hero-glow" aria-hidden="true"></div>
  <div class="dpr-home-hero-inner">
    <div class="dpr-home-hero-copy">
      <p class="dpr-home-hero-eyebrow">DAILY PAPER READER · PHYSICAL AI &amp; AUTONOMOUS DRIVING</p>
      <h1 class="dpr-home-hero-title">每日论文精读库</h1>
      <p class="dpr-home-hero-subtitle">聚焦自动驾驶、具身智能、世界模型与基础方法，全自动多源检索与六节式深度拆解。</p>
    </div>
    <div class="dpr-home-hero-actions">
      <a class="dpr-home-hero-btn is-primary" href="#/research/README">
        <span>研究脉络地图</span>
        <span aria-hidden="true">→</span>
      </a>
      <a class="dpr-home-hero-btn is-secondary" href="#/candidates/README">
        <span>高质量候选</span>
      </a>
      <a class="dpr-home-hero-btn is-secondary" href="#/tutorial/README">
        <span>文献综述阅读区</span>
      </a>
    </div>
  </div>
</section>

<div class="dpr-home-dashboard-grid">
<section class="dpr-home-dashboard-card dpr-home-report-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">2026-12-25</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 15 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>15</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-24 18:51:47 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">15 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving">AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving</span></li><li><span class="dpr-home-dashboard-paper-title" title="Memor: Scaling Flexible Memory Decoding for Spatial Intelligence">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</span></li><li><span class="dpr-home-dashboard-paper-title" title="Parallelizing Flows for One-Pass Action Generation">Parallelizing Flows for One-Pass Action Generation</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>8</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>5</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>5</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>5</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>4</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>4</strong></span></div>
</section>
<section class="dpr-home-dashboard-card dpr-home-brief-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">全局研究视角</span>
      <h3 class="dpr-home-dashboard-title">今日简报</h3>
    </div>
    <strong class="dpr-home-dashboard-count">AI</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<p>今日研究沿着<strong>自动驾驶闭环强化学习与规划后训练、通用空间记忆与高频实时流匹配控制，以及具身智能体自改进与高接触物理动力学</strong>三条主线纵深展开。在自动驾驶方向，五篇工作从闭环训练范式、转移一致性、互补专长蒸馏、前馈四维重建与运动预判切入：<strong>AutoSandbox</strong> 将标注驾驶日志编译为冻结感知特征空间内的免渲染闭环沙盒，并提出带理论偏差界的 DMR-PPO，首次在不依赖模仿学习的前提下从零强化学习打平顶尖端到端模型且大幅压低算力成本；<strong>ReTranDrive</strong> 把驾驶 VLA 的优化目标从孤立单帧转向连续规划转移一致性，以模仿平滑铰链、仿真可验证二值奖励与冻结参考止梯度归因将 NAVSIM 推至人类表现的 99.58% 并完整开源；<strong>Driving-OPD</strong> 揭示 GRPO 组内方差缩放天然诱发安全（Dr.GRPO）与效率（VGS-GRPO）两类互补专长，经胜差筛选与双教师对称 JSD 在策略蒸馏让纯自回归无 CoT 策略刷新双榜；<strong>GoForward</strong> 将局部表面几何锚定与查询时零参数源帧纹理复用结合，以极低延迟开销打破前馈 4DGS 纹理模糊瓶颈；<strong>FlowGuide</strong> 则以严密控制变量消融证伪观测光流增益，用预测未来光流变化无框监督单目空间注意力并触发提前制动，大幅削减移动目标碰撞。</p>
<p>在基础空间表征、实时动作加速与保多样性 RLVR 主线上，四篇工作直击物理智能体的底层算力、泛化与探索瓶颈。<strong>Memor</strong> 证明仅凭相机位姿与度量几何预训练扩展至 6B 参数即可涌现跨任务通用场景记忆，在高达 2,048 视角免平差重建上超越传统 SfM 且支持流式回环校正，冻结主干仅训轻量解码器即可在 4D 追踪、3D 语言定位、机器人导航与动态新视点合成上全面领先；<strong>OneFlow / OneFlow+</strong> 巧妙将流匹配多步串行去噪改排为跨重规划步的对角线并行滚动流水线，辅以流式对齐、下三角并行重构与静态图执行引擎，免训练将 GR00T N1.7 与 Fast-WAM 压入 9.77–16.62 毫秒实时线并在真机打冰球等动态任务中成倍提分；<strong>Intuit-WAM</strong> 在冻结世界动作模型前置轻量直觉记忆集成与免 rollout 校准的三态知觉门控，按任务容忍度、自身无知度与夹爪歧义度动态分流，将经验直接转化为算力节省；<strong>βBPO</strong> 则从梯度流理论证出 GRPO 的“富者愈富”过锐化病因，基于 β-Bregman 信息投影提出组内保多样性更新，稳居 KL—精度帕累托前沿并与跨查询加权方法正交互补。</p>
<p>在人形全身控制、机器人智能体与接触动力学方向，六篇工作共同推动具身系统走向高可靠、低试错与力觉接地。<strong>SIMON</strong> 让编程智能体直接编写 50 Hz 全身运动代码并借里程计感知全局追踪器 HERO-S 诊断物理失配，通过纯语言递归自改进沉淀经验与技能库，免权重更新打通仿真、真机迁移与无仿真在线学习；<strong>WorldRUA</strong> 为零样本机器人使用智能体引入按规划充分性生长的中心凹 3D 世界模型，先演练认证再动臂、仅在不确定时主动近看并持久化场景记忆，把真机试错转化为内部思考并跨任务提速 1.7 倍；<strong>LatentBFM</strong> 用弱正交非对称双前向在线 TD-JEPA 与共享参考度量取代强正交 FB 约束，以 8.37M 冻结策略在真机 Unitree G1 上实现 50 Hz 零样本全身控制；<strong>Litchi</strong> 按空间尺度与控制频率分层打造多尺度智能体仿真器并锁定人类与真机不可篡改检验边界，验证三项零样本真机迁移；<strong>BDM</strong> 在 25 万次真机仓格推挤周期上用单一流匹配速度场联合预测力/力矩、轨迹与接触后视觉，证实预测力矩是压低运动误差的决定性杠杆；<strong>Touch-AoE</strong> 则以共享手部网格与双向裸手/手套编辑统一接近几何与触觉响应，借助 2,000 小时人类视频标注赋能三套真机灵巧手。</p>
  </div>
</section>
</div>

<section class="dpr-home-candidates-card dpr-home-panel" data-dpr-home-candidates aria-label="高质量候选">
  <div class="dpr-home-panel-header">
    <div>
      <p class="dpr-home-candidates-eyebrow">HIGH-QUALITY CANDIDATES</p>
      <h3 class="dpr-home-candidates-title">高质量候选</h3>
      <p class="dpr-home-candidates-range">正在加载高质量候选论文…</p>
    </div>
    <a class="dpr-home-candidates-cta" href="#/candidates/README">查看全部候选 <span aria-hidden="true">→</span></a>
  </div>
</section>

<section class="dpr-home-surveys-card dpr-home-panel" data-dpr-home-surveys aria-label="文献综述阅读区">
  <div class="dpr-home-panel-header">
    <div>
      <p class="dpr-home-surveys-eyebrow">LITERATURE SURVEYS</p>
      <h3 class="dpr-home-surveys-title">文献综述阅读区</h3>
      <p class="dpr-home-surveys-range">正在加载已上传的文献综述…</p>
    </div>
  </div>
</section>
