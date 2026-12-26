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
      <span class="dpr-home-dashboard-kicker">2026-12-27</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 12 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>12</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-26 18:45:17 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">12 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials">PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials</span></li><li><span class="dpr-home-dashboard-paper-title" title="Act by Drawing: Robot Actions as Pixels for World Action Models">Act by Drawing: Robot Actions as Pixels for World Action Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction">FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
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
<p>今日研究沿着<strong>物理先验驱动的自动驾驶规划与 3DGS 重建生成、视频-动作统一表征与高速合成数据引擎，以及高接触安全控制与长程世界模型系统优化</strong>三条主线纵深展开。在自动驾驶规划与三维仿真底座上，<strong>PhiDrive</strong> 将周围交通参与者建模为各向异性移动风险势能场，先以势能值与空间梯度监督视觉记忆再接条件流专家与 Risk-GRPO，在 NAVSIM v1/v2 分别冲上 92.84 PDMS 与 86.29 EPDMS，1,298 困难场景在 RL 前即暴涨 86.2%；<strong>UniPLM</strong> 则在仅 1B 轻量 VLM 内以世界先验注入与物理量编码器免 RL 拿到 89.7 PDMS 与 6.1 FID 且无灾难性遗忘；三维场景底座方面，<strong>FORA</strong> 按预览误差与跨帧时间支撑动态分配视频窗内前景高斯预算，接入四款前馈模型在 202 个 Waymo 场景全线提分并零样本迁移 nuScenes 插值大涨 4.41 dB，<strong>DriveReGen</strong> 则直接在带度量尺度与视场角的前馈重建空间生成 3D 高斯驾驶场景，较 InfiniCube 将 Waymo FVD 狂降 58.0% 且显著压低 LiDAR 深度误差。</p>
<p>在具身世界-动作模型表征与多源数据缩放上，多篇工作给出极具张力的范式对照。<strong>Act by Drawing</strong> 摒弃外挂动作头，将 6-DoF 末端状态与未来位姿画成视频画布内 3 波段规范化像素动作面板，纯用视频损失微调 Wan2.2-5B 即可达到毫米级精度，在 LIBERO-Plus（88.1%）、真机 Franka（75.8%）与双臂 Galbot（58.3%）大幅领先 OpenWAM 并在 FLUX 3 留出技能上近乎翻倍；<strong>SplatWorlds</strong> 将静态 3DGS 视觉环境与动态物理交互种子解耦，以 3.2 秒/样本（较 Cosmos 3 边际提速 2,076.8 倍）在 1,116 个场景高速离线重组，联合少量真机数据将 π0.5 真机成功率由 72.2% 拉升至 91.1%；<strong>Σ-0</strong> 通过头/根/腕位姿与十指尖达成几何统一遥操、穿戴人动捕与公开数据集，在 Unitree G1 真机混池后将 OOD 成功率由 8.3% 推升至 61.7%；<strong>Pelican-Sim 2.0</strong> 则以可组合移动/操作视频、三流 DiT 与智能体关键帧记忆 AKM 统一导航、驾驶与移动操控仿真并包揽四大公开榜第一。</p>
<p>在世界模型在线强化学习、高接触安全控制与长程推理系统底层，<strong>COSMIC</strong> 借对偶初始噪声构造组内对比并用符号冲突感知优化 SCAN 剔除物理与画质撕裂样本，仅用 1.35K 无目标条件便令 2B 的 Cosmos-Predict2.5 在 PAI-Bench-G 领域分反超官方 14B 版；<strong>PhysBarrier-WM</strong> 将无除法多胞体控制障碍塞进单个 Triton 内核跑出 0.075–0.115 ms p99 的 1 kHz 安全盾并配无状态 4-bit 抖动与保结构接触世界模型，在 ManiSkill3 达 82.3% OOD 安全成功率并将 150 场 GPUDrive_mini 驾驶失败削减 3.0 倍；<strong>TacMimic</strong> 证实训练期向可微世界模型注入局部接触力矢量即可大幅精准化动作雅可比，零样本部署真实 Wuji Hand 2 在无触觉下连续转笔 23 圈；<strong>CadenceKV</strong> 则以免训练多时间尺度预测性 KV 缓存卸载为长程机器人视频世界模型带来 1.90 倍提速与 64% 峰值显存削减。</p>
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
