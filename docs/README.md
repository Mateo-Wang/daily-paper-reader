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
      <span class="dpr-home-dashboard-kicker">2026-12-24</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 15 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>15</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-23 19:01:16 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">15 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation">Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation</span></li><li><span class="dpr-home-dashboard-paper-title" title="Scaling Reinforcement Learning in World Models for Generalist Embodied Agents">Scaling Reinforcement Learning in World Models for Generalist Embodied Agents</span></li><li><span class="dpr-home-dashboard-paper-title" title="CoRe-WAM: Condition-Aligned Distillation and Recurrent Action Refinement for Efficient World-Action Models">CoRe-WAM: Condition-Aligned Distillation and Recurrent Action Refinement for Efficient World-Action Models</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>7</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>7</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>6</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>5</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>4</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>3</strong></span></div>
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
<p>今日研究沿着<strong>自动驾驶 VLA 的知行对齐与实时落地、世界动作模型（WAM）的大规模强化学习与持久空间记忆，以及具身实时推理控制与基础三维动态感知</strong>三条主线纵深展开。在自动驾驶方向，五篇工作分别从安全决策对齐、通用底座泛化、实时推理调度、部署后风险校准与多模态几何仿真切入：<strong>RAWD</strong> 揭示 Qwen-Drive 与 DriveVLA-W0 内部时空表征已编码碰撞风险却未被动作专家读取的知行鸿沟，以能量自检锚定与可合并 Q/K LoRA 自蒸馏实现零推理开销降碰撞近三成；<strong>Frontier Models are Strong Closed-Loop Drivers</strong> 首次系统证实零微调通用前沿 VLM 在 Bench2Drive 与 Fail2Drive 连续闭环中匹敌并反超专有模型，且对 BEV、鱼眼与模态偏移极具韧性，并用反事实速度-路径互换锁定纵向控速为核心安全来源；<strong>RT-Glance</strong> 将轨迹走廊视角预选、GBDT 刷新与有界陈旧 KV 缓存叠加单步流匹配，把 Alpamayo 压进 81–82 ms 的 10 Hz 实时线，却也坦诚暴露无条件跳过推理在闭环中推高碰撞的代价；<strong>DARS</strong> 面向已发布冻结词表评分器提出多输出岭回归风险校准弃权切换，免重训即带来 +0.72 至 +1.13 EPDMS 并大幅削减安全损失；<strong>UniDriveDreamer2</strong> 则以深度门控双向几何桥与表面-射线解码对齐原生视频与激光雷达双流扩散，全面刷新 nuScenes 联合生成指标。</p>
<p>在世界动作模型（WAM）与物理动力学主线上，六篇工作密集攻克了真机扩展律、推理加速、长程重访遗忘、稀疏运动先验、接触保真与潜空间拓扑操控六大核心关口。<strong>Scaling RL in World Models</strong> 依托含失败轨迹的多视角 Omni 世界模型与动力学保真度前置过滤流水线，将任务池扩展至 1,024 项并在 228 个未见真机任务上实现 41.58% 到 70.70% 的单调扩展，同时诚实标出插接技能的负相关边界；<strong>CoRe-WAM</strong> 从联合 KL 分解出发提出条件对齐分布匹配蒸馏与 RMS 校准 VJP 动作反传，配合免训练循环动作精修将序列 WAM 提速 19.35 倍且在 LIBERO-Plus Long 反超多步教师；<strong>Atlas</strong> 打破按时间检索帧的惯性，让世界模型自生成俯视地图并借用地图键与 RoPE 实现坐标索引的硬门控空间记忆，在 12,000 帧超长推演中以恒定延迟将重访保持率拉升至 77%；<strong>WhereMoves</strong> 把点轨迹世界模型改造成“先预测哪里会动、再按对比运动组广播位移”，仅生成 1/64 轨迹即大幅超越超采样基线并降低 6 倍以上算力；<strong>Keep-In-Touch (KIT)</strong> 把生成人类视频的接触记录贯穿重定向与可微多物体接触载荷世界模型，2.7 GPU 小时即可训出严格抓稳推车的人形策略并戳破单看交付率的假象；<strong>Topology Governs Steerability</strong> 则在 V-JEPA 2 上严谨证出 S1 闭环拓扑导致的“幽灵态”与自注意力旋转，单层周期样条流形引导闭合 89.4% 预测器差距。</p>
<p>在具身实时控制系统、过程奖励与基础三维追踪方向，四篇工作直击执行流畅度与几何底座瓶颈。<strong>Keep Moving, Robot (AsyncRUA)</strong> 为冻结单步原生机器人智能体打通推测预测、滑动窗口重对齐推测解码、字段级早刹与动作混合，把等待空闲压降 95% 并整体提速 1.45 倍；<strong>FlashRobo</strong> 完整开源“成功门控相对长度 GRPO + 轨迹微调 DFlash2 草稿模型 + 双 B300 NVFP4 持久化巨核”三层加速栈，将 27B 推理 VLM 策略推至 1.37 Hz；<strong>PIVOT</strong> 仅凭单条成功演示从冻结 VLA 中间层融合归一化相位与未归一化对数匹配度，并经留一锚点 CRPS 凸校准，零训练超越重训专用过程奖励模型；<strong>CoWTracker2</strong> 则通过共享网格局部支撑点将特征扭曲引入稀疏点追踪，并利用保留的 VGGT 几何特征以单层线性头直接判别真实世界运动，仅凭合成训练即在 2D/3D 追踪、DriveTrack 与动态光束法平差上全面刷新纪录。</p>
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
