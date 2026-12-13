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
      <span class="dpr-home-dashboard-kicker">2026-12-14</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 13 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>13</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-13 16:19:24 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">13 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding">One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding</span></li><li><span class="dpr-home-dashboard-paper-title" title="DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?">DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?</span></li><li><span class="dpr-home-dashboard-paper-title" title="Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models">Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>8</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>5</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>4</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>3</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>2</strong></span></div>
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
<p>今日研究沿着<strong>世界模型几何解耦与可信度审计、具身数据与闭环强化学习、以及端侧测试时适应</strong>三条主线齐头并进。在物理世界底座的真实性与持久性审计上，<strong>DriveOddsBench</strong> 以预注册精确秩检验与自编码器对齐读数实测 11 款驾驶世界模型，揭穿全员严重低估不确定性且缩放无法自然改善概率校准；<strong>Acting Without Knowing</strong> 跨千余交互物理任务揭示前沿多模态模型“会解题但不懂后果”，新动作迁移甚至逊于静止猜测。与之呼应，<strong>One Latent World</strong> 将紧凑极坐标潜网格与直接射线解码解耦，跨异构激光雷达实现零样本感知跃升；<strong>ONTO（Being Before Seeing）</strong> 以“先立 3D 几何骨架、后挂载体素面外观记忆”的范式将 20 分钟长程重访闭环 PSNR 推升至 22.5–24.6 dB；<strong>WAM-Sim0.1</strong>、<strong>LandV</strong> 与 <strong>PanDWM</strong> 则分别从三层持久化记忆叠加在线流匹配 RL、30/10 非对称视频-无 VAE 雷达双向互惠对齐，以及双半幅全景带配多光心 4D 高斯抬升三条路径推进可控多模态驾驶仿真。</p>
<p>在具身操作的数据缩放、分层协同与真机闭环后训练上，<strong>Lend Me Your Hands</strong> 通过严格单变量受控实验厘清第一视角人类视频配方，证明逐帧相机系、SKEL 解剖学臂关节与免标定后置 PRoPE 可令 17.5k 小时纯人类预训练在零机器人预训练下逼近机器人预训练近九成增益；<strong>WEVO</strong> 利用 3DGS 仿真冷启动与 11 小时失败 Play 中期训练对齐 20 条真机轨迹，在视频世界模型内跑通闭环稠密 DICE-RL，将 Unitree G1 真机成功率从 23.3% 跃升至 75.0%（同时反证直接仿真 RL 会崩至 10.0%）；<strong>PAT</strong> 将云端编排蒸馏至本地 FP8 模型并以无工具在策略自举配回放微调 VLA，在八大基准与盲测真机上大幅超越脚本演示与 RECAP；<strong>DC-HIL + VRA</strong> 则把人工接管精准路由至冻结 VLA 的残差监督、接管前反事实降权与自适应权限边界，单卡将真机精密插孔与移位压杆成功率推上 70%–80%。</p>
<p>在端侧推理加速与三维测试时适应上，<strong>AdaVGGT</strong> 冻结前馈几何主干、仅对深度与位姿头注入低秩 LoRA 并跨重叠时间块因果延续优化器动量，在 KITTI Odometry 上将追踪误差直降 66% 至 6.15 m 并全面超越 ORB-SLAM3，同时详尽剖析了未标定内参引发的光度退化陷阱；<strong>PCP</strong> 则以仅 1.9 ms 的标定动作投影先验与多阶滑窗协方差取代传统视觉显著性剪枝，砍掉七成 VLA 视觉令牌实现 1.5 倍端侧提速，并在真机视觉扰动下反向超越未剪枝原模型。</p>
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
