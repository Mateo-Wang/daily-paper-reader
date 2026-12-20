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
      <span class="dpr-home-dashboard-kicker">2026-12-21</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 15 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>15</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-20 18:58:00 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">15 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space">GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space</span></li><li><span class="dpr-home-dashboard-paper-title" title="WorldMemory: Unifying Recall and Prediction in World Action Models">WorldMemory: Unifying Recall and Prediction in World Action Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="Distributional Safety for Autonomous Driving via Neural Control Barrier Functions">Distributional Safety for Autonomous Driving via Neural Control Barrier Functions</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>7</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>6</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>4</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>3</strong></span></div>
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
<p>今日研究聚焦<strong>自动驾驶高能效世界动作模型与安全控制、具身长程原生记忆与流匹配单步加速、以及双系统接口与传感器底层的实证审计</strong>三条清晰主线。在自动驾驶决策、安全与基础标定方向，<strong>GaLaDrive</strong> 摆脱了传统视频型世界动作模型对像素纹理与外观的沉重负担，在压缩三维语义高斯潜空间中以单向世界到动作混合 Transformer 仅凭 421M 参数与 140 ms 延迟拿下 NAVSIM v2 Navtest 90.0 与 Navhard 36.7；<strong>Distributional Neural CBF</strong> 精准揭示随机交通下期望障碍函数漏检 1% 尾部碰撞的盲区，通过分布预测消除自举悲观偏置，在 WOSAC 上仅以 0.78% 干预率将车车碰撞压降 98.5% 并零样本迁移至 CAT-K；<strong>Agent-Guided Ensemble Planning</strong> 证出多模型差异化集成适合同模态平均、带工具编码智能体适合在几何分叉处跨模态裁决，夺得 nuReasoning 2026 三项第一；<strong>Sampling-Based Motion Replanning</strong> 与 <strong>KKT-Inspired Learning</strong> 则分别从 2 ms 并行控制空间 MPPI 零曲率违规精修和 KKT 边界敏感安全梯度两路提升端到端规划质量；而 <strong>The Bend Is in the Data</strong> 仅凭录制数据自带的加速度计重力方向，无需真值即揪出六大公开激光雷达数据集 0.075°–0.24° 的系统光束俯仰角误差，修正后垂直漂移直接腰斩。</p>
<p>在具身世界动作模型、长程记忆与流匹配实时控制方向，多篇工作直面“如何记住过去”与“如何又快又稳地动起来”两大瓶颈。<strong>WorldMemory</strong> 让同一座 World DiT 在训练期以 128 个固定门控记忆 token 同时承担历史视频片段回忆与未来预测，在 O(1) 恒定推理开销下把 16 步间隔回忆准确率从 3.3% 拉升至 100%，并在四项双臂真机长程任务上领先 π0.6-Mem 30 个百分点；<strong>GoWAM</strong> 将子目标完成态预测与阶段记忆自蒸馏进无记忆学生，在 20 子任务柔性装包上大幅超越 π0.5；<strong>σ-Shift</strong> 在理论上揭露流匹配满噪端点 σ=1 存在有效监督归零与源信息抹除的终端奇点，提出免训练内部噪声起跳与动作结构化先验，在单步推理下击败 Δ-Flow；<strong>DynaFlow+</strong> 把可微物理动力学嵌入流匹配终点重建，以流时间单阶段统一全身动作追踪与稀疏遥操生成并零样本落地 Unitree G1；<strong>RoboPRM</strong> 则通过仿真中间态反事实分叉补齐测试时引导的局部选向能力，同时诚实暴露现有 WAM 想象推演在细粒度接触保真度上的短板。</p>
<p>在三维基础先验与具身评测科学上，三篇高密度受控研究为下一代架构划定了明确标尺。<strong>GenMap</strong> 在严格同数据同监督的缩放对比中证实，1.3B–14B 视频扩散主干在前馈三维重建上拥有远陡峭于 DINO 自蒸馏与 V-JEPA 2.1 的几何缩放斜率，以直接几何解码将点图误差较 MapAnything (Apache) 大降逾 30% 并超越 VGGT-Ω 与 Depth Anything 3；<strong>Context Conditioning in VLAs</strong> 横评六大 VLA 家族与三套基准，确立“只传策略看不见的最小信息、严防冗余文本锁死格式依赖、用规划器真实输出对齐闭环训练”四条双系统文本接口铁律；<strong>LIBERO-Belt</strong> 将传送带运动、无计数重复与实测推理延迟计费引入桌面操控，证明延迟足以直接翻转 VLA 榜单排名并以极简双帧差分通道 πΔ 领跑仿真与真机；<strong>Control-Aware Tokenization</strong> 则通过通道 ZCA 白化与等预算解码对照证明静态像素重建精度与世界模型推演可预测性相互解耦，为世界模型分词器适配立下无混淆评测标杆。</p>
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
