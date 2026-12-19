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
      <span class="dpr-home-dashboard-kicker">2026-12-20</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 14 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>14</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-19 19:31:01 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">14 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Rethinking Exploration in Online RL with Diffusion-Based Robot Policies">Rethinking Exploration in Online RL with Diffusion-Based Robot Policies</span></li><li><span class="dpr-home-dashboard-paper-title" title="Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation">Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation</span></li><li><span class="dpr-home-dashboard-paper-title" title="End-to-End Driving via Decoupled Camera-LiDAR World Modeling">End-to-End Driving via Decoupled Camera-LiDAR World Modeling</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>8</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>6</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>5</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>4</strong></span><span class="dpr-home-dashboard-tag">RL &amp; Reward <strong>4</strong></span></div>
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
<p>今日研究聚焦<strong>具身扩散/流匹配策略后训练与世界动作模型效率突破、自动驾驶安全捷径清除与闭环交通仿真、以及在线三维感知与多模态空间评测防作弊</strong>三条清晰主线。在机器人策略后训练与世界动作模型方向，<strong>PACE-GRPO</strong> 通过实证测出链内去噪扰动在抵达执行端时衰减至不足 1% 的根因，改以输出空间持久窗口探索与末步梯度代理，横跨 Cosmos Policy 与 π0.5 在多套仿真与真机上实现全面跃升；<strong>PVD</strong> 在严格受控单因素对照中证实，对流匹配 VLA 蒸馏而言“监督教师中间求解器速度场”显著优于“监督最终动作块（DAgger）”，并诚实划定了极少步数与跨步数网格的崩溃边界。围绕世界动作模型的鲁棒性与推理开销，<strong>SLAP</strong> 提出“像素适于预训练、语义潜变量单步回归适于后训练”的范式，裁去 Wan2.2 后半层并缓存 KV 使推理提速 4 倍且在零机器人预训练下大幅拉升 OOD 表现；<strong>Sage-DexMan</strong> 将灵巧手 WAM 物理分解为视频、3D 手物点流、URDF 正运动学手部拓扑与关节动作四元链，在双臂 20 自由度真机上大幅拉开与 Cosmos 3 的差距；<strong>Cardea</strong> 以零额外主干参数的注意力对数门控自发学会按阶段动态权衡“看眼前”与“信想象”；<strong>LARO</strong> 则借同一座 4 层潜空间 Transformer 兼任前瞻起草与批推演打分，在四足真机机载 10 Hz 跑出 86.7% 零样本导航成功率；<strong>Smooth-RTC</strong> 更用雅可比特征谱揭露 RTC 存在无法调平滑的真机安全硬下界，证明极简无雅可比凸混合即可安全部署。</p>
<p>在自动驾驶闭环仿真、安全鲁棒与显式建景上，多篇工作直击被主流过滤榜单掩盖的真实短板。<strong>ACF + FR Credit</strong> 以仅 14.7M 参数的物理空间智能体中心流在场景初始化上击败 6 亿参数潜空间模型，并借评测指标直方图可加性给出零重仿真闭式反事实信用分配，登顶 2025 Waymo Sim Agents 总榜第一与 Waymo 场景生成闭环第一；<strong>ClearDrive</strong> 揭露仅调暗前车刹车灯（占画面 0.24% 像素）即可令主流相机-激光雷达规划器碰撞暴增 5.8 倍的 2D 捷径，通过 4 帧纯雷达隔离静态分支与训练期可剪除动态占据头守住安全底线；<strong>TD-SRFT</strong> 将专家接管监督与伪仿真 GRPO 融进单阶段并引入能力感知双重控流，以更少算力反超序贯 SFT→RL 刷新 Bench2Drive VLA 榜单；<strong>DriveMirror</strong> 则推出首个面向动态驾驶场景的可执行 Blender 代码构建基准，系统揭示前沿多模态编码智能体“前视逼真但鸟瞰三维度量严重失真”的共性瓶颈。</p>
<p>在三维基础感知与具身评测科学上，三篇高含金量诊断工作共同抬高了领域的实证标尺。<strong>WASO</strong> 经 Oracle 误差拆解锁定每帧深度尺度漂移是因果在线 3D 点追踪的核心代价，以训练无关的世界锚定 PnP 尺度优化让单帧深度基础模型在双向模式下反超离线 3D 追踪 SOTA 并外溢赋能视频深度与位姿估计；<strong>COOK-E</strong> 将自适应人类伙伴、精细双臂操作、自然语言通信与真实墙钟延迟融进仿真与真机厨房协作，证明在 80 组前沿 Agent 与 VLA 配置中有 79 组因高延迟阻塞与失误而拖累人类单干；<strong>EgoShift</strong> 用相机视场几何解析钉死第一人称空间更新的纯动作捷径上限，揭穿全部前沿 VLM 在 90°/180° 旋转中几乎不看图、仅靠“正前方先验”作答且加长推理预算反而倒退的深层缺陷。</p>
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
