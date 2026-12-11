(function () {
  'use strict';

  var POSITION_KEY = 'dpr.momo.position.v2';
  var VISIBLE_KEY = 'dpr.pet.visible.v1';
  var LEGACY_SESSION_HIDDEN_KEY = 'dpr.momo.hidden';
  var APPROACH_RADIUS = 340;
  var DRAG_THRESHOLD = 5;
  var VIEWPORT_MARGIN = 8;

  function clamp(value, min, max) {
    return Math.min(Math.max(Number(value) || 0, min), max);
  }

  function directionIndex(dx, dy) {
    if (!dx && !dy) return null;
    var degrees = Math.atan2(dx, -dy) * 180 / Math.PI;
    if (degrees < 0) degrees += 360;
    return Math.round(degrees / 22.5) % 16;
  }

  function eyeOffset(dx, dy, maxX, maxY) {
    var limitX = Number.isFinite(maxX) ? maxX : 2.8;
    var limitY = Number.isFinite(maxY) ? maxY : 2.2;
    var dist = Math.hypot(dx || 0, dy || 0);
    if (!dist) return { x: 0, y: 0 };
    var strength = clamp(dist / APPROACH_RADIUS, 0, 1);
    return {
      x: Number((((dx || 0) / dist) * limitX * strength).toFixed(2)),
      y: Number((((dy || 0) / dist) * limitY * strength).toFixed(2)),
    };
  }

  function normalizedPosition(x, y, width, height, viewportWidth, viewportHeight) {
    var maxX = Math.max(VIEWPORT_MARGIN, viewportWidth - width - VIEWPORT_MARGIN);
    var maxY = Math.max(VIEWPORT_MARGIN, viewportHeight - height - VIEWPORT_MARGIN);
    var safeX = clamp(x, VIEWPORT_MARGIN, maxX);
    var safeY = clamp(y, VIEWPORT_MARGIN, maxY);
    return {
      x: safeX,
      y: safeY,
      xRatio: maxX > VIEWPORT_MARGIN ? (safeX - VIEWPORT_MARGIN) / (maxX - VIEWPORT_MARGIN) : 1,
      yRatio: maxY > VIEWPORT_MARGIN ? (safeY - VIEWPORT_MARGIN) / (maxY - VIEWPORT_MARGIN) : 1,
    };
  }

  function buildPetSvgMarkup() {
    return [
      '<svg class="dpr-pet-svg" viewBox="0 0 240 272" xmlns="http://www.w3.org/2000/svg" role="img" aria-hidden="true">',
      '  <defs>',
      '    <radialGradient id="dpr-balloon-pink-back" cx="38%" cy="32%" r="68%">',
      '      <stop offset="0%" stop-color="#ff9fd0"/>',
      '      <stop offset="48%" stop-color="#ff4998"/>',
      '      <stop offset="100%" stop-color="#d81b6f"/>',
      '    </radialGradient>',
      '    <radialGradient id="dpr-balloon-pink-front" cx="58%" cy="34%" r="66%">',
      '      <stop offset="0%" stop-color="#ffafd8"/>',
      '      <stop offset="46%" stop-color="#ff4e9c"/>',
      '      <stop offset="100%" stop-color="#dd1e73"/>',
      '    </radialGradient>',
      '    <linearGradient id="dpr-hair-pink" x1="0%" y1="0%" x2="0%" y2="100%">',
      '      <stop offset="0%" stop-color="#ffdce2"/>',
      '      <stop offset="52%" stop-color="#ffb6c3"/>',
      '      <stop offset="100%" stop-color="#f28fa2"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-bear-fur" x1="0%" y1="0%" x2="100%" y2="100%">',
      '      <stop offset="0%" stop-color="#ebc07c"/>',
      '      <stop offset="58%" stop-color="#dfa75b"/>',
      '      <stop offset="100%" stop-color="#c6893e"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-hood-white" x1="0%" y1="0%" x2="0%" y2="100%">',
      '      <stop offset="0%" stop-color="#ffffff"/>',
      '      <stop offset="76%" stop-color="#f7f5f3"/>',
      '      <stop offset="100%" stop-color="#e0e3e7"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-eye-iris" x1="0%" y1="0%" x2="0%" y2="100%">',
      '      <stop offset="0%" stop-color="#5d3548"/>',
      '      <stop offset="55%" stop-color="#8f5470"/>',
      '      <stop offset="100%" stop-color="#d892b0"/>',
      '    </linearGradient>',
      '    <filter id="dpr-pet-sticker" x="-18%" y="-14%" width="136%" height="132%">',
      '      <feMorphology in="SourceAlpha" operator="dilate" radius="3.2" result="expanded"/>',
      '      <feFlood flood-color="#ffffff" flood-opacity="0.96" result="white"/>',
      '      <feComposite in="white" in2="expanded" operator="in" result="outline"/>',
      '      <feDropShadow dx="0" dy="4" stdDeviation="3.4" flood-color="#3a2832" flood-opacity="0.16" result="shadow"/>',
      '      <feMerge>',
      '        <feMergeNode in="shadow"/>',
      '        <feMergeNode in="outline"/>',
      '        <feMergeNode in="SourceGraphic"/>',
      '      </feMerge>',
      '    </filter>',
      '  </defs>',
      '  <g class="dpr-pet-rig" filter="url(#dpr-pet-sticker)">',
      '    <!-- 气球系绳 -->',
      '    <g class="dpr-pet-strings" fill="none" stroke="#3b2d30" stroke-width="3" stroke-linecap="round">',
      '      <path class="dpr-pet-string-back" d="M 111 91 Q 119 124 126 154"/>',
      '      <path class="dpr-pet-string-front" d="M 134 102 Q 134 128 133 156"/>',
      '    </g>',
      '    <!-- 后侧粉红心形气球 -->',
      '    <g class="dpr-pet-balloon-back">',
      '      <path d="M 111 91 C 90 92, 64 78, 63 54 C 62 34, 79 25, 93 34 C 98 37, 101 41, 103 44 C 106 37, 113 27, 127 28 C 144 30, 151 47, 143 65 C 136 80, 122 88, 111 91 Z" fill="url(#dpr-balloon-pink-back)" stroke="#3b2d30" stroke-width="4.2" stroke-linejoin="round"/>',
      '      <ellipse cx="122" cy="40" rx="8.5" ry="4.5" transform="rotate(24 122 40)" fill="#ffffff" opacity="0.72"/>',
      '      <path d="M 73 48 C 72 58, 76 69, 85 77" fill="none" stroke="#ffd4eb" stroke-width="3.2" stroke-linecap="round" opacity="0.82"/>',
      '      <path d="M 69 52 L 77 50 M 73 61 L 80 58 M 79 71 L 85 67 M 92 81 L 96 76" fill="none" stroke="#ffd8ee" stroke-width="2.4" stroke-linecap="round" opacity="0.72"/>',
      '    </g>',
      '    <!-- 前侧粉红心形气球 -->',
      '    <g class="dpr-pet-balloon-front">',
      '      <path d="M 134 102 C 114 98, 98 81, 101 60 C 103 43, 118 37, 130 47 C 134 50, 136 53, 138 56 C 143 49, 153 43, 165 49 C 179 56, 181 74, 169 88 C 159 98, 145 103, 134 102 Z" fill="url(#dpr-balloon-pink-front)" stroke="#3b2d30" stroke-width="4.2" stroke-linejoin="round"/>',
      '      <ellipse cx="155" cy="70" rx="5.5" ry="9.5" transform="rotate(14 155 70)" fill="#ffffff" opacity="0.58"/>',
      '      <circle cx="159" cy="84" r="3" fill="#ffffff" opacity="0.72"/>',
      '      <path d="M 109 62 C 108 72, 112 81, 121 89" fill="none" stroke="#ffd7ec" stroke-width="3" stroke-linecap="round" opacity="0.82"/>',
      '      <path d="M 106 67 L 114 66 M 110 77 L 118 74 M 117 86 L 123 82" fill="none" stroke="#ffe0f1" stroke-width="2.3" stroke-linecap="round" opacity="0.74"/>',
      '    </g>',
      '    <!-- 悬浮人物主体（以背部气球挂点为支点轻摆） -->',
      '    <g class="dpr-pet-body-swing">',
      '      <!-- 毛绒熊熊后腿（上翘，柔和蓬松轮廓） -->',
      '      <g class="dpr-pet-leg-top">',
      '        <path d="M 122 152 C 119 140, 121 129, 126 118 C 129 111, 134 104, 144 103 C 153 102, 158 109, 156 119 C 155 129, 153 139, 148 154 Z" fill="url(#dpr-bear-fur)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '        <path d="M 134 148 C 138 134, 144 121, 149 112" fill="none" stroke="#b97b34" stroke-width="2.4" stroke-linecap="round" opacity="0.42"/>',
      '      </g>',
      '      <!-- 毛绒熊熊后腿（下翘） -->',
      '      <g class="dpr-pet-leg-bottom">',
      '        <path d="M 136 160 C 142 143, 153 128, 166 125 C 176 123, 183 131, 178 142 C 174 152, 164 166, 149 175 Z" fill="url(#dpr-bear-fur)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '      </g>',
      '      <!-- 熊熊连体躯干 -->',
      '      <path class="dpr-pet-torso" d="M 96 184 C 110 172, 134 157, 154 156 C 166 156, 173 166, 168 178 C 160 194, 142 208, 124 214 C 109 218, 94 208, 96 184 Z" fill="url(#dpr-bear-fur)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '      <!-- 飘动的樱花粉后马尾 -->',
      '      <g class="dpr-pet-hair-tail">',
      '        <path d="M 139 194 C 156 190, 172 178, 181 160 C 177 173, 172 183, 184 174 C 175 189, 163 201, 142 203 Z" fill="url(#dpr-hair-pink)" stroke="#3b2d30" stroke-width="3.6" stroke-linejoin="round"/>',
      '        <path d="M 149 193 C 160 189, 169 182, 176 173" fill="none" stroke="#ffe7ec" stroke-width="2.4" stroke-linecap="round" opacity="0.82"/>',
      '      </g>',
      '      <!-- 毛绒左前爪（蓬松毛感边缘） -->',
      '      <g class="dpr-pet-arm-left">',
      '        <path d="M 88 192 C 76 194, 65 201, 56 208 C 49 213, 44 221, 47 229 C 50 237, 60 241, 69 236 C 78 231, 86 223, 94 214 Z" fill="url(#dpr-bear-fur)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '        <path d="M 55 229 C 62 232, 71 227, 79 220" fill="none" stroke="#b97b34" stroke-width="2.6" stroke-linecap="round" opacity="0.45"/>',
      '        <circle cx="53" cy="222" r="2.2" fill="#5e4124"/>',
      '        <circle cx="59.5" cy="227.5" r="2.1" fill="#5e4124"/>',
      '      </g>',
      '      <!-- 毛绒右前爪（蓬松毛感边缘） -->',
      '      <g class="dpr-pet-arm-right">',
      '        <path d="M 118 206 C 107 213, 98 223, 93 236 C 89 246, 94 257, 105 258 C 115 258, 123 249, 128 238 C 132 230, 134 224, 135 219 Z" fill="url(#dpr-bear-fur)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '        <path d="M 99 249 C 107 250, 115 243, 122 232" fill="none" stroke="#b97b34" stroke-width="2.8" stroke-linecap="round" opacity="0.48"/>',
      '        <circle cx="100" cy="242" r="2.2" fill="#5e4124"/>',
      '        <circle cx="107.5" cy="246.5" r="2.1" fill="#5e4124"/>',
      '      </g>',
      '      <!-- 头部整体（兔耳帽 + 脸 + 刘海） -->',
      '      <g class="dpr-pet-head">',
      '        <!-- 左侧竖起兔耳 -->',
      '        <g class="dpr-pet-ear-left">',
      '          <path d="M 74 158 C 72 138, 84 116, 102 110 C 111 107, 117 114, 111 124 C 104 136, 94 148, 88 158 Z" fill="url(#dpr-hood-white)" stroke="#3b2d30" stroke-width="4" stroke-linejoin="round"/>',
      '          <path d="M 85 150 C 87 137, 94 125, 104 119" fill="none" stroke="#d5dae0" stroke-width="3" stroke-linecap="round"/>',
      '        </g>',
      '        <!-- 白色兔耳兜帽主体 -->',
      '        <path class="dpr-pet-hood" d="M 55 190 C 51 163, 69 143, 99 143 C 127 143, 148 161, 149 188 C 149 201, 143 211, 134 214 C 118 219, 77 219, 62 208 C 57 203, 55 197, 55 190 Z" fill="url(#dpr-hood-white)" stroke="#3b2d30" stroke-width="4.2" stroke-linejoin="round"/>',
      '        <!-- 兜帽边缘柔和阴影 -->',
      '        <path d="M 62 195 C 66 171, 86 160, 112 162 C 130 163, 143 175, 144 195" fill="none" stroke="#d9dde2" stroke-width="4.5" stroke-linecap="round"/>',
      '        <!-- 右侧飘扬长兔耳（自然衔接帽顶） -->',
      '        <g class="dpr-pet-ear-right">',
      '          <path d="M 119 155 C 139 143, 164 135, 183 141 C 189 143, 188 152, 178 159 C 164 168, 143 170, 126 166" fill="url(#dpr-hood-white)" stroke="#3b2d30" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
      '          <path d="M 134 160 C 149 155, 165 151, 176 149" fill="none" stroke="#d3d8df" stroke-width="3" stroke-linecap="round"/>',
      '        </g>',
      '        <!-- 脸颊轮廓与小耳朵 -->',
      '        <path d="M 71 196 C 70 176, 86 167, 106 167 C 125 167, 138 179, 136 198 C 135 212, 120 222, 102 222 C 84 222, 71 212, 71 196 Z" fill="#ffebde" stroke="#3b2d30" stroke-width="3.6" stroke-linejoin="round"/>',
      '        <path d="M 134 196 C 141 194, 144 202, 136 207" fill="#ffebde" stroke="#3b2d30" stroke-width="3.2" stroke-linecap="round"/>',
      '        <!-- 腮红 -->',
      '        <g class="dpr-pet-blush">',
      '          <ellipse cx="76" cy="207" rx="5.6" ry="3.2" fill="#ff94ae" opacity="0.54"/>',
      '          <ellipse cx="127" cy="206" rx="6" ry="3.4" fill="#ff94ae" opacity="0.54"/>',
      '        </g>',
      '        <!-- 眼下小泪痣（还原原图细节） -->',
      '        <circle cx="121.5" cy="208.5" r="1.4" fill="#5e3d47"/>',
      '        <!-- 常态大眼睛（带瞳孔光标追踪 + 自然眨眼） -->',
      '        <g class="dpr-pet-eyes-open">',
      '          <!-- 左眼 -->',
      '          <g transform="translate(86, 198.5)">',
      '            <ellipse cx="0" cy="0.5" rx="7.8" ry="8.6" fill="#ffffff"/>',
      '            <g class="dpr-pet-pupil-left">',
      '              <ellipse cx="0.6" cy="1" rx="5.8" ry="6.8" fill="url(#dpr-eye-iris)"/>',
      '              <circle cx="0.8" cy="1.2" r="2.7" fill="#3a212e"/>',
      '              <circle cx="-1.6" cy="-1.9" r="2.3" fill="#ffffff"/>',
      '              <circle cx="2.2" cy="3.6" r="1.3" fill="#ffd9e8"/>',
      '            </g>',
      '            <path d="M -8.6 -2 C -6.5 -8, 4.5 -8.8, 8.2 -1.6" fill="none" stroke="#3b2d30" stroke-width="3.2" stroke-linecap="round"/>',
      '            <path d="M -8.8 -2.6 L -11 -4.8" fill="none" stroke="#3b2d30" stroke-width="2.2" stroke-linecap="round"/>',
      '          </g>',
      '          <!-- 右眼 -->',
      '          <g transform="translate(116, 197.5)">',
      '            <ellipse cx="0" cy="0.5" rx="8" ry="8.7" fill="#ffffff"/>',
      '            <g class="dpr-pet-pupil-right">',
      '              <ellipse cx="0.6" cy="1" rx="6" ry="6.9" fill="url(#dpr-eye-iris)"/>',
      '              <circle cx="0.8" cy="1.2" r="2.8" fill="#3a212e"/>',
      '              <circle cx="-1.6" cy="-1.9" r="2.3" fill="#ffffff"/>',
      '              <circle cx="2.2" cy="3.6" r="1.3" fill="#ffd9e8"/>',
      '            </g>',
      '            <path d="M -8.4 -1.6 C -5 -8.8, 6.2 -8, 8.8 -1.8" fill="none" stroke="#3b2d30" stroke-width="3.2" stroke-linecap="round"/>',
      '            <path d="M 8.8 -2.4 L 11.2 -4.6" fill="none" stroke="#3b2d30" stroke-width="2.2" stroke-linecap="round"/>',
      '          </g>',
      '        </g>',
      '        <!-- 眨眼/开心弯眼表情 -->',
      '        <g class="dpr-pet-eyes-happy" opacity="0" fill="none" stroke="#3b2d30" stroke-width="3.3" stroke-linecap="round">',
      '          <path d="M 78 199 Q 86 191 93 199"/>',
      '          <path d="M 108 198 Q 116 190 124 198"/>',
      '        </g>',
      '        <!-- 小虎牙笑脸嘴巴 -->',
      '        <g class="dpr-pet-mouth-happy">',
      '          <path d="M 92 210.5 C 96 207, 107 207, 111 210.5 C 113 216.5, 108 221.5, 101.5 221.5 C 95 221.5, 90.5 216.5, 92 210.5 Z" fill="#f08f99" stroke="#3b2d30" stroke-width="2.6" stroke-linejoin="round"/>',
      '          <path d="M 95.5 216.8 C 99 214.2, 105 214.2, 108 216.8 C 106 219.8, 98 220, 95.5 216.8 Z" fill="#ffb8c0"/>',
      '          <polygon points="103.5,208.6 106.8,208.9 105.2,212.6" fill="#ffffff"/>',
      '        </g>',
      '        <!-- 拖拽时的小惊讶嘴 -->',
      '        <ellipse class="dpr-pet-mouth-surprised" opacity="0" cx="101.5" cy="213.8" rx="4.4" ry="5.3" fill="#f08f99" stroke="#3b2d30" stroke-width="2.6"/>',
      '        <!-- 樱花粉分层刘海（微微上提，让大眼睛更透亮） -->',
      '        <g class="dpr-pet-bangs">',
      '          <path d="M 60 196 C 56 177, 68 159, 95 157 C 119 155, 141 166, 144 189 C 145 196, 141 204, 136 204 C 136 192, 132 183, 125 178 C 127 186, 123 192, 115 189 C 113 183, 109 178, 104 177 C 105 185, 98 191, 90 187 C 87 183, 84 179, 80 179 C 81 186, 75 192, 68 189 C 66 197, 62 202, 58 204 C 58 201, 59 198, 60 196 Z" fill="url(#dpr-hair-pink)" stroke="#3b2d30" stroke-width="3.6" stroke-linejoin="round"/>',
      '          <path d="M 74 172 C 88 164, 112 164, 129 174" fill="none" stroke="#fff0f3" stroke-width="3.2" stroke-linecap="round" opacity="0.8"/>',
      '          <path d="M 70 195 C 65 203, 63 209, 67 214" fill="none" stroke="#3b2d30" stroke-width="3" stroke-linecap="round"/>',
      '        </g>',
      '      </g>',
      '    </g>',
      '  </g>',
      '</svg>',
    ].join('\n');
  }

  var publicUtils = {
    clamp: clamp,
    directionIndex: directionIndex,
    eyeOffset: eyeOffset,
    normalizedPosition: normalizedPosition,
    buildPetSvgMarkup: buildPetSvgMarkup,
    VISIBLE_KEY: VISIBLE_KEY,
    POSITION_KEY: POSITION_KEY,
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = publicUtils;
    return;
  }

  window.DPRMomoPetUtils = publicUtils;
  if (!document || !document.body || document.querySelector('.dpr-momo-pet')) return;

  var reducedMotionQuery = window.matchMedia
    ? window.matchMedia('(prefers-reduced-motion: reduce)')
    : { matches: false, addEventListener: function () {} };
  var reducedMotion = !!reducedMotionQuery.matches;

  var host = null;
  var stage = null;
  var sprite = null;
  var particleLayer = null;
  var hideButton = null;
  var pupilLeft = null;
  var pupilRight = null;
  var bodySwing = null;

  var blinkTimer = 0;
  var autonomousTimer = 0;
  var celebrateTimer = 0;
  var dragging = false;
  var hovering = false;
  var pointerDown = null;
  var dragOrigin = null;
  var lastDragX = 0;
  var lastInteractionAt = Date.now();
  var savedPosition = readPosition();
  var homeObserver = null;

  function safeStorage(storage, method, key, value) {
    try {
      if (!storage || typeof storage[method] !== 'function') return null;
      return storage[method](key, value);
    } catch (_) {
      return null;
    }
  }

  function readPosition() {
    var raw = safeStorage(window.localStorage, 'getItem', POSITION_KEY);
    if (!raw) return null;
    try {
      var parsed = JSON.parse(raw);
      if (!Number.isFinite(parsed.xRatio) || !Number.isFinite(parsed.yRatio)) return null;
      return {
        xRatio: clamp(parsed.xRatio, 0, 1),
        yRatio: clamp(parsed.yRatio, 0, 1),
      };
    } catch (_) {
      return null;
    }
  }

  function savePosition(position) {
    savedPosition = { xRatio: position.xRatio, yRatio: position.yRatio };
    safeStorage(window.localStorage, 'setItem', POSITION_KEY, JSON.stringify(savedPosition));
  }

  function isPetVisible() {
    var stored = safeStorage(window.localStorage, 'getItem', VISIBLE_KEY);
    if (stored === '0') return false;
    if (stored === '1') return true;
    // 兼容旧版 sessionStorage 隐藏状态
    return safeStorage(window.sessionStorage, 'getItem', LEGACY_SESSION_HIDDEN_KEY) !== '1';
  }

  function syncToggleControls(visible) {
    document.querySelectorAll('[data-dpr-pet-toggle]').forEach(function (btn) {
      btn.setAttribute('aria-checked', visible ? 'true' : 'false');
      btn.classList.toggle('is-on', !!visible);
      btn.title = visible ? '点击隐藏桌宠' : '点击显示桌宠';
      var stateEl = btn.querySelector('[data-dpr-pet-toggle-state]');
      if (stateEl) stateEl.textContent = visible ? '开' : '关';
    });
  }

  function setPetVisible(visible) {
    var next = !!visible;
    safeStorage(window.localStorage, 'setItem', VISIBLE_KEY, next ? '1' : '0');
    safeStorage(window.sessionStorage, next ? 'removeItem' : 'setItem', LEGACY_SESSION_HIDDEN_KEY, next ? undefined : '1');
    if (host) host.hidden = !next;
    syncToggleControls(next);
    if (!next) {
      clearTimers();
    } else {
      lastInteractionAt = Date.now();
      applySavedPosition();
      scheduleBlink();
      scheduleAutonomous();
      triggerCelebrate();
    }
    document.dispatchEvent(new CustomEvent('dpr-pet-visibility-changed', { detail: { visible: next } }));
  }

  window.DPRPetToggle = {
    isVisible: isPetVisible,
    setVisible: setPetVisible,
    toggle: function () { setPetVisible(!isPetVisible()); },
  };

  function clearTimers() {
    window.clearTimeout(blinkTimer);
    window.clearTimeout(autonomousTimer);
    window.clearTimeout(celebrateTimer);
    blinkTimer = 0;
    autonomousTimer = 0;
    celebrateTimer = 0;
  }

  function setState(nextState) {
    if (host) host.dataset.state = nextState;
  }

  function setEyeTracking(dx, dy) {
    if (!pupilLeft || !pupilRight) return;
    var offset = eyeOffset(dx, dy, 2.8, 2.2);
    var t = 'translate(' + offset.x + 'px, ' + offset.y + 'px)';
    pupilLeft.style.transform = t;
    pupilRight.style.transform = t;
  }

  function resetEyeTracking() {
    if (pupilLeft) pupilLeft.style.transform = '';
    if (pupilRight) pupilRight.style.transform = '';
  }

  function spawnParticles(count) {
    if (!particleLayer || reducedMotion) return;
    var total = Math.max(1, Number(count) || 4);
    var symbols = ['♥', '✦', '♥', '✧', '♡'];
    for (var i = 0; i < total; i += 1) {
      var el = document.createElement('span');
      el.className = 'dpr-pet-particle';
      el.textContent = symbols[i % symbols.length];
      var spreadX = (Math.random() - 0.5) * 68;
      var liftY = -36 - Math.random() * 34;
      var startX = 36 + (Math.random() - 0.5) * 32;
      var startY = 24 + (Math.random() - 0.5) * 20;
      el.style.left = startX + '%';
      el.style.top = startY + '%';
      el.style.setProperty('--tx', spreadX.toFixed(1) + 'px');
      el.style.setProperty('--ty', liftY.toFixed(1) + 'px');
      el.style.animationDelay = (i * 55) + 'ms';
      el.classList.add(i % 2 === 0 ? 'is-heart' : 'is-sparkle');
      particleLayer.appendChild(el);
      (function (node) {
        window.setTimeout(function () {
          if (node.parentNode) node.parentNode.removeChild(node);
        }, 950);
      })(el);
    }
  }

  function scheduleBlink() {
    window.clearTimeout(blinkTimer);
    if (reducedMotion || !host || host.hidden) return;
    blinkTimer = window.setTimeout(function () {
      if (!host || host.hidden || host.classList.contains('is-celebrating')) {
        scheduleBlink();
        return;
      }
      host.classList.add('is-blinking');
      window.setTimeout(function () {
        if (host) host.classList.remove('is-blinking');
        scheduleBlink();
      }, 150);
    }, 2800 + Math.round(Math.random() * 2800));
  }

  function scheduleAutonomous() {
    window.clearTimeout(autonomousTimer);
    if (reducedMotion || !host || host.hidden) return;
    autonomousTimer = window.setTimeout(function () {
      if (!host || host.hidden || dragging || hovering || Date.now() - lastInteractionAt < 3500) {
        scheduleAutonomous();
        return;
      }
      var roll = Math.random();
      if (roll < 0.45) {
        // 好奇张望
        setState('curious');
        setEyeTracking((Math.random() > 0.5 ? 1 : -1) * 260, -80);
        window.setTimeout(function () {
          if (!hovering && !dragging) {
            resetEyeTracking();
            setState('idle');
          }
          scheduleAutonomous();
        }, 1400);
      } else if (roll < 0.8) {
        // 开心轻晃并飘出一颗小爱心
        setState('joy');
        spawnParticles(2);
        window.setTimeout(function () {
          if (!hovering && !dragging) setState('idle');
          scheduleAutonomous();
        }, 1200);
      } else {
        // 悠闲扑腾双腿
        setState('flutter');
        window.setTimeout(function () {
          if (!hovering && !dragging) setState('idle');
          scheduleAutonomous();
        }, 1600);
      }
    }, 6200 + Math.round(Math.random() * 5200));
  }

  function triggerCelebrate() {
    if (!host || host.hidden) return;
    lastInteractionAt = Date.now();
    window.clearTimeout(celebrateTimer);
    host.classList.remove('is-celebrating');
    // 触发重排以重新播放弹跳动画
    void host.offsetWidth;
    host.classList.add('is-celebrating');
    setState('jump');
    spawnParticles(5);
    celebrateTimer = window.setTimeout(function () {
      if (!host) return;
      host.classList.remove('is-celebrating');
      setState(hovering ? 'wave' : 'idle');
    }, 920);
  }

  function applySavedPosition() {
    if (!host || !savedPosition) return;
    var rect = host.getBoundingClientRect();
    var width = rect.width || 112;
    var height = rect.height || 126;
    var maxX = Math.max(VIEWPORT_MARGIN, window.innerWidth - width - VIEWPORT_MARGIN);
    var maxY = Math.max(VIEWPORT_MARGIN, window.innerHeight - height - VIEWPORT_MARGIN);
    var x = VIEWPORT_MARGIN + savedPosition.xRatio * Math.max(0, maxX - VIEWPORT_MARGIN);
    var y = VIEWPORT_MARGIN + savedPosition.yRatio * Math.max(0, maxY - VIEWPORT_MARGIN);
    host.style.right = 'auto';
    host.style.bottom = 'auto';
    host.style.left = Math.round(x) + 'px';
    host.style.top = Math.round(y) + 'px';
  }

  function currentHostPosition() {
    if (!host) return null;
    var rect = host.getBoundingClientRect();
    return normalizedPosition(rect.left, rect.top, rect.width, rect.height, window.innerWidth, window.innerHeight);
  }

  function beginDrag(event) {
    if (event.button !== undefined && event.button !== 0) return;
    var rect = host.getBoundingClientRect();
    pointerDown = { x: event.clientX, y: event.clientY, pointerId: event.pointerId };
    dragOrigin = { left: rect.left, top: rect.top };
    lastDragX = event.clientX;
    lastInteractionAt = Date.now();
    if (stage.setPointerCapture && event.pointerId !== undefined) {
      stage.setPointerCapture(event.pointerId);
    }
  }

  function moveDrag(event) {
    if (!pointerDown || pointerDown.pointerId !== event.pointerId) return;
    var dx = event.clientX - pointerDown.x;
    var dy = event.clientY - pointerDown.y;
    if (!dragging && Math.hypot(dx, dy) < DRAG_THRESHOLD) return;
    if (!dragging) {
      dragging = true;
      hovering = false;
      document.body.classList.add('dpr-momo-dragging');
      setState('drag');
    }
    event.preventDefault();
    var vx = clamp(event.clientX - lastDragX, -24, 24);
    lastDragX = event.clientX;
    if (bodySwing && !reducedMotion) {
      bodySwing.style.transform = 'rotate(' + (-vx * 0.85).toFixed(1) + 'deg)';
    }
    var rect = host.getBoundingClientRect();
    var next = normalizedPosition(
      dragOrigin.left + dx,
      dragOrigin.top + dy,
      rect.width,
      rect.height,
      window.innerWidth,
      window.innerHeight
    );
    host.style.right = 'auto';
    host.style.bottom = 'auto';
    host.style.left = Math.round(next.x) + 'px';
    host.style.top = Math.round(next.y) + 'px';
  }

  function endDrag(event) {
    if (!pointerDown || (event.pointerId !== undefined && pointerDown.pointerId !== event.pointerId)) return;
    var wasDragging = dragging;
    pointerDown = null;
    dragOrigin = null;
    dragging = false;
    document.body.classList.remove('dpr-momo-dragging');
    if (bodySwing) bodySwing.style.transform = '';
    if (stage.releasePointerCapture && event.pointerId !== undefined) {
      try { stage.releasePointerCapture(event.pointerId); } catch (_) {}
    }
    if (wasDragging) {
      var position = currentHostPosition();
      if (position) savePosition(position);
      setState('idle');
      spawnParticles(2);
    } else {
      triggerCelebrate();
    }
  }

  function cancelDrag(event) {
    if (!pointerDown || (event.pointerId !== undefined && pointerDown.pointerId !== event.pointerId)) return;
    pointerDown = null;
    dragOrigin = null;
    dragging = false;
    document.body.classList.remove('dpr-momo-dragging');
    if (bodySwing) bodySwing.style.transform = '';
    setState('idle');
  }

  function followPointer(event) {
    if (!host || host.hidden || dragging || pointerDown || reducedMotion) return;
    var rect = host.getBoundingClientRect();
    var centerX = rect.left + rect.width * 0.45;
    var centerY = rect.top + rect.height * 0.68;
    var dx = event.clientX - centerX;
    var dy = event.clientY - centerY;
    var distance = Math.hypot(dx, dy);
    if (distance > APPROACH_RADIUS * 1.4) {
      resetEyeTracking();
      if (bodySwing) bodySwing.style.transform = '';
      return;
    }
    setEyeTracking(dx, dy);
    if (bodySwing && !hovering) {
      var lean = clamp((dx / APPROACH_RADIUS) * 5.5, -5.5, 5.5);
      bodySwing.style.transform = 'rotate(' + lean.toFixed(2) + 'deg)';
    }
  }

  function mountHomeToggleSwitch() {
    var header = document.querySelector('.dpr-home-notice-card .dpr-home-panel-header');
    if (!header || header.querySelector('[data-dpr-pet-toggle]')) return;
    var visible = isPetVisible();
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'dpr-pet-switch' + (visible ? ' is-on' : '');
    btn.setAttribute('role', 'switch');
    btn.setAttribute('aria-checked', visible ? 'true' : 'false');
    btn.setAttribute('data-dpr-pet-toggle', '1');
    btn.title = visible ? '点击隐藏桌宠' : '点击显示桌宠';
    btn.innerHTML =
      '<span class="dpr-pet-switch-icon" aria-hidden="true">🎈</span>' +
      '<span class="dpr-pet-switch-label">桌宠</span>' +
      '<span class="dpr-pet-switch-track" aria-hidden="true"><span class="dpr-pet-switch-thumb"></span></span>' +
      '<span class="dpr-pet-switch-state" data-dpr-pet-toggle-state>' + (visible ? '开' : '关') + '</span>';
    btn.addEventListener('click', function () {
      setPetVisible(!isPetVisible());
    });
    header.appendChild(btn);
  }

  function observeHomeHeader() {
    mountHomeToggleSwitch();
    if (homeObserver || typeof MutationObserver !== 'function') return;
    var target = document.getElementById('main') || document.body;
    homeObserver = new MutationObserver(function () {
      mountHomeToggleSwitch();
    });
    homeObserver.observe(target, { childList: true, subtree: true });
    window.addEventListener('hashchange', function () {
      window.setTimeout(mountHomeToggleSwitch, 60);
      window.setTimeout(mountHomeToggleSwitch, 240);
    });
  }

  function makeDom() {
    host = document.createElement('div');
    host.className = 'dpr-momo-pet dpr-balloon-pet';
    host.dataset.state = 'idle';
    host.setAttribute('aria-label', '气球兔耳桌宠');

    stage = document.createElement('button');
    stage.type = 'button';
    stage.className = 'dpr-momo-stage';
    stage.setAttribute('aria-label', '和桌宠互动；点击打招呼，拖动调整位置');
    stage.title = '点击互动，拖动调整位置';

    var shadow = document.createElement('span');
    shadow.className = 'dpr-momo-shadow';
    shadow.setAttribute('aria-hidden', 'true');

    sprite = document.createElement('span');
    sprite.className = 'dpr-momo-sprite dpr-pet-svg-wrap';
    sprite.setAttribute('aria-hidden', 'true');
    sprite.innerHTML = buildPetSvgMarkup();

    particleLayer = document.createElement('span');
    particleLayer.className = 'dpr-pet-particles';
    particleLayer.setAttribute('aria-hidden', 'true');

    hideButton = document.createElement('button');
    hideButton.type = 'button';
    hideButton.className = 'dpr-momo-hide';
    hideButton.setAttribute('aria-label', '隐藏桌宠');
    hideButton.title = '隐藏桌宠（可在首页右上角开关重新开启）';
    hideButton.textContent = '×';

    stage.appendChild(shadow);
    stage.appendChild(sprite);
    stage.appendChild(particleLayer);
    host.appendChild(stage);
    host.appendChild(hideButton);
    document.body.appendChild(host);

    pupilLeft = sprite.querySelector('.dpr-pet-pupil-left');
    pupilRight = sprite.querySelector('.dpr-pet-pupil-right');
    bodySwing = sprite.querySelector('.dpr-pet-body-swing');
  }

  function bindEvents() {
    stage.addEventListener('pointerenter', function () {
      if (dragging) return;
      hovering = true;
      lastInteractionAt = Date.now();
      setState('wave');
      if (bodySwing) bodySwing.style.transform = '';
      spawnParticles(2);
    });
    stage.addEventListener('pointerleave', function () {
      if (dragging) return;
      hovering = false;
      setState('idle');
    });
    stage.addEventListener('pointerdown', beginDrag);
    stage.addEventListener('pointermove', moveDrag);
    stage.addEventListener('pointerup', endDrag);
    stage.addEventListener('pointercancel', cancelDrag);
    stage.addEventListener('keydown', function (event) {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        triggerCelebrate();
      }
    });
    hideButton.addEventListener('pointerdown', function (event) { event.stopPropagation(); });
    hideButton.addEventListener('click', function (event) {
      event.stopPropagation();
      setPetVisible(false);
    });
    document.addEventListener('pointermove', followPointer, { passive: true });
    window.addEventListener('resize', function () {
      if (savedPosition) applySavedPosition();
    });
    if (reducedMotionQuery && typeof reducedMotionQuery.addEventListener === 'function') {
      reducedMotionQuery.addEventListener('change', function (event) {
        reducedMotion = !!event.matches;
        clearTimers();
        if (!reducedMotion && isPetVisible()) {
          scheduleBlink();
          scheduleAutonomous();
        }
      });
    }
  }

  function init() {
    makeDom();
    bindEvents();
    observeHomeHeader();
    applySavedPosition();
    var visible = isPetVisible();
    host.hidden = !visible;
    syncToggleControls(visible);
    if (visible && !reducedMotion) {
      scheduleBlink();
      scheduleAutonomous();
    }
    document.dispatchEvent(new CustomEvent('dpr-momo-ready', { detail: { reducedMotion: reducedMotion, visible: visible } }));
  }

  init();
})();
