/* Personal reading tools. Daily reports and the research map remain read-only. */
(function () {
  'use strict';

  const escape = value => String(value ?? '').replace(/[&<>"']/g, c =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const localRoute = value => typeof value === 'string' && /^(?:\d{6}\/\d{2}|\d{8}-\d{8}|conference\/[^/?#]+)\/[^/?#]+$/.test(value)
    && !value.includes('..');
  const matches = (p, query) => {
    const text = [p.title, p.id, p.date, p.summary, p.mechanism, p.route, p.note, ...(p.tags || [])].join(' ').toLowerCase();
    return query.toLowerCase().trim().split(/\s+/).every(term => text.includes(term));
  };
  const dailyRows = day => (day.papers || []).filter(p => localRoute(p.route)).map(p => ({
    route: p.route, title: p.title, summary: p.evidence, tags: (p.tags || []).map(t => t.label),
    priority: p.intake_tier === 'priority_reading', rank: Number(p.priority_rank) || Infinity,
    score: Number(p.score) || 0
  })).sort((a, b) => Number(b.priority) - Number(a.priority) || a.rank - b.rank || b.score - a.score);

  function searchRows(map, candidates, saved) {
    const papers = (map?.papers || []).filter(p => localRoute(p.route))
      .map(p => ({ ...p, note: saved[p.route]?.note }));
    const seen = new Set(papers.map(p => p.id));
    for (const day of candidates?.days || []) {
      for (const p of day.items || []) {
        if (!p.id || seen.has(p.id) || !/^https?:\/\/[^\s]+$/i.test(p.url)) continue;
        papers.push({ id: p.id, url: p.url, title: p.title, summary: p.summary,
          date: day.date, tags: [p.tag, '候选'] });
        seen.add(p.id);
      }
    }
    return papers.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { dailyRows, matches, localRoute, searchRows };
    return;
  }

  const $ = selector => document.querySelector(selector);
  const key = 'folio.desk.v1';
  let current = null;
  let library;
  let refreshHome;
  let dialog;
  let sections = [];
  let markerObserver;
  const symbols = {
    save: 'M6 4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17l-6-4-6 4Z',
    notes: 'M13 5H4v15h15v-9M10 14l1-4 8-8 3 3-8 8Z',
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
    let day;
    try { day = await loadJson('docs/' + dir + '/_daily_state.json'); }
    catch { return; } // Leave the complete static report usable on legacy forks.
    if (!grid.isConnected || day.date !== date.replaceAll('-', '')) return;
    const rows = dailyRows(day);
    if (!rows.length) return;
    const count = rows.filter(p => p.priority).length;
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
    <div class="folio-filter"></div><div class="folio-list"></div><footer class="folio-stats"></footer>`;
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
    let mode = count ? 'priority' : 'all';
    const list = issue.querySelector('.folio-list');
    function refresh() {
      if (!issue.isConnected) return;
      const reads = window.DPRSidebar?.getReadState() || {};
      const saved = desk();
      const unread = rows.filter(p => !reads[p.route]);
      const groups = { priority: rows.filter(p => p.priority), all: rows, unread };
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
    refreshHome = refresh;
    refresh();
    attachUpdates(root, issue.querySelector('.folio-stats'));
    // Only expose the audit link when this edition has an actual report.
    fetch('docs/' + dir + '/discovery.md', { method: 'HEAD' }).then(res => {
      if (res.ok && issue.isConnected) issue.querySelector('.folio-stats').insertAdjacentHTML(
        'beforeend', `<a href="#/${dir}/discovery">检索记录</a>`);
    }).catch(() => {});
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
      <label>正文字号<button type="button" data-dpr-font-cycle title="点击切换字号">${window.DPRTheme.currentFontScale()}%</button></label>
      <label>深色模式<button type="button" data-dpr-theme-toggle aria-pressed="${dark}"><span class="dpr-theme-glyph" aria-hidden="true"></span></button></label>
    </div>`);
  }
  document.addEventListener('dpr-reading-settings', readingSettings);

  function shelf(kind) {
    const saved = desk();
    const searching = kind === 'find';
    const tabs = { desk: '稍后读', notes: '笔记', history: '最近阅读' };
    const controls = searching ? '' : `<div class="folio-tabs">${Object.entries(tabs).map(([key, label]) =>
      action(key, label, '', `aria-pressed="${kind === key}"`)).join('')}</div>`;
    const el = openDialog(searching ? '搜索论文' : '我的书桌', `${controls}
      <input class="folio-search" type="search" placeholder="${searching ? '标题、标签、机制或笔记关键词' : '搜索当前列表'}" aria-label="${searching ? '搜索论文' : '搜索书桌'}">
      <div class="folio-results" aria-live="polite"></div>`);
    const input = el.querySelector('input');
    const results = el.querySelector('.folio-results');
    let items = Object.entries(saved).map(([route, p]) => ({ ...p, route }))
      .filter(p => localRoute(p.route) && (kind === 'desk' ? p.saved : kind === 'notes' ? p.note : p.seen))
      .sort((a, b) => kind === 'history' ? b.seen - a.seen : b.updated - a.updated);
    if (!searching) {
      input.hidden = !items.length;
      results.insertAdjacentHTML('afterend', `<footer><span>仅保存在本机浏览器</span>
        ${kind === 'notes' && items.length ? action('export', '导出 Markdown') : ''}</footer>`);
    }
    let limit = 60;
    let warning = '';
    function show() {
      const saved = desk();
      const filtered = items.filter(p => matches(p, input.value));
      results.innerHTML = filtered.slice(0, limit).map(p => !p.route ?
        `<div class="folio-result"><a href="${escape(p.url)}" target="_blank" rel="noopener noreferrer">
          <strong>${escape(p.title)}</strong><small>候选 · 原文 ↗　${escape(p.summary)}</small>
        </a></div>` :
        `<div class="folio-result"><button data-folio="open" data-route="${escape(p.route)}">
          <strong>${escape(p.title)}</strong><small>${escape(p.note || p.summary || p.date || p.route.slice(0, 9))}</small>
        </button>${pin(p, saved)}</div>`).join('') || `<p class="folio-empty">${input.value ? '没有匹配的论文' :
          ({ desk: '点击论文旁的书签图标，添加到稍后读。', notes: '阅读时用「笔记」记录想法或摘录原文。', history: '最近打开的论文会出现在这里。', find: '暂无可检索论文。' })[kind]}</p>`;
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
    library ||= Promise.allSettled([loadJson('docs/research/map.json'), loadJson('docs/candidates/index.json')]);
    library.then(([map, candidates]) => {
      if (!results.isConnected) return;
      if (!map.value || !candidates.value) {
        library = null;
        warning = '部分索引未加载，重新打开搜索可重试。';
      }
      items = searchRows(map.value, candidates.value, saved);
      show();
    }).catch(() => {
      library = null;
      results.textContent = '论文库暂时无法加载，请重新打开搜索。';
    });
  }

  function editNote() {
    if (!current) return;
    const selected = window.getSelection();
    const quote = selected?.anchorNode && $('.dpr-page-content')?.contains(selected.anchorNode)
      ? selected.toString().trim() : '';
    const paper = current;
    const note = desk()[paper.route]?.note || '';
    const el = openDialog('阅读笔记', `<p class="folio-caption">${escape(paper.title)}</p>
      <textarea aria-label="阅读笔记内容" placeholder="记下值得复现的方法、证据或疑问…"></textarea>
      <footer><span role="status">只保存在本机浏览器</span>
      ${action('notes', '全部笔记')}</footer>`);
    const area = el.querySelector('textarea');
    area.value = note;
    const save = () => {
      el.querySelector('[role=status]').textContent = update(paper, { note: area.value })
        ? '已自动保存到本机' : '保存失败，请复制笔记';
    };
    area.oninput = save;
    if (quote) {
      area.value += (note ? '\n\n' : '') + '> ' + quote.replaceAll('\n', '\n> ') + '\n\n';
      save();
    }
    area.focus();
    area.setSelectionRange(area.value.length, area.value.length);
  }

  function exportNotes() {
    const text = Object.entries(desk()).filter(([route, row]) => localRoute(route) && row.note)
      .map(([route, row]) => `## [${row.title}](${location.href.split('#')[0]}#/${route})\n\n${row.note}`).join('\n\n---\n\n');
    if (!text) {
      dialog.querySelector('footer span').textContent = '暂无笔记可导出';
      return;
    }
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([text], { type: 'text/markdown;charset=utf-8' }));
    link.download = 'Folio-notes.md';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  }

  function renderPaper(root, paperId, meta) {
    const hero = root.querySelector('.paper-hero');
    if (!hero || !localRoute(paperId)) return;
    current = { route: paperId, title: hero.querySelector('h1')?.textContent || paperId };
    const saved = desk()[paperId];
    update(current, { seen: Date.now() });
    sections = [...root.querySelectorAll('.dpr-page-content > h2')];
    const info = root.querySelector('.paper-meta-row');
    if (info) {
      const details = document.createElement('details');
      details.className = 'folio-info';
      details.innerHTML = '<summary>论文信息与导出</summary>';
      info.before(details);
      details.append(info);
    }
    const takeaway = typeof meta?.tldr === 'string' ? meta.tldr : '';
    if (takeaway) {
      const takeawayEl = document.createElement('p');
      takeawayEl.className = 'folio-takeaway';
      takeawayEl.textContent = takeaway;
      hero.querySelector('.paper-hero-actions')?.before(takeawayEl);
    }
    const strip = document.createElement('div');
    strip.className = 'folio-strip';
    strip.innerHTML = `${sections.length ? action('sections', '目录', 'list') : ''}
      ${action('edit', '笔记', 'notes', 'title="选中正文再打开笔记，可自动摘录"')}
      ${pin(current)}
      ${action('focus', '专注', 'focus', 'aria-pressed="false"')}
      ${sections[saved?.section] && saved.section > 0 ? action('resume', '接着读', 'arrow') : ''}`;
    (info?.parentElement || hero).after(strip);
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

  // Preserve a text selection when clicking the note button.
  document.addEventListener('mousedown', e => {
    if (e.target.closest('[data-folio=edit]') && !window.getSelection()?.isCollapsed) e.preventDefault();
  });
  document.addEventListener('click', e => {
    const button = e.target.closest('[data-folio]');
    if (!button) return;
    const { folio, route, title } = button.dataset;
    if (['desk', 'history', 'notes', 'find'].includes(folio)) shelf(folio);
    if (folio === 'settings') readingSettings();
    if (folio === 'close') dialog.close();
    if (folio === 'edit') editNote();
    if (folio === 'export') exportNotes();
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
