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
      <span class="dpr-home-dashboard-kicker">2026-12-23</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 15 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>15</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-23 04:49:46 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">15 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving">Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving</span></li><li><span class="dpr-home-dashboard-paper-title" title="SlotWorld: A Fast Object-Centric World Model for Robot Learning">SlotWorld: A Fast Object-Centric World Model for Robot Learning</span></li><li><span class="dpr-home-dashboard-paper-title" title="Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF">Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>8</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>4</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>4</strong></span><span class="dpr-home-dashboard-tag">Memory &amp; TTT <strong>3</strong></span></div>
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
<p>今日研究沿着<strong>自动驾驶生成规划与推理的底层安全审计、面向长程与接触物理的世界动作模型演化，以及具身智能体实时运行框架与高效三维重建</strong>三条主线纵深推进。在自动驾驶方向，六篇工作密集拷问了“看似稳健实则脆弱”的隐蔽失效根源：<strong>Stable but Wrong</strong> 从极小极大秩下界证明与大规模坐标系反转实验拆穿了单轨迹流匹配速度方差的虚假安全感，提出表示不变预测修正与物理安全余量反向雅可比估计，同时诚实证出零梯度固定物理尺度在闭环重规划中依然以更低延迟占优；<strong>REnF</strong> 通过四类驾驶 VLA 的因果替换揭露模型“自车状态捷径盖过有效推理”的共性病灶，以配对对比解码与纯相机排序门控 VLATS 在极端反应场景全面拉升 12%–36%；<strong>Learning Occlusion-Aware Driving with Self-Play</strong> 用严谨的因子对照打破“仅遮挡观测即可学会防御驾驶”的迷思，证明必须在盲区边界注入逼近幽灵冲突并输入环视遮挡距离图才能在真实舒适度约束下大幅压低碰撞；<strong>Do World Models Help VLMs Anticipate Driving Risks?</strong> 在 9 组世界模型与视觉语言模型矩阵中证出潜词元拼接足以媲美像素解码，却也揭示仅通用视频底座 Cosmos 能零样本跨库迁移，而域内 F1 提升隐含危险召回下滑的代价；<strong>AutoRSI</strong> 借未来运动编码检索与误差加权残差打分器免采新数据刷新 NAVSIM 双榜，<strong>Driving-LRM</strong> 则以动态补丁稀疏体素提升把前馈驾驶 4D 高斯重建与 3D 场景流推上新台阶。</p>
<p>在世界动作模型（WAM）与具身操作策略方向，五篇工作从速度、接触物理、长程记忆与规模化离线强化学习四个维度补齐关键拼图。<strong>SlotWorld</strong> 用共享初始化的 3–6 个单位超球面对象槽联合端到端动力学，把世界模型推演速度拉升至每秒二十万步，实现单卡 29 秒想象强化学习并在真机气垫球击败训练 15.6 小时的视频底座；<strong>FoCo-WAM</strong> 针对接触力自相关捷径提出静止动作参照的反事实差分监督与在线刚度收缩校准，将其封装为冻结大模型可调用的 MCP 物理推演工具，把双臂五指真机插充电器成功率从 30% 提至 70%；<strong>REARVIEW</strong> 面向长程人形全身操作提出动作监督门控槽记忆与无标注直通 Gumbel 单潜帧前瞻，在恒定显存与异步解耦下于天工真机大涨 24.3 分；<strong>DexWLA</strong> 将第一视角人类视频预训练扩至 32,000 小时并结合全模态特权世界建模，定量发现人类视频对 22 自由度灵巧手的迁移红利达到平行夹爪的 2.4 倍；<strong>Rehearsal</strong> 则搭建起 256 卡近线性扩展的 SGLang 离线 MBRL 系统，依托每视角独立编码世界模型 Saros 与关键帧短视域评分准则优化 RIMPO，在 200 项真机任务上实现 25.1 个百分点的大幅跃升。</p>
<p>在具身运行框架、闭环记忆理论与基础三维几何加速方面，四篇工作直击系统级瓶颈。<strong>Action Error Is Not Consequence</strong> 从率失真理论推导出以动作灵敏度、闭环增益与物理间隙加权的闭环逆注水法则，证出最小化平均开环动作误差会保留错误记忆，在双夹具仿真中打出 62.5 个百分点的比特分配反转；<strong>Where Thought Meets the World</strong> 首次将具身智能体运行框架（Harness）形式化为 S2–S1–S0 三层闭环与接地、连续性、经验转化三大鸿沟，并通过对 26 项主流基准的系统审计揪出安全指标普遍缺位与暂停时钟掩盖真实延迟的共性顽疾；<strong>LiveRUA</strong> 以仅占 0.99% 参数的冻结视觉 LoRA 监控器配首词元阻尼软刹与变量保留代码回滚，零误报实现 90 次 6-DoF 真机零样本打断；<strong>Relay3R</strong> 则在免训练前提下彻底拆开“进入冻结三维骨干的锚帧”与“贡献像素观测的全部帧”，借助双锚光流 PnP 与遮挡感知深度接力为 VGGT、π³ 与 MapAnything 带来 3 至 5 倍提速并可正交叠加内部词元加速器。</p>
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
