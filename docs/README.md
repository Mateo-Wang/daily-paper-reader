<!-- dpr-frontier-home -->
<section class="dpr-home-frontier-card dpr-home-panel" aria-label="AI 前沿">
  <div class="dpr-home-panel-header">
    <h3 class="dpr-home-frontier-title">AI 前沿</h3>
    <a class="dpr-home-frontier-history" href="#/frontier/README">历史精选 <span aria-hidden="true">›</span></a>
  </div>
  <p class="dpr-home-frontier-summary">本周精选 <strong>1</strong> 篇前沿论文 · 累计共推荐 <strong>7</strong> 篇前沿论文</p>
  <div class="dpr-home-frontier-week">
    <span class="dpr-home-frontier-week-label">└─ 2026 第 41 周</span>
    <ul>
    <li class="dpr-home-frontier-item"><a href="#/frontier/2026-W41/qwen-qwen-image-2-1">Qwen/Qwen-Image-2.1</a></li>
    </ul>
  </div>
</section>
<!-- dpr-frontier-home -->

<section class="dpr-home-notice-card dpr-home-panel" aria-label="更新公告">
  <div class="dpr-home-panel-header">
    <h3 class="dpr-home-notice-title">更新公告</h3>
  </div>
  <div class="dpr-home-notice-entry">
    <span class="dpr-home-notice-date">11-29</span>
    <div>
      <span class="dpr-home-notice-entry-title">论文调研评分与追踪升级</span>
      <span class="dpr-home-notice-entry-summary">综合研究质量、方法启发与领域契合度，新增九轴覆盖轮询和论文卡片进展原地更新。</span>
    </div>
  </div>
  <div class="dpr-home-notice-entry">
    <span class="dpr-home-notice-date">11-29</span>
    <div>
      <span class="dpr-home-notice-entry-title">论文解读模板升级</span>
      <span class="dpr-home-notice-entry-summary">固定六大章节，按论文复杂度灵活展开，完整保留摘要并标注实验出处。</span>
    </div>
  </div>
  <div class="dpr-home-notice-entry">
    <span class="dpr-home-notice-date">11-28</span>
    <div>
      <span class="dpr-home-notice-entry-title">多源 Agent 调研与研究脉络</span>
      <span class="dpr-home-notice-entry-summary">按研究问题扩展检索，新增宏观脉络与盲区反查，取消每日入库篇数上限。社交公开线索回溯原始材料核验。</span>
    </div>
  </div>
</section>

<div class="dpr-home-dashboard-grid">
<section class="dpr-home-dashboard-card dpr-home-report-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">2026-12-11</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 10 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>2 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>10</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-body">最近更新：2026-12-11 07:58:52 UTC<br>状态：成功</p>
</section>
<section class="dpr-home-dashboard-card dpr-home-brief-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">合并后生成</span>
      <h3 class="dpr-home-dashboard-title">今日简报</h3>
    </div>
    <strong class="dpr-home-dashboard-count">AI</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<p>2026-12-11 经多通道全窗口抓取（固化工具 `src/daily_fetch.py` 回扫补齐 3,061 篇未见 arXiv 候选与 236 篇 HF Daily，零覆盖缺口）及 `src/daily_triage.py` 初筛后，累计全文精读 21 篇并经三维锚点校准与代码闸门筛选（中位数 7.48，≥8.5 占比 14.3%，零通胀警告），共入库 10 篇（自动驾驶 8 篇、具身机器人 2 篇；优先精读 5 篇）。今日主线高度聚焦于**驾驶 VLA 想象交互自改进、零推理延迟 3D/LiDAR 几何内化与可编程驾驶世界模型**：InteractVLA（8.70）以非对称动作—转移双 Transformer 闭合多步想象交互 GRPO 并在 Bench2Drive 达 91.13 DS；GeoAuto（8.68）与 JoLI（8.32）分别在驾驶 VLA 与驾驶世界模型中验证了“训练期硬几何监督 + 推理期零开销剥离”的最优性价比；Speculative Rendering（8.56）将生成式闭环 RL 采样成本削减 42%；Seoul Drive Model（8.44）与 DriveVerse（8.20）分别推进了城市级可编程交通世界模型与可解性校验对抗闭环评测；具身方向则由 Steer-S1（8.42）和 RoboLive（8.08）分别突破可引导世界动作模型缩放与冻结 VLM 注意力免解码实时控制。</p>
  </div>
</section>
<section class="dpr-home-dashboard-card dpr-home-deep-card">
  <div class="dpr-home-dashboard-header">
    <div>
      <span class="dpr-home-dashboard-kicker">今日累计</span>
      <h3 class="dpr-home-dashboard-title">精读推荐</h3>
    </div>
    <strong class="dpr-home-dashboard-count">10 篇</strong>
  </div>
  <div class="dpr-home-dashboard-body">
<ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction">InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction</span></li><li><span class="dpr-home-dashboard-paper-title" title="GeoAuto: Output-Level Geometry Supervision for Driving VLAs">GeoAuto: Output-Level Geometry Supervision for Driving VLAs</span></li><li><span class="dpr-home-dashboard-paper-title" title="Scalable Rollout Generation for Generative Driving Simulators">Scalable Rollout Generation for Generative Driving Simulators</span></li></ul>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>8</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>5</strong></span><span class="dpr-home-dashboard-tag">Closed-Loop Sim <strong>3</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>2</strong></span><span class="dpr-home-dashboard-tag">Agentic Policy <strong>2</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>2</strong></span></div>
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

<section class="dpr-home-hotwords-card dpr-home-panel" data-dpr-home-hotwords aria-label="AI 精选研究主题">
  <div class="dpr-home-panel-header">
    <div>
      <p class="dpr-home-hotwords-eyebrow">DEEPSEEK CURATED</p>
      <h3 class="dpr-home-hotwords-title">AI 精选研究主题</h3>
      <p class="dpr-home-hotwords-range">正在整理近两周论文与 AI 前沿…</p>
    </div>
    <span class="dpr-home-hotwords-live" aria-label="由 DeepSeek 提炼">CURATED</span>
  </div>
  <div class="dpr-home-hotwords-empty">
    <strong>正在等待精选主题</strong>
    <span>DeepSeek 会从近期论文与 AI 前沿中提炼少量值得关注的技术信号。</span>
  </div>
  <p class="dpr-home-hotwords-hint">点击主题，可在左侧论文库中继续检索</p>
</section>
