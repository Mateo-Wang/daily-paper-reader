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
      <span class="dpr-home-dashboard-kicker">2026-12-19</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 14 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>14</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-19 14:36:37 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">14 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Closed-Loop Post-Training of Flow-Matching Policies for Autonomous Driving">Closed-Loop Post-Training of Flow-Matching Policies for Autonomous Driving</span></li><li><span class="dpr-home-dashboard-paper-title" title="JEPA-SIM: Render-Free Closed-Loop Driving Simulation">JEPA-SIM: Render-Free Closed-Loop Driving Simulation</span></li><li><span class="dpr-home-dashboard-paper-title" title="Counterfactual Value-Guided Adversarial Training in Self-Play for Robust Autonomous Driving">Counterfactual Value-Guided Adversarial Training in Self-Play for Robust Autonomous Driving</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>7</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">Closed-Loop Sim <strong>5</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>5</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>4</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>4</strong></span></div>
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
<p>今日研究围绕<strong>自动驾驶闭环后训练与无渲染仿真、实时化具身世界动作模型与智能体接口，以及强化学习与世界生成的可信评测</strong>三条主线形成紧密呼应。在自动驾驶闭环能力突破上，<strong>R-CSD（AlpaGym）</strong>绕开流匹配策略难以计算动作似然的障碍，以噪声配对自蒸馏与可微伯恩斯坦轨迹修复在 512 卡闭环仿真中实现违规间隔里程 2.6 倍提升与停车标志 6 倍适配跃迁；<strong>JEPA-SIM</strong> 则从仿真器底层切入，在融合前多相机特征空间直接预测时序演化并保留宿主模型原生时空融合与记忆，在两大公开基准与 60 个实车路测闭环中做到 8–26 倍加速且误差低于主流 3DGS 渲染器；与此同时，<strong>CoVa</strong> 用单批评家反事实遮蔽价值差与探针自适应难度预算，在舒适性动力学约束下将自博弈策略对外部交通流的责碰撞率从 34.5% 压至 9.5%，<strong>PhotoDAgger</strong> 则将特征对齐反转为仅训练期生效的渲染到实拍翻译器，配以来源词元与打分式规划器解耦大幅拉升分布外闭环得分。</p>
<p>在自动驾驶长尾安全、端侧部署与具身操控实时化上，多篇工作直面工程落地与架构精简的真问题。<strong>DangerWorld</strong> 与 <strong>NavHumans</strong> 分别走生成式三阶段危险世界模型与 3DGS 动态行人运动学验证两条互补路线，将多类驾驶策略的碰撞率大幅压低并暴露出端到端模型“看见却不制动”的感知-动作脱节；<strong>SeamPrune</strong> 则证明在解码器前用 1.8 万参数宽无关统计剪掉 70% 视觉词元即可实测提速 1.45 倍且零掉点，并点破 3D mRoPE 重建位置索引暴跌 31.1 个百分点的隐蔽陷阱。在机器人侧，<strong>SwiftWAM</strong> 以免训练条件互信息探针选定近远时域槽位，从零训练出单卡 4090 上 30 Hz 运行的滚动潜空间世界动作模型；<strong>DirectAct</strong> 跨 WAM 与 VLA 两大架构及 200 次真机实验证实单步零嵌入回归可将动作专家提速逾 9 倍，并用多路径配方划定了去噪的必要边界；<strong>Native-RUA</strong> 以 9B 开源模型统一二维网格指点、闭式多视角三角化与受保护递归强化学习刷新 OOD 操控，<strong>AMiND</strong> 让智能体直接读写世界动作模型原生 KV 缓存破除语言接口精度瓶颈，<strong>WAIM</strong> 则借高斯平滑三维动作图像证实跨本体数据从千小时扩展到七千小时的零样本迁移收益。</p>
<p>在通用基础方法与评测科学上，<strong>APEX</strong> 为离线可验证奖励强化学习确立了零温度准确率投影目标，仅靠两行 KL 坐标伯努利损失就在数学推理与多轮搜索问答上全面击败离线基线并反超在线 GRPO，同时给出群组正负例配比的统计诊断；<strong>WorldAtlas</strong> 则以逾万资产、44 个模型与 200 人盲评统一四大世界生成范式，系统揭示了时空一致性与物理合理性负相关（ρ=-0.43）、30 秒至 60 秒长时序动作与记忆塌陷等关键盲区，为后续驾驶与具身世界模型提供了更严格的诊断标尺。</p>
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
