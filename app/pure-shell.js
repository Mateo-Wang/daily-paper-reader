/* ==================================================================
 * Daily Paper Reader · Pure Shell
 * ------------------------------------------------------------------
 * Apple-grade frosted-glass responsive shell & micro-interactions:
 *   - Unified mobile / iPad / desktop glass navigation & utility bar
 *   - Persistent Light / Dark theme switching (system-aware, zero FOUC)
 *   - Persistent reading font-size scaling (92% / 100% / 108% / 116%)
 *   - Smooth iOS/iPadOS backdrop scrim + swipe-to-close drawer
 *   - Universal reading progress hairline + Back-to-Top pill
 *   - Overflow-safe table scroll wrappers for narrow phones/tablets
 *   - Subtle scroll-reveal entrance (respects prefers-reduced-motion)
 * ================================================================== */
(function () {
  'use strict';

  var THEME_KEY = 'dpr.theme.v1';
  var FONT_SCALE_KEY = 'dpr.fontScale.v1';
  var FONT_STEPS = [92, 100, 108, 116];

  var topbar = null;
  var desktopDock = null;
  var backdrop = null;
  var progressBar = null;
  var backToTopBtn = null;
  var revealObserver = null;
  var contentObserver = null;
  var scrollRaf = 0;

  function safeGet(key) {
    try {
      return window.localStorage ? window.localStorage.getItem(key) : null;
    } catch (_) {
      return null;
    }
  }

  function safeSet(key, value) {
    try {
      if (window.localStorage) window.localStorage.setItem(key, String(value));
    } catch (_) {}
  }

  function prefersDark() {
    return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  }

  function prefersReducedMotion() {
    return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  }

  function isOverlayViewport() {
    return !!(window.matchMedia && window.matchMedia('(max-width: 1023px)').matches);
  }

  /* ---------------- 主题系统（浅色 / 深色无缝切换） ---------------- */
  function currentTheme() {
    var saved = safeGet(THEME_KEY);
    if (saved === 'dark' || saved === 'light') return saved;
    return prefersDark() ? 'dark' : 'light';
  }

  function applyTheme(theme, persist) {
    var dark = theme === 'dark';
    document.documentElement.classList.toggle('dpr-dark', dark);
    document.documentElement.classList.toggle('dpr-dark-init', dark);
    document.documentElement.style.colorScheme = dark ? 'dark' : 'light';
    if (document.body) {
      document.body.classList.toggle('dpr-dark', dark);
    }
    if (persist) {
      safeSet(THEME_KEY, dark ? 'dark' : 'light');
    }
    syncThemeButtons(dark);
    document.dispatchEvent(new CustomEvent('dpr-theme-changed', { detail: { theme: dark ? 'dark' : 'light' } }));
  }

  function toggleTheme() {
    var next = document.body && document.body.classList.contains('dpr-dark') ? 'light' : 'dark';
    applyTheme(next, true);
    return next;
  }

  function syncThemeButtons(dark) {
    var icon = dark ? '☀️' : '🌙';
    var label = dark ? '切换浅色模式' : '切换深色模式';
    document.querySelectorAll('[data-dpr-theme-toggle], .dpr-sidebar-theme-btn').forEach(function (btn) {
      btn.setAttribute('aria-label', label);
      btn.setAttribute('title', label);
      btn.setAttribute('aria-pressed', dark ? 'true' : 'false');
      var glyph = btn.querySelector('.dpr-theme-glyph');
      if (glyph) {
        glyph.textContent = icon;
      } else {
        btn.textContent = icon;
      }
    });
  }

  /* ---------------- 阅读字号缩放（适配手机/iPad/桌面） ---------------- */
  function currentFontScale() {
    var raw = Number(safeGet(FONT_SCALE_KEY));
    return FONT_STEPS.indexOf(raw) !== -1 ? raw : 100;
  }

  function applyFontScale(pct, persist) {
    var safePct = FONT_STEPS.indexOf(pct) !== -1 ? pct : 100;
    document.documentElement.style.setProperty('--dpr-font-scale', String(safePct / 100));
    if (persist) safeSet(FONT_SCALE_KEY, safePct);
    document.querySelectorAll('[data-dpr-font-cycle]').forEach(function (btn) {
      btn.textContent = safePct === 100 ? 'Aa' : (safePct + '%');
      btn.setAttribute('title', '调整正文字号（当前 ' + safePct + '%）');
    });
  }

  function cycleFontScale() {
    var cur = currentFontScale();
    var idx = FONT_STEPS.indexOf(cur);
    var next = FONT_STEPS[(idx + 1) % FONT_STEPS.length];
    applyFontScale(next, true);
    return next;
  }

  /* ---------------- 移动端 / iPad 竖屏毛玻璃顶栏与侧栏抽屉 ---------------- */
  function syncDrawerState() {
    var sidebar = document.getElementById('dpr-sidebar-v2');
    var isOpen = !!(sidebar && sidebar.classList.contains('is-open') && isOverlayViewport());
    if (backdrop) {
      backdrop.classList.toggle('is-visible', isOpen);
      backdrop.setAttribute('aria-hidden', isOpen ? 'false' : 'true');
    }
    if (document.body) {
      document.body.classList.toggle('dpr-drawer-open', isOpen);
    }
    var menuBtn = topbar && topbar.querySelector('[data-dpr-menu-toggle]');
    if (menuBtn) {
      menuBtn.classList.toggle('is-open', isOpen);
      menuBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      menuBtn.setAttribute('aria-label', isOpen ? '关闭论文目录' : '打开论文目录');
    }
  }

  function setDrawerOpen(open) {
    if (window.DPRSidebar) {
      if (open) window.DPRSidebar.openMobile();
      else window.DPRSidebar.closeMobile();
    } else {
      var sidebar = document.getElementById('dpr-sidebar-v2');
      if (sidebar) sidebar.classList.toggle('is-open', !!open);
    }
    syncDrawerState();
  }

  function updateTopbarTitle() {
    if (!topbar) return;
    var titleEl = topbar.querySelector('.dpr-glass-topbar-title');
    if (!titleEl) return;
    if (document.body.classList.contains('dpr-paper-page')) {
      var heroTitle = document.querySelector('.paper-hero .paper-title-primary, .markdown-section h1');
      var txt = heroTitle ? String(heroTitle.textContent || '').trim() : '论文精读';
      titleEl.textContent = txt || '论文精读';
    } else if (String(window.location.hash || '').indexOf('/candidates') !== -1) {
      titleEl.textContent = '高质量候选';
    } else if (String(window.location.hash || '').indexOf('/tutorial') !== -1) {
      titleEl.textContent = '文献综述阅读区';
    } else if (String(window.location.hash || '').indexOf('/research') !== -1) {
      titleEl.textContent = '研究脉络地图';
    } else {
      titleEl.textContent = 'Folio · Mateo';
    }
  }

  function buildChrome() {
    if (document.querySelector('.dpr-glass-topbar')) return;

    // 1. 移动端与平板竖屏顶部毛玻璃导航栏
    topbar = document.createElement('header');
    topbar.className = 'dpr-glass-topbar';
    topbar.setAttribute('aria-label', '主导航栏');
    topbar.innerHTML = [
      '<div class="dpr-glass-topbar-left">',
      '  <button type="button" class="dpr-glass-icon-btn dpr-glass-menu-btn" data-dpr-menu-toggle aria-label="打开论文目录" aria-expanded="false">',
      '    <span class="dpr-menu-bars" aria-hidden="true"><i></i><i></i><i></i></span>',
      '  </button>',
      '  <a class="dpr-glass-home-chip" href="#/" aria-label="返回首页">Folio</a>',
      '</div>',
      '<div class="dpr-glass-topbar-title">Folio · Mateo</div>',
      '<div class="dpr-glass-topbar-right">',
      '  <button type="button" class="dpr-glass-icon-btn" data-folio="desk" aria-label="我的书桌">☷</button>',
      '  <button type="button" class="dpr-glass-icon-btn" data-folio="find" aria-label="搜索论文" title="搜索论文">',
      '    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
      '  </button>',
      '  <button type="button" class="dpr-glass-text-btn" data-dpr-font-cycle aria-label="调整正文字号" title="调整正文字号">Aa</button>',
      '  <button type="button" class="dpr-glass-icon-btn" data-dpr-theme-toggle aria-label="切换深浅色主题"><span class="dpr-theme-glyph" aria-hidden="true">🌙</span></button>',
      '</div>',
    ].join('');
    document.body.appendChild(topbar);

    // 2. 桌面端右上角极简毛玻璃胶囊工具条（主题切换 + 字号 + 桌宠开关槽位）
    desktopDock = document.createElement('div');
    desktopDock.className = 'dpr-desktop-dock';
    desktopDock.setAttribute('role', 'toolbar');
    desktopDock.setAttribute('aria-label', '阅读显示设置');
    desktopDock.innerHTML = [
      '<button type="button" class="folio-desk" data-folio="desk">我的书桌</button>',
      '<button type="button" class="folio-find" data-folio="find" aria-label="搜索论文库">搜索 <kbd>⌘ K</kbd></button>',
      '<button type="button" class="dpr-dock-btn dpr-dock-font-btn" data-dpr-font-cycle aria-label="调整正文字号" title="调整正文字号">Aa</button>',
      '<button type="button" class="dpr-dock-btn dpr-dock-theme-btn" data-dpr-theme-toggle aria-label="切换深浅色主题"><span class="dpr-theme-glyph" aria-hidden="true">🌙</span></button>',
    ].join('');
    function placeDock() {
      (document.querySelector('.folio-nav') || document.body).appendChild(desktopDock);
    }
    placeDock();
    document.addEventListener('dpr-route-rendered', placeDock);

    // 3. 抽屉背景遮罩（点击外部立即关闭侧栏）
    backdrop = document.createElement('div');
    backdrop.className = 'dpr-drawer-backdrop';
    backdrop.setAttribute('aria-hidden', 'true');
    backdrop.addEventListener('click', function () {
      setDrawerOpen(false);
    });
    document.body.appendChild(backdrop);

    // 4. 全平台通用顶部细丝阅读进度条（Safari / iOS / Chrome 全兼容）
    progressBar = document.createElement('div');
    progressBar.className = 'dpr-scroll-progress';
    progressBar.setAttribute('aria-hidden', 'true');
    document.body.appendChild(progressBar);

    // 5. 返回顶部悬浮胶囊
    backToTopBtn = document.createElement('button');
    backToTopBtn.type = 'button';
    backToTopBtn.className = 'dpr-back-to-top';
    backToTopBtn.setAttribute('aria-label', '返回顶部');
    backToTopBtn.title = '返回顶部';
    backToTopBtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>';
    backToTopBtn.addEventListener('click', function () {
      var behavior = prefersReducedMotion() ? 'auto' : 'smooth';
      var scroller = getContentScroller();
      if (scroller) {
        try {
          scroller.scrollTo({ top: 0, behavior: behavior });
        } catch (_) {
          scroller.scrollTop = 0;
        }
      } else {
        window.scrollTo({ top: 0, behavior: behavior });
      }
    });
    document.body.appendChild(backToTopBtn);

    // 事件绑定
    topbar.querySelector('[data-dpr-menu-toggle]').addEventListener('click', function () {
      var sidebar = document.getElementById('dpr-sidebar-v2');
      var open = !(sidebar && sidebar.classList.contains('is-open'));
      setDrawerOpen(open);
    });

    document.addEventListener('click', function (e) {
      if (e.target.closest('[data-dpr-theme-toggle]')) {
        e.preventDefault();
        toggleTheme();
        return;
      }
      if (e.target.closest('[data-dpr-font-cycle]')) {
        e.preventDefault();
        cycleFontScale();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('dpr-drawer-open')) {
        setDrawerOpen(false);
      }
    });

    // 侧栏左滑关闭手势（适配 iPhone / iPad 触控）
    var touchStartX = 0;
    var touchStartY = 0;
    document.addEventListener('touchstart', function (e) {
      if (!document.body.classList.contains('dpr-drawer-open') || !e.touches || !e.touches[0]) return;
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
    }, { passive: true });
    document.addEventListener('touchend', function (e) {
      if (!document.body.classList.contains('dpr-drawer-open') || !e.changedTouches || !e.changedTouches[0]) return;
      var dx = e.changedTouches[0].clientX - touchStartX;
      var dy = Math.abs(e.changedTouches[0].clientY - touchStartY);
      if (dx < -64 && dy < 48) {
        setDrawerOpen(false);
      }
    }, { passive: true });
  }

  /* ---------------- 表格防溢出包装 + 苹果风微上浮显现 ---------------- */
  function enhanceRenderedContent() {
    var section = document.querySelector('.markdown-section');
    if (!section) return;

    // 1. 包装宽表格，彻底杜绝 iPhone / iPad 横向撑破
    section.querySelectorAll('table').forEach(function (table) {
      if (table.parentElement && table.parentElement.classList.contains('dpr-table-scroll')) return;
      var wrap = document.createElement('div');
      wrap.className = 'dpr-table-scroll';
      table.parentNode.insertBefore(wrap, table);
      wrap.appendChild(table);
    });

    // 2. 桌面/移动端滚动揭示（仅在未开启减少动效且浏览器支持 IntersectionObserver 时启用）
    if (!prefersReducedMotion() && typeof window.IntersectionObserver === 'function') {
      if (!revealObserver) {
        revealObserver = new window.IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add('is-revealed');
              revealObserver.unobserve(entry.target);
            }
          });
        }, { rootMargin: '0px 0px -36px 0px', threshold: 0.04 });
      }
      section.querySelectorAll('.dpr-home-panel, .dpr-home-dashboard-card, .paper-glance-col, .dpr-page-content > h2, .dpr-table-scroll').forEach(function (el) {
        if (el.dataset.dprRevealBound) return;
        el.dataset.dprRevealBound = '1';
        var rect = el.getBoundingClientRect();
        if (rect.top < window.innerHeight * 0.96) {
          el.classList.add('dpr-reveal', 'is-revealed');
        } else {
          el.classList.add('dpr-reveal');
          revealObserver.observe(el);
        }
      });
    }

    updateTopbarTitle();
  }

  function getContentScroller() {
    if (isOverlayViewport()) return null;
    var el = document.querySelector('.content');
    return el || null;
  }

  function bindContentScrollListener() {
    var el = document.querySelector('.content');
    if (!el || el.dataset.dprScrollBound) return;
    el.dataset.dprScrollBound = '1';
    el.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------------- 滚动进度与顶栏毛玻璃状态 ---------------- */
  function updateScrollUi() {
    scrollRaf = 0;
    var scroller = getContentScroller();
    var scrollY = scroller
      ? (scroller.scrollTop || 0)
      : (window.scrollY || document.documentElement.scrollTop || 0);
    var docHeight = scroller
      ? Math.max(1, scroller.scrollHeight - scroller.clientHeight)
      : Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    var ratio = Math.min(1, Math.max(0, scrollY / docHeight));

    if (progressBar) {
      var showProgress = document.body.classList.contains('dpr-paper-page') && scrollY > 40;
      progressBar.style.opacity = showProgress ? '1' : '0';
      progressBar.style.transform = 'scaleX(' + ratio.toFixed(4) + ')';
    }
    if (topbar) {
      topbar.classList.toggle('is-scrolled', scrollY > 12);
    }
    if (backToTopBtn) {
      backToTopBtn.classList.toggle('is-visible', scrollY > 480);
    }
  }

  function onScroll() {
    if (!scrollRaf) {
      scrollRaf = window.requestAnimationFrame(updateScrollUi);
    }
  }

  function observeSidebarClass() {
    if (typeof window.MutationObserver !== 'function') return;
    var attach = function () {
      var sidebar = document.getElementById('dpr-sidebar-v2');
      if (!sidebar || sidebar.dataset.dprShellObserved) return;
      sidebar.dataset.dprShellObserved = '1';
      new window.MutationObserver(syncDrawerState).observe(sidebar, {
        attributes: true,
        attributeFilter: ['class'],
      });
      syncDrawerState();
    };
    attach();
    document.addEventListener('dpr-sidebar-updated', attach);
    window.setTimeout(attach, 300);
    window.setTimeout(attach, 1000);
  }

  function observeContent() {
    enhanceRenderedContent();
    bindContentScrollListener();
    if (contentObserver || typeof window.MutationObserver !== 'function') return;
    var target = document.getElementById('main') || document.body;
    contentObserver = new window.MutationObserver(function () {
      enhanceRenderedContent();
      bindContentScrollListener();
    });
    contentObserver.observe(target, { childList: true, subtree: true });
  }

  function scrollInstantTop() {
    var hash = String((window.location && window.location.hash) || '');
    if (/[?&]id=/.test(hash)) return;
    if (document.body) {
      document.body.classList.remove('dpr-drawer-open');
    }
    try {
      window.scrollTo({ top: 0, left: 0, behavior: 'instant' });
    } catch (_) {
      window.scrollTo(0, 0);
    }
    if (document.documentElement) document.documentElement.scrollTop = 0;
    if (document.body) document.body.scrollTop = 0;
    var contentEl = document.querySelector('.content');
    if (contentEl && contentEl.scrollTop) contentEl.scrollTop = 0;
  }

  function normalizeWheelDelta(delta, deltaMode, pageSize) {
    if (!delta) return 0;
    if (deltaMode === 1) return delta * 16;
    if (deltaMode === 2) return delta * (pageSize || window.innerHeight || 600);
    return delta;
  }

  function getActiveSidebarForScroll() {
    var sidebar = document.getElementById('dpr-sidebar-v2');
    if (!sidebar) return null;
    if (isOverlayViewport()) {
      if (!sidebar.classList.contains('is-open')) return null;
    } else if (sidebar.classList.contains('is-collapsed')) {
      return null;
    }
    var rect = sidebar.getBoundingClientRect();
    if (!rect || rect.width <= 20 || rect.right <= 0) return null;
    var bodyEl = sidebar.querySelector('.dpr-sidebar-body');
    return { sidebar: sidebar, bodyEl: bodyEl, rect: rect };
  }

  function pointInRect(x, y, rect) {
    return x >= rect.left && x <= rect.right && y >= rect.top && y <= rect.bottom;
  }

  function bindIndependentPaneScrolling() {
    // 桌面/iPad 横屏双栏模式已将左右彻底拆分为互不嵌套的独立同级滚动容器（.dpr-sidebar-body 与 .content）。
    // 仅在极端跨栏惯性残留（指针已移入另一栏但 wheel 目标仍锁在旧栏）时瞬时交接，平时 100% 放行原生合成器滚动。
    window.addEventListener('wheel', function (e) {
      if (e.ctrlKey || e.metaKey || e.target.closest('dialog, .folio-scroll')) return;
      if (e.target && e.target.closest && e.target.closest('select')) return;
      var info = getActiveSidebarForScroll();
      if (!info || !info.bodyEl) return;

      var inSidebar = pointInRect(e.clientX, e.clientY, info.rect);
      var targetInSidebar = !!(e.target && info.sidebar.contains(e.target));

      if (inSidebar && !targetInSidebar) {
        var dy = normalizeWheelDelta(e.deltaY, e.deltaMode, info.bodyEl.clientHeight);
        if (dy !== 0) {
          if (e.cancelable) e.preventDefault();
          var maxScroll = Math.max(0, info.bodyEl.scrollHeight - info.bodyEl.clientHeight);
          info.bodyEl.scrollTop = Math.min(maxScroll, Math.max(0, info.bodyEl.scrollTop + dy));
        }
        return;
      }

      if (!inSidebar && targetInSidebar) {
        var scroller = getContentScroller();
        var pageDy = normalizeWheelDelta(e.deltaY, e.deltaMode, scroller ? scroller.clientHeight : window.innerHeight);
        var pageDx = normalizeWheelDelta(e.deltaX, e.deltaMode, scroller ? scroller.clientWidth : window.innerWidth);
        if (pageDy !== 0 || pageDx !== 0) {
          if (e.cancelable) e.preventDefault();
          if (scroller) {
            scroller.scrollTop += pageDy;
          } else {
            try {
              window.scrollBy({ top: pageDy, left: pageDx, behavior: 'instant' });
            } catch (_) {
              window.scrollBy(pageDx, pageDy);
            }
          }
        }
      }
    }, { passive: false, capture: true });

    // 触控端：手指落入另一栏时立刻中止旧栏残留惯性，首次拖动即刻响应新栏
    document.addEventListener('touchstart', function (e) {
      var info = getActiveSidebarForScroll();
      if (!info || !info.bodyEl || !e.touches || !e.touches[0]) return;
      var t = e.touches[0];
      var scroller = getContentScroller();
      if (pointInRect(t.clientX, t.clientY, info.rect)) {
        if (scroller) {
          scroller.scrollTop = scroller.scrollTop;
        }
      } else if (info.bodyEl) {
        info.bodyEl.scrollTop = info.bodyEl.scrollTop;
      }
    }, { passive: true, capture: true });
  }

  function init() {
    if (window.history && 'scrollRestoration' in window.history) {
      try {
        window.history.scrollRestoration = 'manual';
      } catch (_) {}
    }
    if (document.body && typeof window.showDirectoryPicker !== 'function') {
      document.body.classList.add('dpr-no-fs-picker');
    }
    buildChrome();
    applyTheme(currentTheme(), false);
    applyFontScale(currentFontScale(), false);
    observeSidebarClass();
    observeContent();
    bindIndependentPaneScrolling();
    updateScrollUi();

    document.addEventListener('click', function (e) {
      if (isOverlayViewport() && e.target.closest('#dpr-sidebar-v2 a')) {
        setDrawerOpen(false);
        scrollInstantTop();
      }
    });

    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', function () {
      syncDrawerState();
      updateScrollUi();
    }, { passive: true });
    window.addEventListener('hashchange', function () {
      setDrawerOpen(false);
      scrollInstantTop();
      window.requestAnimationFrame(scrollInstantTop);
      window.setTimeout(function () {
        enhanceRenderedContent();
        updateScrollUi();
      }, 90);
    });
    document.addEventListener('dpr-route-rendered', function () {
      setDrawerOpen(false);
      scrollInstantTop();
      enhanceRenderedContent();
      updateScrollUi();
    });

    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      if (typeof mq.addEventListener === 'function') {
        mq.addEventListener('change', function () {
          if (!safeGet(THEME_KEY)) applyTheme(prefersDark() ? 'dark' : 'light', false);
        });
      }
    }
  }

  window.DPRTheme = {
    current: currentTheme,
    apply: applyTheme,
    toggle: toggleTheme,
    cycleFontScale: cycleFontScale,
    setDrawerOpen: setDrawerOpen,
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
