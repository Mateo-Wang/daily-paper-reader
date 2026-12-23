/* Personal reading tools. Daily reports and the research map remain read-only. */
(function () {
  'use strict';

  const escape = value => String(value ?? '').replace(/[&<>"']/g, c =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const localRoute = value => typeof value === 'string' && /^(?:\d{6}\/\d{2}|\d{8}-\d{8}|conference\/[^/?#]+)\/[^/?#]+$/.test(value)
    && !value.includes('..');
  // The first term is also the label shown for a shared research topic.
  const concepts = [
    ['流匹配', 'flow matching'], ['扩散策略', 'diffusion policy', 'diffusion policies'],
    ['强化学习', 'reinforcement learning', 'rl'], ['模仿学习', 'imitation learning'],
    ['离线强化学习', 'offline rl', 'offline reinforcement learning'],
    ['闭环', 'closed loop'], ['开环', 'open loop'], ['自博弈', 'self play', '自对弈'],
    ['世界动作模型', 'world action model', 'world action models', 'wam', 'wams'],
    ['世界模型', 'world model', 'world models'], ['视觉语言动作', 'vision language action', 'vla', 'vlas'],
    ['视觉语言模型', 'vision language model', 'vision language models', 'vlm', 'vlms'],
    ['轨迹预测', 'trajectory prediction', 'motion forecasting'], ['路径规划', 'path planning'],
    ['视频生成', 'video generation'], ['视频预测', 'video prediction'], ['动作分块', 'action chunking'],
    ['三维重建', '3d reconstruction', '3d 重建', '3d重建'], ['高斯溅射', 'gaussian splatting', '3dgs'],
    ['灵巧操作', 'dexterous manipulation'], ['双臂', 'bimanual'], ['人形机器人', 'humanoid', 'humanoids'],
    ['不确定性', 'uncertainty'], ['反事实', 'counterfactual'], ['长时域', 'long horizon', '长程'],
    ['激光雷达', 'lidar'], ['占用预测', 'occupancy prediction'], ['遮挡', 'occlusion'],
    ['物体中心', 'object centric', '对象中心', '对象槽', '物体槽'], ['槽注意力', 'slot attention'],
    ['深度估计', 'depth estimation'], ['轨迹优化', 'trajectory optimization'],
    ['测试时训练', 'test time training', 'ttt'], ['测试时适应', 'test time adaptation'],
    ['触觉', 'tactile'], ['力反馈', 'force feedback'], ['数据蒸馏', 'data distillation'],
    ['多智能体', 'multi agent'], ['视觉导航', 'visual navigation'], ['策略蒸馏', 'policy distillation'],
    ['思维链', 'chain of thought', 'cot'], ['安全余量', 'safety margin'], ['风险预测', 'risk prediction'],
    ['nuPlan'], ['NAVSIM'], ['CARLA'], ['JEPA'], ['BEV'], ['Sim2Real', 'sim to real'],
  ];
  const aliases = [...concepts, ['自动驾驶', 'autonomous driving', 'self driving'],
    ['机器人', 'robot', 'robots', 'robotics', 'robotic'], ['具身智能', 'embodied intelligence', 'embodied ai'],
    ['仿真', 'simulation', 'simulator'], ['端到端', 'end to end', 'e2e'], ['轨迹', 'trajectory', 'trajectories'],
    ['扩散', 'diffusion'], ['规划', 'planning'], ['清华大学', '清华', 'tsinghua'],
    ['北京大学', '北大', 'peking university'], ['英伟达', 'nvidia'], ['斯坦福', 'stanford']];
  const normalize = s => String(s || '').normalize('NFKC').toLowerCase().replace(/[-‐‑–—_]+/g, ' ').replace(/\s+/g, ' ').trim();
  const synonyms = new Map();
  for (const group of aliases) {
    const words = group.map(normalize);
    for (const word of words) synonyms.set(word, words);
  }
  const wordPatterns = new Map([...synonyms.keys()].filter(t => /^[a-z0-9 ]+$/.test(t))
    .map(t => [t, new RegExp('(?:^|[^a-z0-9])' + t + '(?![a-z0-9])')]));
  const contains = (text, term) => wordPatterns.get(term)?.test(text) ?? text.includes(term);
  const index = new WeakMap();
  function fields(p) {
    if (!index.has(p)) index.set(p, [
      normalize([p.title, p.title_zh, p.id].join(' ')),
      normalize([p.authors, p.affiliations].join(' ')),
      normalize([p.summary, p.mechanism, p.date, p.route, ...(p.tags || []).filter(tag => tag !== 'World Models & WAM')].join(' ')),
      normalize((p.tags || []).join(' ')),
    ]);
    return index.get(p);
  }
  function resultDescription(p, query) {
    const q = normalize(query);
    if (q) {
      for (const term of synonyms.has(q) ? [q] : q.split(' ')) {
        const words = synonyms.get(term) || [term];
        for (const value of [p.authors, p.affiliations]) {
          const match = String(value || '').split(/[,;；]/).find(part => words.some(w => contains(normalize(part), w)));
          if (match) return match.trim() + ' · ' + (p.summary || p.date || '');
        }
      }
    }
    return p.summary || p.date || p.route?.slice(0, 9);
  }
  function searchScore(p, query) {
    const q = normalize(query);
    if (!q) return 0;
    let score = 0;
    for (const term of synonyms.has(q) ? [q] : q.split(' ')) {
      const words = synonyms.get(term);
      const hit = fields(p).findIndex((text, i) => {
        // A combined category contains both names even when a paper covers only one.
        if (i === 3 && words && (words.includes('wam') || words.includes('world model'))) return false;
        return words ? words.some(w => contains(text, w)) : text.includes(term);
      });
      if (hit < 0) return -1;
      score += 4 - hit;
    }
    return score;
  }
  const matches = (p, query) => searchScore(p, query) >= 0;

  // Match method names in the paper itself. Broad category labels alone never create links.
  const topicCache = new WeakMap();
  function topics(p) {
    if (!topicCache.has(p)) {
      const text = normalize([p.title, p.title_zh, p.mechanism, p.summary].join(' '));
      topicCache.set(p, concepts.filter(group => synonyms.get(normalize(group[0])).some(w => contains(text, w))));
    }
    return topicCache.get(p);
  }
  function related(p, papers) {
    const own = topics(p);
    if (!own.length) return [];
    const links = [];
    for (const other of papers) {
      if (other.id === p.id || other.external_only || !localRoute(other.route)) continue;
      const sameAxis = p.axes?.some(axis => other.axes?.includes(axis));
      const sameDomain = ['driving', 'robotics'].some(axis => p.axes?.includes(axis) && other.axes?.includes(axis));
      const differentDomain = !sameDomain && [p, other].every(x => x.axes?.some(a => a === 'driving' || a === 'robotics'));
      const shared = topics(other).filter(group => own.includes(group));
      if (!shared.length || (!sameAxis && shared.length < 2)) continue;
      const titleHits = shared.filter(group => [p, other].every(item =>
        synonyms.get(normalize(group[0])).some(word => contains(fields(item)[0], word))));
      if (shared.length === 1 && (!titleHits.length || !sameAxis)) continue;
      if (differentDomain && (shared.length < 3 || !titleHits.length)) continue;
      const labels = [...new Set([...titleHits, ...shared])].slice(0, 2).map(group => group[0]);
      links.push({ paper: other, reason: labels.join(' · '), weight: shared.length + titleHits.length * 2 + Number(sameAxis) + 2 * Number(sameDomain) });
    }
    return links.sort((a, b) => b.weight - a.weight || b.paper.score - a.paper.score).slice(0, 3);
  }
  function relatedHtml(p, papers) {
    const links = related(p, papers);
    return links.length ? `<aside class="folio-related" aria-label="延伸阅读"><strong>延伸阅读</strong>${links.map(({ paper, reason }) =>
      `<a href="#/${escape(paper.route)}">${escape(paper.title)}<small>共同主题 · ${escape(reason)}</small></a>`).join('')}</aside>` : '';
  }

  // Only allow a neighbouring pair of comparable papers to trade places.
  function personalized(rows, papers, records, favorites) {
    const weights = new Map();
    for (const p of papers) {
      const record = records[p.route];
      const weight = (favorites.has(p.route) || favorites.has('arxiv:' + p.id) ? 3 : 0) + (record?.saved ? 2 : 0) + (record?.visits > 1 ? 1 : 0);
      if (weight) for (const tag of p.tags || []) weights.set(tag, (weights.get(tag) || 0) + weight);
    }
    if (!weights.size) return rows;
    const affinity = p => p.tags.reduce((n, tag) => n + (weights.get(tag) || 0), 0) / Math.max(1, p.tags.length);
    const result = rows.slice();
    for (let i = 1; i < result.length; i++) {
      const a = result[i - 1], b = result[i];
      if (a.priority === b.priority && Math.abs(a.score - b.score) <= .25 && affinity(b) > affinity(a)) {
        result[i - 1] = b;
        result[i++] = a;
      }
    }
    return result;
  }

  const dailyRows = day => (day.papers || []).filter(p => localRoute(p.route)).map(p => ({
    route: p.route, title: p.title, summary: p.evidence, tags: (p.tags || []).map(t => t.label),
    priority: p.intake_tier === 'priority_reading', rank: Number(p.priority_rank) || Infinity,
    score: Number(p.score) || 0
  })).sort((a, b) => Number(b.priority) - Number(a.priority) || a.rank - b.rank || b.score - a.score);

  function searchRows(map, candidates) {
    const papers = (map?.papers || []).filter(p => localRoute(p.route) &&
      (!p.external_only || /^https:\/\/arxiv\.org\/pdf\//.test(p.pdf_url)))
      .map(p => p.external_only ? { ...p, route: '', url: p.pdf_url } : p);
    const seen = new Set(papers.map(p => p.id));
    for (const day of candidates?.days || []) {
      for (const p of day.items || []) {
        if (!p.id || seen.has(p.id) || !/^https?:\/\/[^\s]+$/i.test(p.url)) continue;
        papers.push({ id: p.id, url: p.url, title: p.title, summary: p.summary,
          authors: p.authors, affiliations: p.affiliations, date: day.date, tags: [p.tag, '候选'] });
        seen.add(p.id);
      }
    }
    return papers.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { dailyRows, matches, localRoute, searchRows, related, personalized, searchScore };
    return;
  }


  const $ = selector => document.querySelector(selector);
  const key = 'folio.desk.v1';
  let current = null;
  let library;
  let mapPromise;
  const researchMap = () => mapPromise ||= loadJson('docs/research/map.json').catch(error => {
    mapPromise = null;
    throw error;
  });
  window.FolioReading = { matches, relatedHtml, researchMap };
  const preferenceKey = 'folio.preference';
  function preferenceEnabled() {
    try { return localStorage.getItem(preferenceKey) !== 'off'; } catch { return false; }
  }
  let refreshHome;
  let lastEdition;
  let dialog;
  let sections = [];
  let markerObserver;
  const symbols = {
    save: 'M6 4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17l-6-4-6 4Z',
    book: 'M2 5q5-2 10 1 5-3 10-1v15q-5-2-10 0-5-2-10 0ZM12 6v14',
    list: 'M8 6h13M8 12h13M8 18h13M3 6h.5M3 12h.5M3 18h.5',
    arrow: 'M4 12h16m-6-6 6 6-6 6',
    close: 'M6 6l12 12M6 18 18 6',
    focus: 'M8 4H4v4m12-4h4v4M4 16v4h4m8 0h4v-4',
  };
  const icon = name => `<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="${symbols[name]}"/></svg>`;
  const action = (name, label, glyph, attrs = '') =>
    `<button type="button" data-folio="${name}" ${attrs}>${glyph ? icon(glyph) : ''}${label}</button>`;

  function desk() {
    try {
      const data = JSON.parse(localStorage.getItem(key));
      return data && typeof data === 'object' && !Array.isArray(data) ? data : {};
    } catch { return {}; }
  }
  function update(paper, changes) {
    const data = desk();
    data[paper.route] = { title: paper.title, ...data[paper.route], ...changes, updated: Date.now() };
    try { localStorage.setItem(key, JSON.stringify(data)); return true; }
    catch { return false; }
  }

  function pin(p, records = desk()) {
    const saved = !!records[p.route]?.saved;
    const title = saved ? '移出稍后读' : '加入稍后读';
    return action('pin', '', 'save', `data-route="${escape(p.route)}" data-title="${escape(p.title)}" aria-pressed="${saved}" title="${title}" aria-label="${title}"`);
  }

  async function loadJson(path) {
    const response = await fetch(path, { cache: 'no-cache' });
    if (!response.ok) throw Error(String(response.status));
    return response.json();
  }

  // A line drawing of successive ridgelines. No background downloads or animation loop.
  function landscape() {
    const contours = Array.from({ length: 42 }, (_, i) => {
      const t = i / 41;
      const coords = Array.from({ length: 121 }, (_, j) => {
        const x = j * 4;
        const ridge = (center, width) => Math.exp(-Math.pow((x - center) / width, 2));
        const y = 121 + t * 45 - (1 - t) * (70 * ridge(308, 64) + 38 * ridge(188, 52))
          - t * 56 * ridge(395, 65) - 26 * Math.sin(x / 55 + t * 5.5) * ridge(262, 192)
          - 4 * Math.sin(x / 15 + t * 8) * ridge(300, 126);
        return x + ',' + y.toFixed(1);
      });
      return `<polyline points="${coords.join(' ')}"/>`;
    });
    return `<svg class="folio-landscape" viewBox="0 0 480 180" aria-hidden="true">
      <circle cx="351" cy="59" r="43" fill="var(--lavender)"/>
      <g stroke="currentColor" stroke-width=".85" fill="none">${contours.join('')}</g>
      <path stroke="currentColor" d="M219 28h11m-5.5-5.5v11M407 42h7m-3.5-3.5v7"/></svg>`;
  }

  function nav() {
    return `<div class="folio-nav">
      <a href="#/" ${document.body.classList.contains('dpr-home-page') ? 'aria-current="page"' : ''}>
        <span class="folio-wordmark">${icon('book')}Folio</span><span class="folio-home-label">每日精选</span></a>
      <a href="#/research/README" ${location.hash.includes('/research/') ? 'aria-current="page"' : ''}>研究地图</a>
      <a href="#/candidates/README" ${location.hash.includes('/candidates/') ? 'aria-current="page"' : ''}>候选库</a>
      <a href="#/tutorial/README" ${location.hash.includes('/tutorial/') ? 'aria-current="page"' : ''}>文献综述</a>
    </div>`;
  }

  async function attachUpdates(root, stats) {
    // The personalized daily homepage may predate the current template.
    let source = root;
    try {
      const response = await fetch('docs_init/_home_notice.md', { cache: 'no-cache' });
      if (response.ok) source = new DOMParser().parseFromString(await response.text(), 'text/html');
    } catch { /* Use the embedded edition when offline. */ }
    const entries = [...source.querySelectorAll('.dpr-home-notice-entry')].slice(0, 3);
    if (!stats.isConnected || !entries.length) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = '更新公告';
    button.setAttribute('aria-haspopup', 'dialog');
    button.onclick = () => {
      const rows = entries.map(entry => {
        const text = name => escape(entry.querySelector('.dpr-home-notice-' + name)?.textContent);
        return `<section><small>${text('date')}</small><strong>${text('entry-title')}</strong>
          <p>${text('entry-summary')}</p></section>`;
      });
      openDialog('更新公告', '<div class="folio-news">' + rows.join('') + '</div>');
    };
    stats.append(button);
  }

  async function renderHome(root) {
    const grid = root.querySelector('.dpr-home-dashboard-grid');
    if (!grid || root.querySelector('.folio-issue')) return;
    const date = grid.querySelector('.dpr-home-dashboard-kicker')?.textContent.trim();
    if (!/^\d{4}-\d\d-\d\d$/.test(date)) return;
    const dir = date.slice(0, 7).replace('-', '') + '/' + date.slice(-2);
    // The navigation already links to both full collections.
    root.querySelectorAll('[data-dpr-home-candidates], [data-dpr-home-surveys]').forEach(el => el.remove());
    const weekday = new Date(date + 'T12:00:00').toLocaleDateString('zh-CN', { weekday: 'long' });
    const brief = grid.querySelector('.dpr-home-brief-card .dpr-home-dashboard-body p')?.textContent || '';
    const subject = brief.split(/[。！？]/)[0];
    const intro = subject && subject.length <= 128 ? subject + '。' : '';
    root.querySelector('.dpr-home-hero')?.remove();
    const issue = document.createElement('section');
    issue.className = 'folio-issue';
    issue.innerHTML = `<div class="folio-cover">
      ${landscape()}
      <div class="folio-date">${date.replaceAll('-', ' . ')} <i></i> ${weekday}</div>
      <h1>今日研读</h1>
    </div>
    <details class="folio-brief"><summary>今日简报</summary>
      <div class="folio-report"></div>
    </details>
    ${intro ? `<p class="folio-intro">${escape(intro)}</p>` : ''}
    <div class="folio-filter" hidden></div>
    <div class="folio-list" aria-busy="true"><p class="folio-empty" role="status">正在加载论文…</p></div>
    <footer class="folio-stats"></footer>`;
    grid.before(issue);
    // Older editions nested both reading lists in the totals card.
    // Move existing nodes, preserving the original counts and static text.
    for (const type of ['deep', 'skim']) {
      const section = grid.querySelector('.dpr-home-report-subsection.is-' + type);
      if (!section || grid.querySelector('.dpr-home-' + type + '-card')) continue;
      section.className = 'dpr-home-dashboard-card dpr-home-' + type + '-card';
      section.querySelector('.dpr-home-report-subhead')?.classList.add('dpr-home-dashboard-header');
      section.querySelector('.dpr-home-report-subtitle')?.classList.add('dpr-home-dashboard-title');
      section.querySelector('.dpr-home-report-subcount')?.classList.add('dpr-home-dashboard-count');
      grid.append(section);
    }
    issue.querySelector('.folio-report').append(grid);
    const filter = issue.querySelector('.folio-filter');
    const list = issue.querySelector('.folio-list');
    const revision = grid.querySelector('.dpr-home-dashboard-meta')?.textContent.trim();
    let rows = lastEdition?.date === date && lastEdition.revision === revision ? lastEdition.rows : [];
    let mode;
    let preferencePapers;
    function ordered(saved) {
      if (!preferenceEnabled()) return rows;
      const favorites = new Set((window.DPRFavorites?.getEntries?.() || [])
        .flatMap(p => [p.href?.replace(/^#\//, ''), p.paper_id]).filter(Boolean));
      if (!favorites.size && !Object.values(saved).some(p => p.saved || p.visits > 1)) return rows;
      if (!preferencePapers) {
        preferencePapers = [];
        researchMap().then(map => { preferencePapers = map.papers || []; refresh(); }).catch(() => {});
      }
      return personalized(rows, preferencePapers, saved, favorites);
    }
    function refresh() {
      if (!issue.isConnected) return;
      if (!rows.length) return;
      const reads = window.DPRSidebar?.getReadState() || {};
      const saved = desk();
      const all = ordered(saved);
      const unread = all.filter(p => !reads[p.route]);
      const groups = { priority: all.filter(p => p.priority), all, unread };
      mode ||= groups.priority.length ? 'priority' : 'all';
      filter.hidden = false;
      list.removeAttribute('aria-busy');
      filter.innerHTML = Object.entries({ priority: '优先精读', all: '全部', unread: '未读' }).map(([k, name]) =>
        `<button type="button" data-scope="${k}" aria-pressed="${mode === k}">${name} <small>${groups[k].length}</small></button>`).join('');
      list.innerHTML = groups[mode].map(p =>
        `<article class="folio-row">
          <div class="folio-main">
            <h3><button type="button" data-folio="open" data-route="${escape(p.route)}">${escape(p.title)}</button></h3>
            ${p.summary ? `<p>${escape(p.summary)}</p>` : ''}
          </div>
          <div class="folio-side">
            ${p.score ? `<strong title="推荐评分">${p.score.toFixed(1)}</strong>` : ''}${pin(p, saved)}
          </div></article>`).join('') || '<p class="folio-empty">这一组没有更多论文了。</p>';
    }
    filter.addEventListener('click', e => {
      const button = e.target.closest('[data-scope]');
      if (!button) return;
      mode = button.dataset.scope;
      refresh();
      filter.querySelector('[aria-pressed=true]').focus({ preventScroll: true });
    });
    // Move the static report into the new layout before the first network wait.
    // Return visits can show this edition immediately while it revalidates.
    refreshHome = refresh;
    refresh();
    attachUpdates(root, issue.querySelector('.folio-stats'));
    // Only expose the audit link when this edition has an actual report.
    fetch('docs/' + dir + '/discovery.md', { method: 'HEAD' }).then(res => {
      if (res.ok && issue.isConnected) issue.querySelector('.folio-stats').insertAdjacentHTML(
        'beforeend', `<a href="#/${dir}/discovery">检索记录</a>`);
    }).catch(() => {});

    let next;
    try {
      const day = await loadJson('docs/' + dir + '/_daily_state.json');
      if (day.date === date.replaceAll('-', '')) next = dailyRows(day);
    } catch { /* Keep the current edition or its static brief available. */ }
    if (!issue.isConnected) return;
    if (!next?.length) {
      if (!rows.length) {
        issue.querySelector('.folio-brief').open = true;
        list.removeAttribute('aria-busy');
        list.textContent = '';
      }
      return;
    }
    if (JSON.stringify(next) === JSON.stringify(rows)) return;
    rows = next;
    lastEdition = { date, revision, rows };
    refresh();
  }

  function openDialog(title, body) {
    if (!dialog) {
      dialog = document.createElement('dialog');
      dialog.className = 'folio-dialog';
      dialog.setAttribute('aria-labelledby', 'folio-dialog-title');
      dialog.addEventListener('click', e => {
        if (e.target === dialog) dialog.close();
      });
      document.body.append(dialog);
    }
    dialog.innerHTML = `<section><header><h2 id="folio-dialog-title">${title}</h2>
      ${action('close', '', 'close', 'aria-label="关闭"')}</header>${body}</section>`;
    if (!dialog.open) dialog.showModal();
    return dialog;
  }

  function readingSettings() {
    const dark = document.body.classList.contains('dpr-dark');
    openDialog('阅读设置', `<div class="folio-settings">
      <label>按本机阅读偏好微调排序<button type="button" data-folio="preference" aria-pressed="${preferenceEnabled()}">${preferenceEnabled() ? '开' : '关'}</button></label>
      <label>正文字号<button type="button" data-dpr-font-cycle title="点击切换字号">${window.DPRTheme.currentFontScale()}%</button></label>
      <label>深色模式<button type="button" data-dpr-theme-toggle aria-pressed="${dark}"><span class="dpr-theme-glyph" aria-hidden="true"></span></button></label>
    </div>`);
  }
  document.addEventListener('dpr-reading-settings', readingSettings);

  function shelf(kind) {
    const searching = kind === 'find';
    const tabs = { desk: '稍后读', history: '最近阅读' };
    const controls = searching ? '' : `<div class="folio-tabs">${Object.entries(tabs).map(([key, label]) =>
      action(key, label, '', `aria-pressed="${kind === key}"`)).join('')}</div>`;
    const el = openDialog(searching ? '搜索论文' : '我的书桌', `${controls}
      <input class="folio-search" type="search" placeholder="${searching ? '搜索中英文主题、作者、机构或论文编号' : '搜索当前列表'}" aria-label="${searching ? '搜索论文' : '搜索书桌'}">
      <div class="folio-results" aria-live="polite"></div>`);
    const input = el.querySelector('input');
    const results = el.querySelector('.folio-results');
    let items = searching ? [] : Object.entries(desk()).map(([route, p]) => ({ ...p, route }))
      .filter(p => localRoute(p.route) && (kind === 'desk' ? p.saved : p.seen))
      .sort((a, b) => kind === 'history' ? b.seen - a.seen : b.updated - a.updated);
    if (!searching) {
      input.hidden = !items.length;
      results.insertAdjacentHTML('afterend', '<footer>仅保存在本机浏览器</footer>');
    }
    let limit = 60;
    let warning = '';
    function show() {
      const saved = desk();
      const filtered = items.map(p => ({ p, score: searchScore(p, input.value) }))
        .filter(hit => hit.score >= 0).sort((a, b) => b.score - a.score).map(hit => hit.p);
      results.innerHTML = filtered.slice(0, limit).map(p => !p.route ?
        `<div class="folio-result"><a href="${escape(p.url)}" target="_blank" rel="noopener noreferrer">
          <strong>${escape(p.title)}</strong><small>${p.external_only ? '' : '候选 · '}原文 ↗　${escape(resultDescription(p, input.value))}</small>
        </a></div>` :
        `<div class="folio-result"><button data-folio="open" data-route="${escape(p.route)}">
          <strong>${escape(p.title)}</strong><small>${escape(resultDescription(p, input.value))}</small>
        </button>${pin(p, saved)}</div>`).join('') || `<p class="folio-empty">${input.value ? '没有匹配的论文' :
          ({ desk: '点击论文旁的书签图标，添加到稍后读。', history: '最近打开的论文会出现在这里。', find: '暂无可检索论文。' })[kind]}</p>`;
      if (warning) results.insertAdjacentHTML('afterbegin', '<p role="status">' + warning + '</p>');
      if (filtered.length > limit) {
        results.insertAdjacentHTML('beforeend', action('more', `显示更多 · 还有 ${filtered.length - limit} 篇`));
        results.lastElementChild.onclick = () => {
          const top = results.scrollTop;
          limit += 60;
          show();
          results.scrollTop = top;
        };
      }
    }
    input.oninput = () => { limit = 60; show(); results.scrollTop = 0; };
    input.onkeydown = e => {
      if (e.key === 'Enter' && !e.isComposing) results.querySelector('[data-folio=open], .folio-result a')?.click();
    };
    input.focus();
    if (!searching) return show();
    results.textContent = '正在读取研究地图和候选库…';
    library ||= Promise.allSettled([researchMap(), loadJson('docs/candidates/index.json')]);
    library.then(([map, candidates]) => {
      if (!results.isConnected) return;
      if (!map.value || !candidates.value) {
        library = null;
        warning = '部分索引未加载，重新打开搜索可重试。';
      }
      items = searchRows(map.value, candidates.value);
      show();
    }).catch(() => {
      library = null;
      results.textContent = '论文库暂时无法加载，请重新打开搜索。';
    });
  }

  function linkPages(content, pdf) {
    // Link page references in the analysis only. Leave equations, existing links and code intact.
    const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (/\bp{1,2}\.\s*\d/i.test(node.data) && !node.parentElement.closest('a, code, pre, .katex, math, button')) nodes.push(node);
    }
    for (const node of nodes) {
      const fragment = document.createDocumentFragment();
      let start = 0;
      for (const hit of node.data.matchAll(/\bp{1,2}\.\s*(\d{1,3})(?:\s*[–—-]\s*\d+)?\b/gi)) {
        if (!Number(hit[1])) continue;
        const link = document.createElement('a');
        link.href = pdf + '#page=' + hit[1];
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.textContent = hit[0];
        link.title = '查看原文第 ' + hit[1] + ' 页';
        fragment.append(node.data.slice(start, hit.index), link);
        start = hit.index + hit[0].length;
      }
      if (start) {
        fragment.append(node.data.slice(start));
        node.replaceWith(fragment);
      }
    }
  }

  async function enrichPaper(content, active, meta) {
    if (!content) return;
    const pdf = String(meta?.pdf || meta?.pdf_url || '').split('#')[0];
    const hasPdf = /^https?:\/\/[^\s]+$/i.test(pdf);
    if (hasPdf) linkPages(content, pdf);
    const map = await researchMap().catch(() => null);
    if (!map || !content.isConnected || active !== current) return;
    const paper = map.papers.find(p => p.route === active.route);
    if (!paper) return;
    content.insertAdjacentHTML('afterend', relatedHtml(paper, map.papers));
  }

  function renderPaper(root, paperId, meta) {
    const hero = root.querySelector('.paper-hero');
    if (!hero || !localRoute(paperId)) return;
    current = { route: paperId, title: hero.querySelector('h1')?.textContent || paperId };
    const saved = desk()[paperId];
    const now = Date.now();
    const visits = saved?.visits || (saved?.seen ? 1 : 0);
    update(current, { seen: now, visits: visits + Number(!saved?.seen || now - saved.seen >= 30 * 60000) });
    sections = [...root.querySelectorAll('.dpr-page-content > h2')];
    const takeaway = typeof meta?.tldr === 'string' ? meta.tldr : '';
    if (takeaway) {
      const takeawayEl = document.createElement('p');
      takeawayEl.className = 'folio-takeaway';
      takeawayEl.textContent = takeaway;
      hero.querySelector('.folio-paper-tools')?.before(takeawayEl);
    }
    const strip = document.createElement('div');
    strip.className = 'folio-strip';
    strip.innerHTML = `${sections.length ? action('sections', '目录', 'list') : ''}
      ${action('focus', '专注', 'focus', 'aria-pressed="false"')}
      ${pin(current)}
      ${sections[saved?.section] && saved.section > 0 ? action('resume', '接着读', 'arrow') : ''}`;
    hero.after(strip);
    enrichPaper(root.querySelector('.dpr-page-content'), current, meta);
    if ('IntersectionObserver' in window && sections.length) {
      markerObserver = new IntersectionObserver(entries => {
        for (const entry of entries) {
          const index = sections.indexOf(entry.target);
          if (index > 0 && entry.isIntersecting && current && entry.target.isConnected) {
            update(current, { section: index });
          }
        }
      }, { rootMargin: '-54px 0px -' + Math.round(innerHeight * .65) + 'px' });
      sections.forEach(h => markerObserver.observe(h));
    }
    strip.querySelector('[data-folio=resume]')?.addEventListener('click', () => jump(saved.section));
  }

  function jump(index) {
    dialog?.close();
    sections[index]?.scrollIntoView({ block: 'start',
      behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  }

  function changeFocus(on) {
    document.body.classList.toggle('folio-focus', on);
    const btn = $('[data-folio=focus]');
    if (btn) {
      btn.setAttribute('aria-pressed', String(on));
      btn.lastChild.textContent = on ? '退出' : '专注';
    }
  }

  document.addEventListener('click', e => {
    const button = e.target.closest('[data-folio]');
    if (!button) return;
    const { folio, route, title } = button.dataset;
    if (['desk', 'history', 'find'].includes(folio)) shelf(folio);
    if (folio === 'preference') {
      const on = !preferenceEnabled();
      try { localStorage.setItem(preferenceKey, on ? 'on' : 'off'); }
      catch { button.textContent = '无法保存'; return; }
      button.setAttribute('aria-pressed', String(on));
      button.textContent = on ? '开' : '关';
      refreshHome?.();
    }
    if (folio === 'settings') readingSettings();
    if (folio === 'close') dialog.close();
    if (folio === 'focus') changeFocus(!document.body.classList.contains('folio-focus'));
    if (folio === 'open' && localRoute(route)) {
      dialog?.close();
      window.DPRSidebar.openPaper('#/' + route);
    }
    if (folio === 'sections') {
      openDialog('本篇目录', `<div class="folio-results">${sections.map((h, i) =>
        action('jump', escape(h.textContent), '', `data-index="${i}"`)).join('')}</div>`);
    }
    if (folio === 'jump') jump(Number(button.dataset.index));
    if (folio === 'pin' && localRoute(route)) {
      const added = !desk()[route]?.saved;
      if (!update({ route, title }, { saved: added })) {
        button.textContent = '无法保存';
        return;
      }
      document.querySelectorAll('[data-folio=pin]').forEach(btn => {
        if (btn.dataset.route === route) {
          btn.setAttribute('aria-pressed', String(added));
          btn.title = added ? '移出稍后读' : '加入稍后读';
          btn.setAttribute('aria-label', btn.title);
        }
      });
      if (!added && dialog?.open && dialog.querySelector('[data-folio=desk][aria-pressed=true]')) {
        button.closest('.folio-result')?.remove();
        if (!dialog.querySelector('.folio-result')) shelf('desk');
      }
    }
  });

  document.addEventListener('keydown', e => {
    if (e.isComposing || e.defaultPrevented) return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      shelf('find');
    }
    if (e.key === 'Escape' && !dialog?.open) changeFocus(false);
  });
  document.addEventListener('dpr-favorites-changed', () => refreshHome?.());
  document.addEventListener('dpr-paper-read-state-changed', () => refreshHome?.());
  document.addEventListener('dpr-route-rendered', e => {
    const root = $('.markdown-section');
    if (!root || !e.detail) return;
    markerObserver?.disconnect();
    current = null;
    sections = [];
    refreshHome = null;
    dialog?.close();
    changeFocus(false);
    root.querySelector('.folio-nav')?.remove();
    root.insertAdjacentHTML('afterbegin', nav());
    const { isHomePage, isPaperPage, paperId, meta } = e.detail;
    if (isHomePage) renderHome(root);
    if (isPaperPage) renderPaper(root, paperId, meta);
  });
})();
