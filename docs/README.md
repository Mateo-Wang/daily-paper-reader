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
      <span class="dpr-home-dashboard-kicker">2026-12-28</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 12 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>12</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-27 19:09:04 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">12 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Everett: Exact and Efficient State Restoration for Autoregressive World Models">Everett: Exact and Efficient State Restoration for Autoregressive World Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="NaviWAM: Coupled World-Action Prediction for Embodied Navigation">NaviWAM: Coupled World-Action Prediction for Embodied Navigation</span></li><li><span class="dpr-home-dashboard-paper-title" title="GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving">GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving</span></li></ul></div>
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
<p>今日研究围绕<strong>世界模型底层系统算力突破、几何感知多模态驾驶仿真与超长序列 3D/4D 重建，以及具身全身自演化与评测防捷径审计</strong>三条核心脉络全面推进。在世界模型推理与后训练系统底层，<strong>Everett</strong>（UCLA+DiDi+Intel）发掘滚动自回归视频模型在层粒度的固定跨度依赖三角形，以极简谱系锚点与分层隐状态物化实现任意历史块逐位无损回滚，将首帧恢复延迟压低高达 11 倍、较重算快 26 倍且可回溯历史扩容 24–1,441 倍；<strong>KeyTree</strong> 则把交互式机器人世界模型的 GRPO 后训练组织成物理感知自适应前缀树，借无拷贝 RoPE 重基、投机分叉与空间噪声预测头将 1B DROID 世界模型训练提速 9.3–10.0 倍、整轮更新提速近 6 倍且保持重要性比严格等于 1.0；而在离线到在线扩散策略适应上，<strong>DiPA-WM</strong>（UC Davis+TRI）把世界模型拆分为冻结上下文编码器与持续在线更新动力学适配器，从源头化解扩散去噪条件漂移并在 MuJoCo、双臂操控与 CARLA 驾驶导航全线提升多款扩散/流匹配策略。</p>
<p>在自动驾驶多模态生成、长程三维重建与长尾安全评测上，<strong>GMWorld</strong>（北大深研院+引望智能）通过射线几何先验（RGP）、双向几何交互（BGI）与可靠性精修（RGR）单阶段联合生成环视相机与 32×1024 LiDAR，以 2.72 FID / 8.83 FVD 刷新 nuScenes 表现并推出 X-Metric 跨模态几何一致性评测；<strong>VGGT-Confluence</strong> 揭示 VGGT 参考帧 Camera/Register token 的“帧汇”现象，免训练构建选择性跨窗通信与分层尺度锚点，在 4,541 帧 KITTI 全序列将平均 ATE 压至 15.891 m、峰值显存省 66.2%；<strong>PixWorld4D</strong>（小米汽车+上交+CMU）以光流+深度驱动的高斯传输双向耦合 Wan2.2 视频生成与 4DGS 重建，全面领先 DyCheck/TUM-Dynamics 与 TAPVid-3D；<strong>SceneGrow</strong>（同济+51Sim）结合可见性感知全局高斯增长与离线高斯教师蒸馏精修，把 Waymo 16 秒新视角 FID 降至 48.46 并零样本迁移 Argoverse 2；评测端，法雷奥 <strong>Tail2Drive</strong> 推出 75 个极端非标长尾场景的协作式 CARLA 1.0 闭环基准，六款在 Bench2Drive 拿到 67–89% 的顶尖端到端与 VLA 策略在长尾中成功率断崖跌至 1.3–9.3%。</p>
<p>在具身导航、跨本体流式世界模型、人形自演化与视频裁判审计方面，<strong>NaviWAM</strong>（北大+Galbot，ICLR 2027）用共享双流预测器耦合导航轨迹与下一帧潜特征预测，既能吸收无动作视频做离线域自适应（VLNVerse 零动作标注提分 6.91/7.07 点），又在部署期关闭视频流零开销推理，RxR-CE 冲上 63.6/52.5；<strong>RoboForcing</strong> 把人手与多本体机械爪统一投影为图像平面 2D 关键点轨迹，借 30B/2.9B 稀疏 MoE 与双向教师自推演分布对齐将 4 步流式生成反超 40 步因果教师 0.45 dB 且手部控制误差较 Cosmos3 狂降近七成；<strong>WBC-Agent</strong>（USC）在冻结 ScaleBFM 全身控制器上经 1,372 智能体小时自演化出 188 项带回归保护的人形技能，在线 LLM 耗时直降 92 倍并在宇树 G1 真机闭环落地；最后，<strong>Logo Is All You Need?</strong> 以 390 对视频因果审计揭露 VideoScore-v1.1 贴一枚半透明水印或中性灰块即可虚高 +1.07 分的严重捷径漏洞，并给出零掉点的补丁不变微调修复方案。</p>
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
