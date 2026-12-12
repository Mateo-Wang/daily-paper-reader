/**
 * DPR Interactive Research Landscape Map (`#/research/README`)
 *
 * Transforms the legacy 1,000-line raw markdown bullet wall into an Apple × X
 * visual 9-axis Bento overview + focused axis reading workspace with instant
 * search, sort (latest / top-rated), high-score filter, concise Chinese
 * one-line takeaways, and collapsible transferable-mechanism cards.
 */
(function (root, factory) {
  var api = factory(root || {});
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) {
    root.DPRResearchMap = api;
    api.autoInit(root);
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function (win) {
  'use strict';

  var DATA_PATH = 'docs/research/map.json';
  var PAGE_STEP = 20;

  var state = {
    data: null,
    loaded: false,
    loading: false,
    error: '',
    activeAxis: 'driving',
    query: '',
    sortBy: 'latest', // 'latest' | 'score'
    highOnly: false,
    visibleCount: PAGE_STEP,
  };

  function text(val) {
    return String(val == null ? '' : val);
  }

  function clean(val) {
    return text(val).trim();
  }

  function escapeHtml(val) {
    return text(val).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  function normalizePayload(raw) {
    var src = raw && typeof raw === 'object' ? raw : {};
    var axes = Array.isArray(src.axes) ? src.axes : [];
    var papers = Array.isArray(src.papers) ? src.papers : [];
    return {
      updated_at: clean(src.updated_at),
      latest_date: clean(src.latest_date),
      total_papers: Number(src.total_papers) || papers.length,
      axes: axes.map(function (a) {
        return {
          id: clean(a.id),
          title: clean(a.title || a.id),
          subtitle: clean(a.subtitle),
          color: clean(a.color || '#0284c7'),
          count: Number(a.count) || 0,
          highlights: Array.isArray(a.highlights) ? a.highlights : [],
        };
      }),
      papers: papers.map(function (p) {
        return {
          id: clean(p.id),
          route: clean(p.route),
          href: clean(p.href),
          date: clean(p.date),
          title: clean(p.title),
          summary: clean(p.summary),
          mechanism: clean(p.mechanism),
          score: typeof p.score === 'number' ? p.score : (p.score ? Number(p.score) : null),
          tags: Array.isArray(p.tags) ? p.tags : [],
          axes: Array.isArray(p.axes) ? p.axes : [],
          pdf_url: clean(p.pdf_url),
        };
      }),
    };
  }

  function filterAxisPapers(data, opts) {
    var axisId = clean((opts && opts.activeAxis) || 'driving');
    var query = clean(opts && opts.query).toLowerCase();
    var sortBy = (opts && opts.sortBy) === 'score' ? 'score' : 'latest';
    var highOnly = !!(opts && opts.highOnly);

    var list = (data.papers || []).filter(function (p) {
      if (axisId && axisId !== 'all' && p.axes.indexOf(axisId) === -1) return false;
      if (highOnly && !(typeof p.score === 'number' && p.score >= 8.5)) return false;
      if (!query) return true;
      var hay = (
        p.title + ' ' + p.summary + ' ' + p.mechanism + ' ' + p.id + ' ' + p.tags.join(' ')
      ).toLowerCase();
      return hay.indexOf(query) !== -1;
    });

    list.sort(function (a, b) {
      if (sortBy === 'score') {
        var sd = (b.score || 0) - (a.score || 0);
        if (Math.abs(sd) > 1e-6) return sd;
        return b.date.localeCompare(a.date);
      }
      var dd = b.date.localeCompare(a.date);
      if (dd !== 0) return dd;
      return (b.score || 0) - (a.score || 0);
    });

    return list;
  }

  function renderMapHtml(data, opts) {
    var safe = normalizePayload(data);
    var activeAxis = clean((opts && opts.activeAxis) || (safe.axes[0] && safe.axes[0].id) || 'driving');
    var axisObj = safe.axes.find(function (a) { return a.id === activeAxis; }) || safe.axes[0] || null;
    if (axisObj) activeAxis = axisObj.id;

    var query = clean(opts && opts.query);
    var sortBy = (opts && opts.sortBy) === 'score' ? 'score' : 'latest';
    var highOnly = !!(opts && opts.highOnly);
    var visibleCount = Number((opts && opts.visibleCount) || PAGE_STEP);

    var maxAxisCount = Math.max.apply(null, [1].concat(safe.axes.map(function (a) { return a.count; })));
    var filtered = filterAxisPapers(safe, {
      activeAxis: activeAxis,
      query: query,
      sortBy: sortBy,
      highOnly: highOnly,
    });
    var shown = filtered.slice(0, visibleCount);
    var remaining = Math.max(0, filtered.length - shown.length);

    var cardsHtml = safe.axes.map(function (axis) {
      var active = axis.id === activeAxis ? ' is-active' : '';
      var pct = Math.max(8, Math.round((axis.count / maxAxisCount) * 100));
      var chips = (axis.highlights || []).slice(0, 2).map(function (h) {
        return '<span class="dpr-rmap-axis-chip">' + escapeHtml(h.title) + '</span>';
      }).join('');
      return [
        '<button type="button" class="dpr-rmap-axis-card' + active + '" data-rmap-axis="' + escapeHtml(axis.id) + '" style="--rmap-accent:' + escapeHtml(axis.color) + '" aria-pressed="' + (active ? 'true' : 'false') + '">',
        '  <div class="dpr-rmap-axis-top">',
        '    <span class="dpr-rmap-axis-name">' + escapeHtml(axis.title) + '</span>',
        '    <span class="dpr-rmap-axis-count">' + axis.count + ' 篇</span>',
        '  </div>',
        '  <p class="dpr-rmap-axis-desc">' + escapeHtml(axis.subtitle) + '</p>',
        '  <div class="dpr-rmap-axis-bar"><span style="width:' + pct + '%"></span></div>',
        chips ? '  <div class="dpr-rmap-axis-chips">' + chips + '</div>' : '',
        '</button>',
      ].join('');
    }).join('');

    var papersHtml = !shown.length
      ? '<div class="dpr-rmap-empty">当前筛选条件下暂无匹配论文，试试清空搜索词或关闭“精选 ≥8.5”。</div>'
      : '<ul class="dpr-rmap-paper-list">' + shown.map(function (p) {
          var scoreHtml = typeof p.score === 'number'
            ? '<span class="dpr-rmap-score' + (p.score >= 8.5 ? ' is-high' : '') + '">' + p.score.toFixed(2).replace(/\.00$/, '') + ' ★</span>'
            : '';
          var pdfHtml = p.pdf_url
            ? '<a class="dpr-rmap-pdf-btn" href="' + escapeHtml(p.pdf_url) + '" target="_blank" rel="noopener noreferrer">PDF <span aria-hidden="true">↗</span></a>'
            : '';
          var mechHtml = p.mechanism
            ? '<details class="dpr-rmap-mech"><summary>查看可复用核心机制</summary><p>' + escapeHtml(p.mechanism) + '</p></details>'
            : '';
          var tagsHtml = (p.tags || []).slice(0, 3).map(function (t) {
            return '<span class="dpr-rmap-tag">' + escapeHtml(t) + '</span>';
          }).join('');
          return [
            '<li class="dpr-rmap-paper">',
            '  <div class="dpr-rmap-paper-head">',
            '    <a class="dpr-rmap-paper-title" href="' + escapeHtml(p.href) + '">' + escapeHtml(p.title) + '</a>',
            '    <div class="dpr-rmap-paper-actions">',
            scoreHtml,
            pdfHtml,
            '    </div>',
            '  </div>',
            p.summary ? '  <p class="dpr-rmap-paper-summary">' + escapeHtml(p.summary) + '</p>' : '',
            '  <div class="dpr-rmap-paper-meta">',
            p.date ? '    <span class="dpr-rmap-date">' + escapeHtml(p.date) + '</span>' : '',
            tagsHtml,
            '  </div>',
            mechHtml,
            '</li>',
          ].join('');
        }).join('') + '</ul>';

    var moreBtnHtml = remaining > 0
      ? '<div class="dpr-rmap-more-wrap"><button type="button" class="dpr-rmap-more-btn" data-rmap-more>加载更多（还有 ' + remaining + ' 篇）</button></div>'
      : '';

    return [
      '<header class="dpr-rmap-hero">',
      '  <div class="dpr-rmap-hero-top">',
      '    <a class="dpr-cand-back-btn" href="#/"><span aria-hidden="true">←</span> 返回首页</a>',
      '    <span class="dpr-cand-stat-pill">共 ' + safe.total_papers + ' 篇精读 · 9 条研究轴' + (safe.latest_date ? ' · 更新至 ' + escapeHtml(safe.latest_date) : '') + '</span>',
      '  </div>',
      '  <p class="dpr-home-candidates-eyebrow">RESEARCH LANDSCAPE · 9 AXES</p>',
      '  <h1 class="dpr-cand-title">研究脉络地图</h1>',
      '  <p class="dpr-cand-subtitle">按 9 条核心技术主线横向串联全部已精读论文：先在下方矩阵一眼看清各方向积累与代表作，点击任意研究轴即可聚焦检索与展开可复用机制。</p>',
      '</header>',
      '<section class="dpr-rmap-grid" aria-label="九条研究轴总览">' + cardsHtml + '</section>',
      '<section class="dpr-rmap-workspace" data-rmap-workspace style="--rmap-accent:' + escapeHtml(axisObj ? axisObj.color : '#0284c7') + '">',
      '  <div class="dpr-rmap-workspace-head">',
      '    <div>',
      '      <p class="dpr-rmap-workspace-kicker">当前聚焦研究轴</p>',
      '      <h2 class="dpr-rmap-workspace-title">' + escapeHtml(axisObj ? axisObj.title : '全部论文') + ' <span class="dpr-rmap-workspace-count">' + filtered.length + ' 篇</span></h2>',
      axisObj && axisObj.subtitle ? '      <p class="dpr-rmap-workspace-desc">' + escapeHtml(axisObj.subtitle) + '</p>' : '',
      '    </div>',
      '  </div>',
      '  <div class="dpr-rmap-toolbar">',
      '    <div class="dpr-cand-search-wrap dpr-rmap-search-box">',
      '      <input type="search" class="dpr-cand-search" data-rmap-search value="' + escapeHtml(query) + '" placeholder="在当前研究轴搜索标题、一句话导读或可复用机制…" aria-label="搜索当前研究轴论文">',
      query ? '      <button type="button" class="dpr-cand-search-clear" data-rmap-clear aria-label="清空搜索">×</button>' : '',
      '    </div>',
      '    <div class="dpr-rmap-toolbar-pills">',
      '      <button type="button" class="dpr-cand-pill' + (sortBy === 'latest' ? ' is-active' : '') + '" data-rmap-sort="latest">按最新日期</button>',
      '      <button type="button" class="dpr-cand-pill' + (sortBy === 'score' ? ' is-active' : '') + '" data-rmap-sort="score">按高分代表作</button>',
      '      <button type="button" class="dpr-cand-pill dpr-cand-pill-subtle' + (highOnly ? ' is-active' : '') + '" data-rmap-high="toggle">精选 ≥8.5 ★</button>',
      '    </div>',
      '  </div>',
      papersHtml,
      moreBtnHtml,
      '</section>',
    ].join('');
  }

  function fetchMap(force) {
    if (state.loaded && !force && state.data) return Promise.resolve(state.data);
    if (state.loading) return state.loading;
    if (!win || typeof win.fetch !== 'function') return Promise.resolve(normalizePayload(null));
    state.error = '';
    state.loading = win
      .fetch(DATA_PATH + '?dpr=' + Date.now(), { cache: 'no-store' })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        state.data = normalizePayload(json);
        state.loaded = true;
        state.loading = false;
        return state.data;
      })
      .catch(function (err) {
        state.error = clean(err && err.message) || '加载失败';
        state.loading = false;
        return null;
      });
    return state.loading;
  }

  function render() {
    if (!win || !win.document) return;
    var el = win.document.querySelector('[data-dpr-research-map]');
    if (!el) return;
    if (!state.loaded && state.loading) {
      el.innerHTML = '<div class="dpr-rmap-loading"><p>正在加载研究脉络地图…</p></div>';
      return;
    }
    if (state.error && !state.data) {
      el.innerHTML = '<div class="dpr-rmap-empty">加载研究脉络地图失败（' + escapeHtml(state.error) + '），请刷新重试。</div>';
      return;
    }
    el.innerHTML = renderMapHtml(state.data, state);
    bindEvents(el);
  }

  function bindEvents(el) {
    if (!el || el.dataset.rmapBound === '1') return;
    el.dataset.rmapBound = '1';

    el.addEventListener('click', function (e) {
      var axisBtn = e.target.closest('[data-rmap-axis]');
      if (axisBtn) {
        var nextAxis = clean(axisBtn.getAttribute('data-rmap-axis'));
        if (nextAxis && nextAxis !== state.activeAxis) {
          state.activeAxis = nextAxis;
          state.visibleCount = PAGE_STEP;
          render();
          if (win.innerWidth < 900) {
            var ws = el.querySelector('[data-rmap-workspace]');
            if (ws && typeof ws.scrollIntoView === 'function') {
              ws.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
          }
        }
        return;
      }
      var sortBtn = e.target.closest('[data-rmap-sort]');
      if (sortBtn) {
        state.sortBy = clean(sortBtn.getAttribute('data-rmap-sort')) === 'score' ? 'score' : 'latest';
        state.visibleCount = PAGE_STEP;
        render();
        return;
      }
      var highBtn = e.target.closest('[data-rmap-high]');
      if (highBtn) {
        state.highOnly = !state.highOnly;
        state.visibleCount = PAGE_STEP;
        render();
        return;
      }
      var moreBtn = e.target.closest('[data-rmap-more]');
      if (moreBtn) {
        state.visibleCount += PAGE_STEP;
        render();
        return;
      }
      var clearBtn = e.target.closest('[data-rmap-clear]');
      if (clearBtn) {
        state.query = '';
        state.visibleCount = PAGE_STEP;
        render();
        var inp = el.querySelector('[data-rmap-search]');
        if (inp) inp.focus();
      }
    });

    el.addEventListener('input', function (e) {
      var inp = e.target.closest('[data-rmap-search]');
      if (!inp) return;
      var pos = inp.selectionStart;
      state.query = text(inp.value);
      state.visibleCount = PAGE_STEP;
      render();
      var nextInp = el.querySelector('[data-rmap-search]');
      if (nextInp) {
        nextInp.focus();
        try { nextInp.setSelectionRange(pos, pos); } catch (_) {}
      }
    });
  }

  function hydrateIfNeeded(force) {
    if (!win || !win.document) return;
    if (!win.document.querySelector('[data-dpr-research-map]')) return;
    if (!state.loaded || force) {
      render();
      fetchMap(!!force).then(function () { render(); });
    } else {
      render();
    }
  }

  function autoInit(targetWin) {
    if (!targetWin || !targetWin.document || targetWin.__dprResearchMapInit) return;
    targetWin.__dprResearchMapInit = true;

    targetWin.$docsify = targetWin.$docsify || {};
    var plugins = targetWin.$docsify.plugins || [];
    plugins.push(function (hook) {
      hook.doneEach(function () {
        hydrateIfNeeded(false);
      });
    });
    targetWin.$docsify.plugins = plugins;

    targetWin.addEventListener('hashchange', function () {
      targetWin.setTimeout(function () { hydrateIfNeeded(false); }, 40);
    });

    if (targetWin.document.readyState === 'loading') {
      targetWin.document.addEventListener('DOMContentLoaded', function () { hydrateIfNeeded(false); });
    } else {
      hydrateIfNeeded(false);
    }

    if (typeof targetWin.MutationObserver === 'function' && targetWin.document.body) {
      var obs = new targetWin.MutationObserver(function () {
        var el = targetWin.document.querySelector('[data-dpr-research-map]');
        if (el && !el.querySelector('.dpr-rmap-hero')) {
          hydrateIfNeeded(false);
        }
      });
      obs.observe(targetWin.document.body, { childList: true, subtree: true });
    }
  }

  return {
    DATA_PATH: DATA_PATH,
    normalizePayload: normalizePayload,
    filterAxisPapers: filterAxisPapers,
    renderMapHtml: renderMapHtml,
    hydrateIfNeeded: hydrateIfNeeded,
    autoInit: autoInit,
  };
});
