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
      <span class="dpr-home-dashboard-kicker">2026-12-12</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 13 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>13</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-body">最近更新：2026-12-11 18:59:08 UTC<br>状态：成功</p>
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
<p>今日研究高度聚焦于<strong>物理智能从“离线刷分”走向“真实闭环可用”的四条关键攻坚主线</strong>。在后训练对齐上，<strong>FlowRDM</strong> 将流模型的不可微奖励优化统一为特征空间分布匹配，通过同状态动作对比在闭环驾驶（每起责任事故里程提升 45.5%）、物理世界模型与人形控制上全面突破；<strong>TwinWM</strong> 则借训练期标定数字孪生与 60 步接触加权离线偏好优化把毫米级物理接触刻进 33B 视频生成器，并提出渲染—漂移误差分解，直接揭穿了闭环世界模型中“渲染幻觉掩盖策略漂移”的假象。</p>
<p>围绕世界-动作模型（WAM）与视觉主干的实时化，<strong>SWIFT</strong> 将慢速 Video DiT 移出控制关键路径并配合 18 ms 门控新鲜度载体与连续 RoPE，在四大驾驶基准全面领跑的同时实证了千毫秒同步 WAM 的闭环崩塌；<strong>WM4VLA</strong> 则以相反视角在 VLA 前端串入 31.3 ms 跳步世界模型预测执行时刻画面，显著缓解异步视觉陈旧；通用基础侧 <strong>CausalViT</strong> 通过恒定显存的 KDA+MoTA 因果视觉塔与查询无关稀疏剪枝，为连续多帧视觉流提供了可复用的低冗余编码范式。</p>
<p>在自动驾驶 VLA 安全审计与系统底座上，<strong>Clutch</strong> 与 <strong>ReactBench-AD</strong> 形成镜像互证——前者横评六款 VLA 揭示“思维链在主动动作时有益、常规直行时反而致损”并用生成后后果路由与反事实监督打通对齐，后者以像素级三维反事实基准证明主流 VLA/WAM 对突发障碍几乎失明且常规 RL 会侵蚀急刹本能，而 <strong>DriveSurgeon</strong> 展示了零梯度编辑 265 个死神经元权重即可精准热修冻结驾驶策略；基础设施与开放世界智能体方面，<strong>SpatialRT</strong> 以纯 CUDA 渲染打破无头集群视觉并发高墙，<strong>AGT</strong> 与 <strong>DriveForge</strong> 分别推进野外受遮挡 4D 重建与多视角实时视频仿真，<strong>PyRUA-Coder 1.0</strong> 与 <strong>RAEM</strong> 则分别以代码残差语境和事后召回情景记忆拓展了跨本体实时操控与长程操作边界。</p>
  </div>
</section>
<section class="dpr-home-dashboard-card dpr-home-deep-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">精读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">13 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Flow Model Post-Training as Representation Distribution Matching">Flow Model Post-Training as Representation Distribution Matching</span></li><li><span class="dpr-home-dashboard-paper-title" title="SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving">SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving</span></li><li><span class="dpr-home-dashboard-paper-title" title="Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs">Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>7</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>5</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>4</strong></span><span class="dpr-home-dashboard-tag">VLA &amp; Architecture <strong>4</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>4</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>3</strong></span></div>
</section>
<section class="dpr-home-dashboard-card dpr-home-skim-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">速读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">0 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<p class="dpr-home-dashboard-empty">今日暂无推荐。</p>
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
