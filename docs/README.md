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
      <span class="dpr-home-dashboard-kicker">2026-12-26</span>
      <h3 class="dpr-home-dashboard-title">今日汇总</h3>
    </div>
    <strong class="dpr-home-dashboard-count">共 16 篇</strong>
  </div>
  <dl class="dpr-home-dashboard-stats">
    <div class="dpr-home-dashboard-stat"><dt>累计更新</dt><dd>1 次</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>精读</dt><dd>16</dd></div>
    <div class="dpr-home-dashboard-stat"><dt>速读</dt><dd>0</dd></div>
  </dl>
  <p class="dpr-home-dashboard-meta">最近更新：2026-12-25 18:59:10 UTC · 状态：成功</p>
  <div class="dpr-home-report-subsection is-deep">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">精读推荐</span>
      <strong class="dpr-home-report-subcount">16 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><ul class="dpr-home-dashboard-paper-list"><li><span class="dpr-home-dashboard-paper-title" title="ORIGIN-0: Embracing Action-Centric Physical AI Pretraining">ORIGIN-0: Embracing Action-Centric Physical AI Pretraining</span></li><li><span class="dpr-home-dashboard-paper-title" title="GeoPlan: Geometric Foundation Model as a Planner">GeoPlan: Geometric Foundation Model as a Planner</span></li><li><span class="dpr-home-dashboard-paper-title" title="RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents">RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents</span></li></ul></div>
  </div>
  <div class="dpr-home-report-subsection is-skim">
    <div class="dpr-home-report-subhead">
      <span class="dpr-home-report-subtitle">速读推荐</span>
      <strong class="dpr-home-report-subcount">0 篇</strong>
    </div>
    <div class="dpr-home-dashboard-body"><p class="dpr-home-dashboard-empty">今日暂无速读推荐。</p></div>
  </div>
  <div class="dpr-home-dashboard-tags"><span class="dpr-home-dashboard-tag">Embodied Robotics <strong>8</strong></span><span class="dpr-home-dashboard-tag">3D &amp; Localization <strong>6</strong></span><span class="dpr-home-dashboard-tag">Autonomous Driving <strong>6</strong></span><span class="dpr-home-dashboard-tag">World Models &amp; WAM <strong>6</strong></span><span class="dpr-home-dashboard-tag">VLA &amp; Architecture <strong>4</strong></span><span class="dpr-home-dashboard-tag">Action &amp; Real-Time <strong>3</strong></span></div>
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
<p>今日研究沿着<strong>无像素/几何原生自动驾驶与物理智能底座、免示范跨仿真器强化学习与实时世界动作系统，以及具身三维接地、循环记忆与力控执行</strong>三条主线纵深展开。在自动驾驶与基础物理模型方向，六篇工作从端到端底座范式、几何规划统一、感知蒸馏、动态重建物理保真与反事实交通交互切入：<strong>ORIGIN-0</strong> 彻底抛弃外部 VLM 与像素重建，以单阶段从零训练的无像素动作中心 JEPA（RAW）和普吕克射线 World Transformer 仅凭 1.3B 参数同时在闭环驾驶（AlpaSim 85.2、WOD-E2E 第一）与双臂操作（RoboTwin 2.0/RoboDojo 第一）反超 3B–8B 模型；<strong>GeoPlan</strong> 抓住刚性相机未来位姿即自车轨迹的物理同构，用未来占位词元将 VGGT-Ω 原生位姿头直接转化为规划器并借 600 小时无标注行车视频免教师特权自蒸馏，在 NavSafe-∞ 与 HUGSIM 闭环大幅领跑；<strong>SpecDrive</strong> 用无跳连走廊轨迹探针从冻结检测与建图专家 BEV 中选择性蒸馏规划关键特征与同路径速度兄弟特征差，仅凭 ResNet-34 刷新 NAVSIM navhard 与闭环纪录；<strong>MoDo</strong> 揭穿动态驾驶 3DGS“画质近 30 dB 却仅以真速 1–17% 移动且光度优化反伤初速”的隐蔽失真，借刚体实例与实例门控雷达多普勒损失把因果外推误差压低九成；<strong>DIWM</strong> 与 <strong>TestDrive</strong> 则分别从异构驾驶风格配对反事实推演（杜绝超物理急刹制造的虚假安全）与机动分群对数几率校准的预算化 VLA 闭环验证补齐安全评测拼图。</p>
<p>在跨仿真器强化学习、实时世界动作推理与混合神经仿真主线上，四篇工作集中攻克泛化、延迟与算力杠杆瓶颈。<strong>RUA-R1</strong> 协同设计规范化 RGB-D 三维工具接口、三策略异步离策略算法 DAGPO 与抗 20 倍时长偏斜基础设施，跨 7 套异构仿真器免专家示范训练并完整开源 27B 机器人智能体，彻底消除 LIBERO-PRO 分布外掉点、零损伤通用 VLM 能力并零样本迁移至四台真机；<strong>SwiftRTC</strong> 从理论上证出单向视频→动作注意力下的上下文导数零值定理，以查询行拆分冻结反向传播与双缓冲 CUDA Graph 跨步重叠免重训将五款 WAM 的推理期 RTC 提速 1.7–2.4 倍，并在 30 Hz 真机传送带交接中把成功率从 13.3% 推升至 86.7%；<strong>MoRA-World</strong> 开源融合四级白盒三维引导、3D 视锥重访记忆与 4 步 SGF 蒸馏的实时混合神经仿真器，经单演示 OMP 管线把五项桌面与移动真机成功率从 18% 拉高至 66% 且闭环相关性达 r=0.980；<strong>EpiC</strong> 则在通用推理后训练上发现反思标记密度差线性决定自蒸馏精度的“认知对比定律”，指出参考答案反而通过事后捷径扼杀反思，推导出免答案、免验证器的闭式对比自蒸馏目标并开源，在 14 组模型配置上全胜 OPSD。</p>
<p>在具身三维接地、流式空间理解、循环记忆与精细力控方向，六篇工作共同推动机器人从“看得见”迈向“拿得准、记得住、控得稳”。<strong>GRAM</strong> 用特征互换因果证出预测视觉目标 VLA 即使拼接双目点图也几乎完全忽略几何，通过主体-目标解耦、成对关系枚举与三维动作提议横扫 RoboCasa-Geom 全部八项空间泛化并将 IRON 真机人形高度推理成功率翻倍；<strong>Uspace</strong> 在原生多模态大模型 ViT 补丁合并前植入零初始化流式时序缓存 StreamLink，免外挂三维骨干实现近五倍提速的在线三维重建与流式空间问答并开源；<strong>VoxWAM</strong> 在纯多视角 RGB 重建的 2 cm 四维语义占据场上结合欧拉流与拉格朗日位移双重监督及 pre-RoPE 记忆防火墙，以 0.8B 参数登顶视角扰动 OOD；<strong>SteerWBC</strong> 用百万参数掩码 Transformer 与角色分级奖励实现 8 模式 7 mm 仿真与毫米级真机人形手腕追踪，仅换底层控制器就把相同 GR00T N1.7 的闭环操作拉升逾三十分；<strong>R3M-WAM</strong> 证实非去噪潜动作与未来特征预测才是驱动循环记忆的关键监督，零子任务标注将真机计数抽纸推至 98.2%；<strong>FORTE</strong> 则把接触力从虚拟目标位姿中正交解耦并配以积分导纳闭环，在真实 UR3e 上以 15/15 全胜未见重物与易碎品翻转并实现 0.4 N 级精准控力。</p>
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
