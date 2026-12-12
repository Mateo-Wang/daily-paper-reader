/**
 * DPR High-Quality Candidates Watchlist UI
 *
 * - Hydrates the homepage entry card (`[data-dpr-home-candidates]`) with live
 *   counts, latest-date preview items, and a direct CTA to `#/candidates/README`.
 * - Hydrates the dedicated watchlist page (`[data-dpr-candidates-page]`) with
 *   instant search, date pills, domain-tag pills, collapsible date groups, and
 *   direct external links to original PDFs/papers.
 * - Completely isolated from `docs/_sidebar.md` so candidates never clutter the
 *   main curated reading list.
 */
(function (root, factory) {
  var api = factory(root || {});
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) {
    root.DPRCandidatesWatchlist = api;
    api.autoInit(root);
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function (win) {
  'use strict';

  var DATA_PATH = 'docs/candidates/index.json';
  var state = {
    data: null,
    loaded: false,
    loading: false,
    error: '',
    query: '',
    selectedDate: 'all',
    selectedTag: 'all',
    collapsedDays: {},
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
    var payload = raw && typeof raw === 'object' ? raw : {};
    var days = Array.isArray(payload.days) ? payload.days : [];
    var cleanDays = [];
    var total = 0;
    days.forEach(function (group) {
      if (!group || !group.date) return;
      var items = Array.isArray(group.items) ? group.items.filter(function (it) {
        return it && clean(it.title) && clean(it.url);
      }) : [];
      if (!items.length) return;
      cleanDays.push({
        date: clean(group.date),
        items: items.map(function (it) {
          return {
            id: clean(it.id),
            title: clean(it.title),
            summary: clean(it.summary),
            url: clean(it.url),
            tag: clean(it.tag),
            source: clean(it.source || 'arxiv'),
          };
        }),
      });
      total += items.length;
    });
    return {
      updated_at: clean(payload.updated_at),
      total_count: total,
      day_count: cleanDays.length,
      days: cleanDays,
    };
  }

  function collectTags(data) {
    var counts = {};
    (data.days || []).forEach(function (group) {
      (group.items || []).forEach(function (item) {
        if (!item.tag) return;
        counts[item.tag] = (counts[item.tag] || 0) + 1;
      });
    });
    return Object.keys(counts)
      .sort(function (a, b) { return counts[b] - counts[a] || a.localeCompare(b); })
      .map(function (tag) { return { tag: tag, count: counts[tag] }; });
  }

  function filterDays(data, opts) {
    var query = clean(opts && opts.query).toLowerCase();
    var selectedDate = clean((opts && opts.selectedDate) || 'all');
    var selectedTag = clean((opts && opts.selectedTag) || 'all');
    var matchedDays = [];
    var matchedTotal = 0;

    (data.days || []).forEach(function (group) {
      if (selectedDate !== 'all' && group.date !== selectedDate) return;
      var items = (group.items || []).filter(function (item) {
        if (selectedTag !== 'all' && item.tag !== selectedTag) return false;
        if (!query) return true;
        var hay = (item.title + ' ' + item.summary + ' ' + item.id + ' ' + item.tag).toLowerCase();
        return hay.indexOf(query) !== -1;
      });
      if (!items.length) return;
      matchedDays.push({ date: group.date, items: items });
      matchedTotal += items.length;
    });

    return { days: matchedDays, total: matchedTotal };
  }

  function renderHomeCardHtml(data, opts) {
    var error = opts && opts.error;
    var loading = opts && opts.loading;
    if (loading && !data) {
      return [
        '<div class="dpr-home-panel-header">',
        '  <div>',
        '    <p class="dpr-home-candidates-eyebrow">HIGH-QUALITY CANDIDATES</p>',
        '    <h3 class="dpr-home-candidates-title">高质量候选</h3>',
        '    <p class="dpr-home-candidates-range">正在加载高质量候选论文…</p>',
        '  </div>',
        '  <a class="dpr-home-candidates-cta" href="#/candidates/README">查看全部候选 <span aria-hidden="true">→</span></a>',
        '</div>',
      ].join('');
    }
    if (error && !data) {
      return [
        '<div class="dpr-home-panel-header">',
        '  <div>',
        '    <p class="dpr-home-candidates-eyebrow">HIGH-QUALITY CANDIDATES</p>',
        '    <h3 class="dpr-home-candidates-title">高质量候选</h3>',
        '    <p class="dpr-home-candidates-range">候选数据加载失败，请点击右侧进入页面重试。</p>',
        '  </div>',
        '  <a class="dpr-home-candidates-cta" href="#/candidates/README">进入候选库 <span aria-hidden="true">→</span></a>',
        '</div>',
      ].join('');
    }

    var safeData = normalizePayload(data);
    var latestDay = safeData.days[0] || null;
    var latestLabel = latestDay ? latestDay.date : '暂无';
    var rangeText = safeData.total_count
      ? '累计收录 ' + safeData.total_count + ' 篇 · 覆盖 ' + safeData.day_count + ' 个日期 · 最近更新 ' + latestLabel + '（仅首页入口，不占用左侧精读列表）'
      : '暂无候选论文，每日调研后会自动沉淀高潜力未入库论文。';

    var previewHtml = '';
    if (latestDay && latestDay.items.length) {
      var previewItems = latestDay.items.slice(0, 3);
      previewHtml = [
        '<div class="dpr-home-candidates-preview">',
        '  <div class="dpr-home-candidates-preview-label">最新候选预览 · ' + escapeHtml(latestDay.date) + '（当日共 ' + latestDay.items.length + ' 篇）</div>',
        '  <ul class="dpr-home-candidates-preview-list">',
        previewItems.map(function (item) {
          return [
            '    <li class="dpr-home-candidates-preview-item">',
            '      <a class="dpr-home-candidates-preview-link" href="' + escapeHtml(item.url) + '" target="_blank" rel="noopener noreferrer">',
            '        <div class="dpr-home-candidates-preview-top">',
            '          <span class="dpr-home-candidates-preview-title">' + escapeHtml(item.title) + '</span>',
            item.tag ? '          <span class="dpr-cand-tag">' + escapeHtml(item.tag) + '</span>' : '',
            '        </div>',
            item.summary ? '        <p class="dpr-home-candidates-preview-summary">' + escapeHtml(item.summary) + '</p>' : '',
            '      </a>',
            '    </li>',
          ].join('');
        }).join(''),
        '  </ul>',
        '</div>',
      ].join('');
    }

    return [
      '<div class="dpr-home-panel-header">',
      '  <div>',
      '    <p class="dpr-home-candidates-eyebrow">HIGH-QUALITY CANDIDATES</p>',
      '    <h3 class="dpr-home-candidates-title">高质量候选</h3>',
      '    <p class="dpr-home-candidates-range">' + escapeHtml(rangeText) + '</p>',
      '  </div>',
      '  <a class="dpr-home-candidates-cta" href="#/candidates/README">查看全部 ' + safeData.total_count + ' 篇 <span aria-hidden="true">→</span></a>',
      '</div>',
      previewHtml,
    ].join('');
  }

  function renderPageHtml(data, opts) {
    var safeData = normalizePayload(data);
    var query = clean(opts && opts.query);
    var selectedDate = clean((opts && opts.selectedDate) || 'all');
    var selectedTag = clean((opts && opts.selectedTag) || 'all');
    var collapsedDays = (opts && opts.collapsedDays) || {};
    var filtered = filterDays(safeData, {
      query: query,
      selectedDate: selectedDate,
      selectedTag: selectedTag,
    });
    var tags = collectTags(safeData);

    var datePills = [
      '<button type="button" class="dpr-cand-pill' + (selectedDate === 'all' ? ' is-active' : '') + '" data-cand-date="all">全部日期 (' + safeData.total_count + ')</button>',
    ].concat(safeData.days.map(function (group) {
      var active = selectedDate === group.date ? ' is-active' : '';
      return '<button type="button" class="dpr-cand-pill' + active + '" data-cand-date="' + escapeHtml(group.date) + '">' + escapeHtml(group.date) + ' (' + group.items.length + ')</button>';
    })).join('');

    var tagPills = tags.length
      ? [
          '<button type="button" class="dpr-cand-pill dpr-cand-pill-subtle' + (selectedTag === 'all' ? ' is-active' : '') + '" data-cand-tag="all">全部方向</button>',
        ].concat(tags.map(function (entry) {
          var active = selectedTag === entry.tag ? ' is-active' : '';
          return '<button type="button" class="dpr-cand-pill dpr-cand-pill-subtle' + active + '" data-cand-tag="' + escapeHtml(entry.tag) + '">' + escapeHtml(entry.tag) + ' (' + entry.count + ')</button>';
        })).join('')
      : '';

    var bodyHtml = '';
    if (!safeData.total_count) {
      bodyHtml = '<div class="dpr-cand-empty">暂时还没有高质量候选论文，下次每日调研运行后会自动收录。</div>';
    } else if (!filtered.total) {
      bodyHtml = '<div class="dpr-cand-empty">没有匹配当前筛选条件的候选论文，试试清空关键词或切换日期/方向。</div>';
    } else {
      bodyHtml = filtered.days.map(function (group) {
        var collapsed = !!collapsedDays[group.date];
        var itemsHtml = collapsed ? '' : [
          '<ul class="dpr-cand-list">',
          group.items.map(function (item) {
            return [
              '  <li class="dpr-cand-item">',
              '    <div class="dpr-cand-item-head">',
              '      <a class="dpr-cand-item-title" href="' + escapeHtml(item.url) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(item.title) + '</a>',
              '      <a class="dpr-cand-open-btn" href="' + escapeHtml(item.url) + '" target="_blank" rel="noopener noreferrer" aria-label="打开原论文">原文 <span aria-hidden="true">↗</span></a>',
              '    </div>',
              item.summary ? '    <p class="dpr-cand-summary">' + escapeHtml(item.summary) + '</p>' : '',
              '    <div class="dpr-cand-meta">',
              item.id ? '      <span class="dpr-cand-id">' + escapeHtml(item.id) + '</span>' : '',
              item.tag ? '      <span class="dpr-cand-tag">' + escapeHtml(item.tag) + '</span>' : '',
              '    </div>',
              '  </li>',
            ].join('');
          }).join(''),
          '</ul>',
        ].join('');

        return [
          '<section class="dpr-cand-day' + (collapsed ? ' is-collapsed' : '') + '" data-cand-day-section="' + escapeHtml(group.date) + '">',
          '  <button type="button" class="dpr-cand-day-head" data-cand-toggle-day="' + escapeHtml(group.date) + '" aria-expanded="' + (collapsed ? 'false' : 'true') + '">',
          '    <span class="dpr-cand-day-title">' + escapeHtml(group.date) + '</span>',
          '    <span class="dpr-cand-day-right">',
          '      <span class="dpr-cand-day-count">' + group.items.length + ' 篇</span>',
          '      <span class="dpr-cand-day-chevron" aria-hidden="true">' + (collapsed ? '▸' : '▾') + '</span>',
          '    </span>',
          '  </button>',
          itemsHtml,
          '</section>',
        ].join('');
      }).join('');
    }

    return [
      '<header class="dpr-cand-hero">',
      '  <div class="dpr-cand-hero-top">',
      '    <a class="dpr-cand-back-btn" href="#/"><span aria-hidden="true">←</span> 返回首页</a>',
      '    <span class="dpr-cand-stat-pill">共 ' + safeData.total_count + ' 篇 · ' + safeData.day_count + ' 天' + (filtered.total !== safeData.total_count ? ' · 当前 ' + filtered.total + ' 篇' : '') + '</span>',
      '  </div>',
      '  <p class="dpr-home-candidates-eyebrow">HIGH-QUALITY CANDIDATES · WATCHLIST</p>',
      '  <h1 class="dpr-cand-title">高质量候选</h1>',
      '  <p class="dpr-cand-subtitle">收录每日调研中质量高、值得留意但未进入精读配额的论文。按日期归档、数量不限，只保留标题、一句中文核心概括与原论文直达链接，不占用左侧精读列表。</p>',
      '</header>',
      '<div class="dpr-cand-controls">',
      '  <div class="dpr-cand-search-wrap">',
      '    <input type="search" class="dpr-cand-search" data-cand-search value="' + escapeHtml(query) + '" placeholder="搜索论文标题、一句话中文概括、arXiv 编号或方向…" aria-label="搜索高质量候选论文">',
      query ? '    <button type="button" class="dpr-cand-search-clear" data-cand-clear aria-label="清空搜索">×</button>' : '',
      '  </div>',
      '  <div class="dpr-cand-filter-row" role="group" aria-label="按日期筛选">' + datePills + '</div>',
      tagPills ? '  <div class="dpr-cand-filter-row" role="group" aria-label="按方向筛选">' + tagPills + '</div>' : '',
      '</div>',
      '<div class="dpr-cand-groups">' + bodyHtml + '</div>',
    ].join('');
  }

  function fetchWatchlist(force) {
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

  function renderAll() {
    if (!win || !win.document) return;
    var homeEl = win.document.querySelector('[data-dpr-home-candidates]');
    var pageEl = win.document.querySelector('[data-dpr-candidates-page]');
    if (!homeEl && !pageEl) return;

    if (homeEl) {
      homeEl.innerHTML = renderHomeCardHtml(state.data, {
        loading: !!state.loading && !state.loaded,
        error: state.error,
      });
    }
    if (pageEl) {
      if (!state.loaded && state.loading) {
        pageEl.innerHTML = '<div class="dpr-candidates-loading"><p>正在加载高质量候选论文列表…</p></div>';
      } else if (state.error && !state.data) {
        pageEl.innerHTML = '<div class="dpr-cand-empty">加载高质量候选列表失败（' + escapeHtml(state.error) + '），请刷新重试。</div>';
      } else {
        pageEl.innerHTML = renderPageHtml(state.data, state);
        bindPageEvents(pageEl);
      }
    }
  }

  function bindPageEvents(pageEl) {
    if (!pageEl || pageEl.dataset.candBound === '1') return;
    pageEl.dataset.candBound = '1';

    pageEl.addEventListener('click', function (e) {
      var dateBtn = e.target.closest('[data-cand-date]');
      if (dateBtn) {
        state.selectedDate = clean(dateBtn.getAttribute('data-cand-date')) || 'all';
        renderAll();
        return;
      }
      var tagBtn = e.target.closest('[data-cand-tag]');
      if (tagBtn) {
        state.selectedTag = clean(tagBtn.getAttribute('data-cand-tag')) || 'all';
        renderAll();
        return;
      }
      var toggleBtn = e.target.closest('[data-cand-toggle-day]');
      if (toggleBtn) {
        var day = clean(toggleBtn.getAttribute('data-cand-toggle-day'));
        if (day) {
          state.collapsedDays[day] = !state.collapsedDays[day];
          renderAll();
        }
        return;
      }
      var clearBtn = e.target.closest('[data-cand-clear]');
      if (clearBtn) {
        state.query = '';
        renderAll();
        var input = pageEl.querySelector('[data-cand-search]');
        if (input) input.focus();
      }
    });

    pageEl.addEventListener('input', function (e) {
      var input = e.target.closest('[data-cand-search]');
      if (!input) return;
      var pos = input.selectionStart;
      state.query = text(input.value);
      renderAll();
      var nextInput = pageEl.querySelector('[data-cand-search]');
      if (nextInput) {
        nextInput.focus();
        try { nextInput.setSelectionRange(pos, pos); } catch (_) {}
      }
    });
  }

  function hydrateIfNeeded(forceReload) {
    if (!win || !win.document) return;
    var hasTarget = !!(
      win.document.querySelector('[data-dpr-home-candidates]') ||
      win.document.querySelector('[data-dpr-candidates-page]')
    );
    if (!hasTarget) return;
    if (!state.loaded || forceReload) {
      renderAll();
      fetchWatchlist(!!forceReload).then(function () {
        renderAll();
      });
    } else {
      renderAll();
    }
  }

  function autoInit(targetWin) {
    if (!targetWin || !targetWin.document || targetWin.__dprCandidatesInit) return;
    targetWin.__dprCandidatesInit = true;

    // Hook into Docsify route completion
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
        var el = targetWin.document.querySelector('[data-dpr-home-candidates], [data-dpr-candidates-page]');
        if (el && !el.querySelector('.dpr-home-candidates-eyebrow')) {
          hydrateIfNeeded(false);
        }
      });
      obs.observe(targetWin.document.body, { childList: true, subtree: true });
    }
  }

  return {
    DATA_PATH: DATA_PATH,
    normalizePayload: normalizePayload,
    filterDays: filterDays,
    collectTags: collectTags,
    renderHomeCardHtml: renderHomeCardHtml,
    renderPageHtml: renderPageHtml,
    hydrateIfNeeded: hydrateIfNeeded,
    autoInit: autoInit,
  };
});
