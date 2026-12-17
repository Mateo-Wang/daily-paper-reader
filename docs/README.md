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
      <span class="dpr-home-dashboard-kicker">2026-12-18</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 14 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>14</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-17 18:57:25 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">14 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling">ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling</span></li><li><span class="dpr-home-dashboard-paper-title" title="Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space">Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space</span></li><li><span class="dpr-home-dashboard-paper-title" title="Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces">Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">VLA &amp; Architecture <strong>5</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>4</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>2</strong></span></div>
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
<p>今日研究沿着<strong>世界模型潜空间与去视频化提速、实时交互接口与多时间尺度闭环控制，以及驾驶闭环评测与多传感器仿真可信度</strong>三条主线形成高度呼应。在世界动作模型最核心的“表征选择与推理延迟”分歧上，<strong>ReWAM</strong> 在统一 698M 流匹配骨架下控制变量横评九种世界表征，揭示了动作恢复、世界-动作一致性与规划得分间的强相关律，确立自监督视觉特征（DINOv3）全面领先像素 VAE 与 BEV，并通过 <strong>ETI-cache</strong> 反转因果掩码实现训练期世界监督直传动作专家、推理期 59 ms 纯动作执行；在机器人侧，<strong>Cosmos-Latent-Policy</strong> 给出了异曲同工的突破——用仅 1.05M 参数的潜空间查询网关从冻结 16B 视频生成器榨取运动先验，策略阶段彻底卸掉视频生成器实现五倍提速，在四大仿真与 UR7e 真机全面反超原百亿底座；表征底层方面，<strong>360°-JEPA</strong> 则证明沿球面旋转精确物理射线做潜空间对齐，仅需 1.5 卡时零推理开销即可让普通平面 ViT 几乎抹平 360° 极区塌陷并单调扩展至 6.7B。</p>
<p>在具身操控与实时控制范式上，多篇工作从接口、触觉、记忆与数据四个切口合力突破泛化与延迟瓶颈。<strong>Lento 1.0</strong> 揭示智能体-机器人接口（ARI）的偏差-方差倒 U 律，以五原语极简完备接口配合无思维链纯仿真闭环微调与 RUAInfer 云边重叠加速，让开源 27B 模型在八大仿真均分反超闭源旗舰并将真机延迟压至 0.89 秒；<strong>TouchCompass（Touch in the Loop）</strong> 携 3.2 万条含恢复轨迹的 TouchAtlas 数据集，用中层流式交互调制在多步去噪途中注入实时触觉与执行残差，根治异步动作块边界跳变并在接触密集真机任务大幅领先；<strong>HERM-VLA</strong> 以零额外编码器的单视角键值检索与循环工作记忆，仅增 16 ms 即让长程非马尔可夫操作跃升近 16 个百分点；<strong>Web-VLA</strong> 从 150 万小时野生视频提炼 8.5 万小时三维手部动作，证实第三视角多样性在近万小时第一视角与真机数据之上仍带来决定性泛化增量；在强化学习与抗扰侧，<strong>TrustIntervene</strong> 让掩码深度世界模型在执行前认证自动恢复动作将真机人工接管率大降四成，<strong>STAR</strong> 则通过“先学控制再离线对齐表征”零交互大幅拉升视觉 RL 与扩散策略的抗扰上限。</p>
<p>在自动驾驶推理、底盘安全与闭环仿真评测上，五项工作共同把研究推向更贴近真实物理与长尾交互的深水区。<strong>LaVLA</strong> 拆穿隐式思维链中大容量解码器绕过隐变量与梯度浪费的症结，以证据-动作链路监督、0.8B 无旁路解码器与失配加权刷新规划表现；<strong>ChassisHarness</strong> 在亚毫秒级确定性四支柱控制内核与异步大模型间建立向上物理能力包络合约，在低附着幻觉与推理卡顿下彻底消除甩尾；<strong>RigSplat</strong> 首次在动态高斯仿真器中统一异步共享刚体位姿、外参精修与相机/激光雷达/毫米波三模态渲染，令零微调下游 3D 检测器大幅回血；而 <strong>ReCast（Do Occupancy World Models Really Follow Actions?）</strong> 与 <strong>Scene2Flow</strong> 分别从“反事实轨迹动作忠实度”与“端到端策略对周边车流的振荡与拥堵外溢”切入，前者用相对位姿绑定可变形注意力大幅修复分布外失控，后者用碰撞分期与暴露归一化协议戳破了自车中心评测与粗放统计口径的盲区。</p>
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
