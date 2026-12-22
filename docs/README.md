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
      <span class="dpr-home-dashboard-kicker">2026-12-22</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 15 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>15</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-21 19:05:17 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">15 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="WAMology: What Matters in World Action Modeling">WAMology: What Matters in World Action Modeling</span></li><li><span class="dpr-home-dashboard-paper-title" title="R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs">R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs</span></li><li><span class="dpr-home-dashboard-paper-title" title="Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models">Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">Closed-Loop Sim <strong>6</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>4</strong></span><span class="dpr-home-dashboard-tag">VLA &amp; Architecture <strong>4</strong></span></div>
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
<p>今日研究聚焦<strong>世界动作模型（WAM）的底层设计标尺、实时推理极限与安全边界，端到端自动驾驶的低成本闭环演化与跨车型泛化，以及高可扩展流式与批处理三维几何重建</strong>三条主线。在世界动作模型与具身智能方向，<strong>WAMology</strong> 以超过两百个受控策略、三百万次闭环评估与一百六十次真机试验，系统拆解了视频预训练、耦合拓扑、冻结 VLM 先验、空间压缩与稀疏历史六大设计轴，证明真正决定泛化的并非耦合微调而是视觉先验与高分辨率空间 token，从而以少十五倍的训练算力在零样本仿真与真机上击败更大规模底座；<strong>Drift-WAM</strong> 揭示单步控制的成败与像素级 FVD 负相关而与隐空间未来特征对齐高度正相关，用未来特征对齐与逐维漂移损失无需教师蒸馏即在 45.5 ms 下追平十步基线；<strong>CueKernel</strong> 从底层 GPU 算子与静态任务图出发，将延迟 RMSNorm、帧移位打包与 SM 感知切分编入单一持久化 Megakernel，实现三视角 25 FPS 零超时与 50/50 比特级闭环复现；<strong>Solis</strong> 通过对观测、动作与任务进度价值三模态执行流式滚动扩散，在单次前向 9.1 Hz 下显著拉升双臂真机成功率；而两篇犀利的诊断研究则直击隐藏隐患——<strong>Can Action-Free Vision Mislead World-Action Models?</strong> 证出即便所有动作标签完全正确，仅篡改无动作视频的未来视觉监督就足以让 WAM 在特定视觉条件下静默瘫痪，<strong>Executable but Not Composable</strong> 则通过四级反事实审计定位出 VLA 原子技能可执行却无法组合泛化的三大根因，并用层级执行大幅挽回未见组合成功率。</p>
<p>在自动驾驶决策、闭环训练与评测科学方向，六篇工作覆盖了从表征修复、无渲染闭环到跨平台部署与评测审计的完整链条。<strong>R²-VLA</strong> 跳出高成本强化学习后训练范式，在完全冻结 VLM 与动作头的前提下从失败样本中提炼对比表征平移算子库并配以轻量三步预览路由器，以不到十分之一的训练开销在 NAVSIM v2 上大涨 4.74 分并零重训迁移至 Navhard 与 HUGSIM；<strong>SkipDreaming</strong> 用单步流匹配直接从矢量物理模拟器状态合成与预训练感知编码器对齐的隐特征，彻底绕开图像渲染与视觉重编码瓶颈，以 500 SPS 吞吐将 HUGSIM Extreme 场景得分从 0.236 推至 0.423；<strong>KART</strong> 量化了 Alpamayo 2 Edge 跨乘用车、厢式车、卡车与客车相机支架时的严重闭环退化，揭露常规微调“开环误差大降但闭环暴跌”的陷阱，仅凭 4.1M KV 缓存适配器与自采样 Best-of-N 在 26 分钟内实现跨车型闭环恢复；<strong>Progressive Sparse Forcing (PSF)</strong> 揭穿动作 DiT 深层的视觉注意力汇现象，用无额外损失的可微渐进稀疏路由在机器人 OOD 操作与 100K 自动驾驶规划上同步提准并提速近三倍；<strong>DriveTutor</strong> 借助前沿多模态大模型在失败驱动下自动演化十项闭环驾驶技能，将带推理轨迹蒸馏进 2B 学生并在 AlpaSim 超越 34B 底座；<strong>Measuring the Model, Not the Drive</strong> 则以严格配对统计审计敲响警钟，证明相机退化下的开环位移与闭环驾驶得分几乎零相关（r=+0.041），且单次闭环运行底噪高达 64 分，呼吁行业以物理单位、强交互多种子与分项违章重塑评测规范。</p>
<p>在三维与四维几何重建基础设施上，三篇工作分别推进了流式在线、离线大规模与无位姿动态城市三大场景。<strong>Delta3R</strong> 将线性注意力的 Delta 规则改造为帧内双向、帧间因果的帧级 Delta 注意力并配以块级 UT 并行求解，在 100 至 10,000 帧超长视频流上以恒定 11.91 GiB 显存全面领先 SpatialBench Dense；<strong>WorldMirror 3</strong> 依据网络深度三阶段几何涌现规律，以早期 Register、中期 Global 与深层 Hilbert 曲线 3D 稀疏注意力（7R+10G+7S）将前馈多视角重建扩展到单张 80GB 显卡支持 2,000 视角且较 VGGT 提速 4.5 倍；<strong>RigiTree</strong> 则依托多相机共享刚体车身轨迹约束、自车运动补偿场景流与速度外推跨相机缝合，在无需外部定位、激光雷达与 3D 框的前提下将 Argoverse 2 位姿误差压低 63 倍并实现动态城市 4D 高斯重建。</p>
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
