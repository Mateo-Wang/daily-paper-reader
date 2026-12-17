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
      <span class="dpr-home-dashboard-kicker">2026-12-17</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 13 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>13</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-17 07:35:20 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">13 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models">LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models</span></li><li><span class="dpr-home-dashboard-paper-title" title="Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment">Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment</span></li><li><span class="dpr-home-dashboard-paper-title" title="MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models">MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>8</strong></span><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>7</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>6</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">8.6 <strong>2</strong></span><span class="dpr-home-dashboard-tag">Benchmark &amp; Eval <strong>2</strong></span></div>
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
<p>今日研究围绕<strong>世界动作模型潜空间与接口重塑、原生视觉语言控制与高效后训练，以及世界模型与智能体闭环评测的科学审计</strong>三条主线纵深展开。在世界模型究竟该在何种空间与接口上落地这一核心分歧上，<strong>LaDrive</strong> 证明在冻结通用 VFM 上用场景预测、动作规划与特征重建三梯度联合塑形超紧致潜空间，仅靠单前视零标注即可在 NAVSIM、HUGSIM、AlpaSim 与 Odyssey 四大闭环基准击败百亿参数或视频像素世界模型；<strong>WindowWorld0</strong> 从大规模双臂预训练审计中得出呼应结论——视频与动作梯度近似正交（余弦仅 0.003），修好分视角独立编码、2+2 异频时间窗与实测法兰相对位姿带来的真机收益（+23.0 pp）远超追加七千小时遥操数据；<strong>HWM-0</strong> 则从规模上限探索十万小时统一世界建模与模态对齐 RoPE，横扫十项仿真（含三项灵巧手榜）并量化人手视频缩放律，但真机组合任务的“高进度低完成”也暴露了大底座的收尾瓶颈；在车端部署侧，<strong>BADAS-3-Edge</strong> 凭借 2,000 万段行车记录仪先验与双相位共享权重 KV 缓存流，首次把四任务世界模型塞进 2.9 W / 1 GB 芯片实现 8 Hz 三小时零超时运行；<strong>DriveRSI</strong> 则探索在单 MoT 架构内融合策略、模拟器与评估器并做动态失败重挖 Flow-GRPO，产出极具实战价值的防崩塌配方。</p>
<p>在策略架构与强化学习后训练范式上，<strong>SPAR</strong> 打通了无动作头原生 VLM 从回放数据引擎、45B 具身 CPT、22 词元运动学短思维链共微调、周期免疫 FDPO 强化学习到状态保护混合量化 CUDA 巨核的全生命周期，不仅将系统二空间推理内化为单卡 92 ms 零思维链控制，还用 16 基准审计揭露了多款工业 VLA 的通用能力塌陷；<strong>MCL-VLA</strong> 以仅 +4% 耗时在轻量驾驶 VLA 尾部嵌入因果多选查询与 0.11% 参数冻结假设后训练打分器，登顶 Bench2Drive 与 Fail2Drive 纯视觉 VLA 并以 1/16 参数在实景 AlpaSim 超越 10.5B Alpamayo；<strong>Track Action Model（TAM）</strong> 直接重塑 3D 视频点追踪器为参考锚定动作策略，借全程联合稠密轨迹监督在物体大幅位姿偏移与 LIBERO-PRO 位置互换上实现断层外推；<strong>ReOPD</strong> 以极简的主从符号共识化解师生梯度冲突，让 1B 剪枝学生以 2.1 倍速在仿真与双臂真机全面反超 4B 教师；<strong>MemoryDP</strong> 则用 14.5M 三层轻量记忆配合跨集记忆交换因果验真，攻克千步级状态歧义操作。</p>
<p>在智能体边界与世界模型可信度审计上，三项工作共同拉高了领域的科学准绳。<strong>REINS</strong> 开源了智能体驾驶脚手架，证明未经驾驶微调的 Gemini 4 Neon 借代码沙盒即可刷新 Bench2Drive 纯图像纪录并成为 Fail2Drive 长尾泛化唯一零退化方法，更用受控消融坐实“讲清车身控制胜过完美感知”；与此同时，<strong>Correlation Is Not Agreement（TwinTrial）</strong> 经 419 次配对真机审计揭穿高聚合排序相关性（τ=1.00）背后潜藏着近半单次裁决错误、八成画面清晰的“干净假失败”以及反预测的 VLM 裁判置信度（AUROC 0.37）；<strong>Can a Driving World Model Take Both Exits?</strong> 则从数学可辨识性出发，用三阶段反事实审计揭露双出口基准存在全区间通关的闭眼捷径，且生成后纯显示贴图即可让运动观测器凭空制造虚假交互，为下一代世界模型基准划定了必须先过的反捷径底线。</p>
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
