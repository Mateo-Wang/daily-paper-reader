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
      <span class="dpr-home-dashboard-kicker">2026-12-13</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 12 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>12</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-12 18:59:55 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">12 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Driving World Models Move the Camera, Not the Scene">Driving World Models Move the Camera, Not the Scene</span></li><li><span class="dpr-home-dashboard-paper-title" title="TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models">TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="AR-WAM: Efficient Streaming World-Action Modeling for Autonomous Driving">AR-WAM: Efficient Streaming World-Action Modeling for Autonomous Driving</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>8</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>3</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>3</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>2</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>2</strong></span></div>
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
<p>今日研究紧密围绕<strong>世界模型从“会画视频”走向“真可控、可交互、可落地的物理底座”</strong>展开三条主线。在世界模型真实性与可控性审计上，<strong>Driving World Models Move the Camera, Not the Scene</strong> 用真实重定时 LiDAR 与双目视差揭穿六大开源驾驶世界模型“相机动了但场景几何没动”的假可控，并定位出规划—几何通道错配；<strong>NaviX-WAM</strong> 则从联合生成内部切入，以 TCAC 稀疏跨模态锚点与 VISTA 轨迹对齐直接缩小视觉与动作脱节鸿沟；<strong>Nostos</strong> 用 0.115% 参数的双槽像素重投影与 Null 槽注意力为流式世界模型补上转身回访的场景持久性。</p>
<p>在高效世界-动作建模与具身规模化上，<strong>AR-WAM</strong> 用无条件因果历史 KV 缓存叠加单步纯噪声未来与 Dr. GRPO，让单前视相机在 NAVSIM 冲上 94.0 PDMS 且延迟压至 133 ms；<strong>DFM-WAM</strong> 证明 2.3B 纯离散流匹配搭配转移核精确相消 PPO 与视觉变化奖励，即可追平乃至反超 5B–8B 连续基线；<strong>TouchWAM</strong> 以统一触觉潜空间、手部槽位与 8,048 小时人机语料并配高频触觉反射全面刷新触觉灵巧操作榜单且全量开源；<strong>Entangle</strong> 则借严格时空对齐的 V2V 人类演示与同任务对比学习打通零微调上下文操作泛化。</p>
<p>在端到端闭环规划与 4D 神经仿真底座上，<strong>NaviDrive</strong> 将 SD 地图长视界导航显式拆解为五类元动作与解码器级隔离专家，配合 3DGS 反事实导航增广在 Odyssey 闭环飙升 20 分；<strong>STRIDE</strong> 与 <strong>IGGLoop</strong> 分别沿着多模态 PTv3 自监督实例分解与 176M 无位姿 Looped Transformer 两条路线推进可编辑前馈 4D 驾驶重建；<strong>Making the World React Realistically</strong> 首次打通视觉闭环 MARL 背景车与 3D 锚定动态车灯，而 <strong>WorldOcc</strong> 反其道而行之，用无参数刚性参考帧算子配 91K 对抗策略跑出 1270 FPS 闭环占据仿真并揭示开闭环脱钩。</p>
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
