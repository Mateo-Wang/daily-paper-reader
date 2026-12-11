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
    var limitX = Number.isFinite(maxX) ? maxX : 4.6;
    var limitY = Number.isFinite(maxY) ? maxY : 3.6;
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
      '<svg class="dpr-pet-svg" viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg" role="img" aria-hidden="true">',
      '  <defs>',
      '    <radialGradient id="dpr-balloon-pink-back" cx="46%" cy="34%" r="66%">',
      '      <stop offset="0%" stop-color="#ffb8ea"/>',
      '      <stop offset="44%" stop-color="#ff5da9"/>',
      '      <stop offset="86%" stop-color="#ec3384"/>',
      '      <stop offset="100%" stop-color="#d22270"/>',
      '    </radialGradient>',
      '    <radialGradient id="dpr-balloon-pink-front" cx="58%" cy="40%" r="64%">',
      '      <stop offset="0%" stop-color="#ffc8f2"/>',
      '      <stop offset="42%" stop-color="#ff66b2"/>',
      '      <stop offset="85%" stop-color="#f23b89"/>',
      '      <stop offset="100%" stop-color="#d62473"/>',
      '    </radialGradient>',
      '    <linearGradient id="dpr-hair-pink" x1="0%" y1="0%" x2="0%" y2="100%">',
      '      <stop offset="0%" stop-color="#ffe2db"/>',
      '      <stop offset="48%" stop-color="#ffcdc2"/>',
      '      <stop offset="100%" stop-color="#f7a8a4"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-bear-fur" x1="15%" y1="0%" x2="85%" y2="100%">',
      '      <stop offset="0%" stop-color="#f2c88c"/>',
      '      <stop offset="56%" stop-color="#e5b16a"/>',
      '      <stop offset="100%" stop-color="#cc9149"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-hood-white" x1="25%" y1="0%" x2="75%" y2="100%">',
      '      <stop offset="0%" stop-color="#fffdf8"/>',
      '      <stop offset="72%" stop-color="#f8f5ed"/>',
      '      <stop offset="100%" stop-color="#dcd8cf"/>',
      '    </linearGradient>',
      '    <linearGradient id="dpr-eye-iris" x1="0%" y1="0%" x2="0%" y2="100%">',
      '      <stop offset="0%" stop-color="#8b6373"/>',
      '      <stop offset="48%" stop-color="#c396a7"/>',
      '      <stop offset="100%" stop-color="#f4ceda"/>',
      '    </linearGradient>',
      '    <radialGradient id="dpr-cheek-blush" cx="50%" cy="50%" r="50%">',
      '      <stop offset="0%" stop-color="#fbaea2" stop-opacity="0.88"/>',
      '      <stop offset="68%" stop-color="#fdcab9" stop-opacity="0.62"/>',
      '      <stop offset="100%" stop-color="#ffefd5" stop-opacity="0"/>',
      '    </radialGradient>',
      '    <filter id="dpr-pet-sticker" x="-14%" y="-10%" width="128%" height="122%">',
      '      <feMorphology in="SourceAlpha" operator="dilate" radius="5.2" result="expanded"/>',
      '      <feFlood flood-color="#ffffff" flood-opacity="0.97" result="white"/>',
      '      <feComposite in="white" in2="expanded" operator="in" result="outline"/>',
      '      <feDropShadow dx="0" dy="6" stdDeviation="5" flood-color="#3a2832" flood-opacity="0.16" result="shadow"/>',
      '      <feMerge>',
      '        <feMergeNode in="shadow"/>',
      '        <feMergeNode in="outline"/>',
      '        <feMergeNode in="SourceGraphic"/>',
      '      </feMerge>',
      '    </filter>',
      '  </defs>',
      '  <g class="dpr-pet-rig" filter="url(#dpr-pet-sticker)">',
      '    <!-- 气球系绳 -->',
      '    <g class="dpr-pet-strings" fill="none" stroke="#3c3438" stroke-width="5.2" stroke-linecap="round">',
      '      <path class="dpr-pet-string-back" d="M 193 136 Q 209 190 227 248"/>',
      '      <path class="dpr-pet-string-front" d="M 241 160 Q 240 205 237 254"/>',
      '    </g>',
      '    <!-- 后侧粉红心形气球 -->',
      '    <g class="dpr-pet-balloon-back">',
      '      <path d="M 184 136 C 136 140, 80 114, 77 67 C 75 29, 114 12, 149 29 C 159 34, 165 41, 169 47 C 175 31, 190 12, 220 14 C 255 16, 275 47, 264 82 C 252 115, 218 134, 184 136 Z" fill="url(#dpr-balloon-pink-back)" stroke="#3c3438" stroke-width="6.6" stroke-linejoin="round"/>',
      '      <!-- 气球边缘深玫红立体暗部 -->',
      '      <path d="M 88 86 C 106 118, 146 132, 182 130 C 148 122, 112 106, 88 86 Z" fill="#d4206e" opacity="0.54"/>',
      '      <!-- 左瓣柔和反光与右上大高光 -->',
      '      <ellipse cx="122" cy="39" rx="19" ry="8" transform="rotate(-14 122 39)" fill="#ffbae6" opacity="0.52"/>',
      '      <ellipse cx="218" cy="38" rx="20" ry="10.5" transform="rotate(24 218 38)" fill="#ffe4ff" opacity="0.92"/>',
      '      <ellipse cx="216" cy="37" rx="11" ry="5.2" transform="rotate(24 216 37)" fill="#ffffff" opacity="0.72"/>',
      '      <path d="M 229 43 L 246 39 M 238 56 L 252 52" fill="none" stroke="#ffe4f8" stroke-width="3.8" stroke-linecap="round" opacity="0.76"/>',
      '      <ellipse cx="242" cy="55" rx="6.5" ry="4.2" transform="rotate(28 242 55)" fill="#ffffff" opacity="0.82"/>',
      '      <path d="M 95 53 C 90 74, 97 98, 118 113" fill="none" stroke="#ffd8f3" stroke-width="5.6" stroke-linecap="round" opacity="0.9"/>',
      '      <path d="M 87 62 L 106 58 M 93 82 L 109 77 M 101 103 L 116 96 M 128 119 L 136 111 M 143 124 L 149 116 M 159 127 L 164 119" fill="none" stroke="#ffe4f7" stroke-width="4.2" stroke-linecap="round" opacity="0.88"/>',
      '      <path d="M 109 74 C 115 76, 112 84, 117 87" fill="none" stroke="#ffebfa" stroke-width="4" stroke-linecap="round" opacity="0.78"/>',
      '    </g>',
      '    <!-- 前侧粉红心形气球 -->',
      '    <g class="dpr-pet-balloon-front">',
      '      <path d="M 244 160 C 198 156, 161 124, 166 86 C 171 52, 206 42, 234 59 C 244 65, 250 72, 254 78 C 262 65, 281 55, 305 64 C 334 75, 342 108, 320 135 C 300 156, 270 163, 244 160 Z" fill="url(#dpr-balloon-pink-front)" stroke="#3c3438" stroke-width="6.6" stroke-linejoin="round"/>',
      '      <!-- 气球底部立体深玫红影 -->',
      '      <path d="M 190 130 C 215 153, 256 158, 296 146 C 262 151, 222 145, 190 130 Z" fill="#d82071" opacity="0.48"/>',
      '      <!-- 柔和发光主高光、窗格反光与手绘刻痕 -->',
      '      <ellipse cx="290" cy="96" rx="23" ry="30" transform="rotate(14 290 96)" fill="#ffd8fe" opacity="0.54"/>',
      '      <ellipse cx="294" cy="95" rx="10.5" ry="16" transform="rotate(12 294 95)" fill="#fff5ff" opacity="0.88"/>',
      '      <path d="M 288 94 L 323 94 M 317 84 C 321 94, 320 105, 315 113" fill="none" stroke="#ffe5fa" stroke-width="4.4" stroke-linecap="round" opacity="0.76"/>',
      '      <circle cx="285" cy="126" r="5.5" fill="#fff4fe" opacity="0.92"/>',
      '      <path d="M 182 83 C 179 104, 189 123, 208 136" fill="none" stroke="#ffdbf4" stroke-width="5.2" stroke-linecap="round" opacity="0.9"/>',
      '      <path d="M 175 94 L 194 92 M 183 114 L 199 109 M 196 131 L 209 124 M 216 144 L 224 136 M 298 140 L 306 133 M 312 128 L 320 122" fill="none" stroke="#ffe7f9" stroke-width="4" stroke-linecap="round" opacity="0.86"/>',
      '      <path d="M 196 104 C 202 106, 200 113, 205 116" fill="none" stroke="#ffedfa" stroke-width="3.8" stroke-linecap="round" opacity="0.8"/>',
      '    </g>',
      '    <!-- 悬浮人物主体（以背部气球挂点为支点轻摆） -->',
      '    <g class="dpr-pet-body-swing">',
      '      <!-- 毛绒熊熊后腿（上翘，还原羊羔绒手绘微起伏轮廓） -->',
      '      <g class="dpr-pet-leg-top">',
      '        <path d="M 222 258 C 216 248, 219 238, 222 230 C 216 221, 217 211, 221 203 C 221 193, 228 183, 238 179 C 244 173, 254 171, 265 170 C 276 167, 290 170, 294 180 C 298 187, 293 195, 287 200 C 290 208, 285 215, 282 222 C 284 233, 279 246, 271 258 Z" fill="url(#dpr-bear-fur)" stroke="#3c3438" stroke-width="6.2" stroke-linejoin="round"/>',
      '        <path d="M 226 244 C 225 224, 232 204, 245 186" fill="none" stroke="#c2873f" stroke-width="4.8" stroke-linecap="round" opacity="0.44"/>',
      '      </g>',
      '      <!-- 毛绒熊熊后腿（下翘，贴合原图收拢弧度） -->',
      '      <g class="dpr-pet-leg-bottom">',
      '        <path d="M 245 268 C 254 247, 268 228, 291 223 C 309 218, 326 224, 329 238 C 331 251, 323 265, 312 275 C 302 285, 287 295, 266 298 Z" fill="url(#dpr-bear-fur)" stroke="#3c3438" stroke-width="6.2" stroke-linejoin="round"/>',
      '        <path d="M 262 276 C 276 262, 294 249, 312 245" fill="none" stroke="#c2873f" stroke-width="4.4" stroke-linecap="round" opacity="0.42"/>',
      '      </g>',
      '      <!-- 熊熊连体躯干（含背部毛绒纹理点与阴影） -->',
      '      <g class="dpr-pet-torso">',
      '        <path d="M 222 308 C 248 294, 292 286, 324 292 C 333 298, 336 314, 328 330 C 316 354, 292 384, 264 402 C 242 414, 212 412, 200 392 Z" fill="url(#dpr-bear-fur)" stroke="#3c3438" stroke-width="6.2" stroke-linejoin="round"/>',
      '        <path d="M 250 388 C 278 372, 304 346, 318 318" fill="none" stroke="#b97d38" stroke-width="6.4" stroke-linecap="round" opacity="0.44"/>',
      '        <circle cx="282" cy="316" r="2.2" fill="#b47935" opacity="0.55"/>',
      '        <circle cx="294" cy="322" r="2" fill="#b47935" opacity="0.55"/>',
      '      </g>',
      '      <!-- 飘动的樱花粉多叉后马尾（4 缕锐利发梢 + 双层线条纹理） -->',
      '      <g class="dpr-pet-hair-tail">',
      '        <path d="M 254 371 C 284 355, 320 326, 349 289 C 344 309, 335 324, 354 308 C 347 325, 338 337, 353 329 C 343 351, 317 374, 274 383 C 262 385, 254 380, 254 371 Z" fill="url(#dpr-hair-pink)" stroke="#3c3438" stroke-width="5.6" stroke-linejoin="round"/>',
      '        <path d="M 264 377 C 296 371, 324 353, 344 333 C 324 345, 296 363, 264 371 Z" fill="#f39a9b" opacity="0.56"/>',
      '        <path d="M 272 369 C 300 355, 323 336, 341 312" fill="none" stroke="#fff5f1" stroke-width="4.5" stroke-linecap="round" opacity="0.88"/>',
      '        <path d="M 294 355 C 312 341, 327 324, 339 307 M 310 358 C 324 347, 336 336, 346 322" fill="none" stroke="#3c3438" stroke-width="3" stroke-linecap="round" opacity="0.72"/>',
      '      </g>',
      '      <!-- 毛绒左前爪（羊羔绒手绘微起伏边缘 + 像素对齐轮廓 + 暖焦糖暗部） -->',
      '      <g class="dpr-pet-arm-left">',
      '        <path d="M 88 380 C 76 383, 66 390, 58 397 C 50 400, 44 406, 42 412 C 35 417, 33 424, 37 431 C 37 439, 45 446, 54 447 C 64 452, 75 451, 84 446 C 92 444, 100 439, 107 433 C 115 430, 123 424, 130 417 L 122 397 Z" fill="url(#dpr-bear-fur)" stroke="#3c3438" stroke-width="6.1" stroke-linejoin="round"/>',
      '        <path d="M 46 437 C 61 447, 83 444, 106 428 C 85 437, 64 438, 46 437 Z" fill="#c2863e" opacity="0.55"/>',
      '        <ellipse cx="53" cy="436" rx="8" ry="5" transform="rotate(20 53 436)" fill="#c98e46" opacity="0.4"/>',
      '        <circle cx="48" cy="424" r="2.5" fill="#4b382c"/>',
      '        <circle cx="52" cy="431" r="2.2" fill="#4b382c"/>',
      '      </g>',
      '      <!-- 毛绒右前爪（羊羔绒微起伏边缘 + 像素锁定原图位置 + 掌心三点） -->',
      '      <g class="dpr-pet-arm-right">',
      '        <path d="M 171 413 C 162 420, 155 429, 152 438 C 145 443, 141 452, 141 460 C 136 467, 137 475, 144 480 C 151 486, 162 487, 172 485 C 181 486, 190 481, 194 473 C 201 468, 206 459, 208 450 C 215 444, 220 436, 223 427 C 231 422, 238 415, 243 407 L 208 399 Z" fill="url(#dpr-bear-fur)" stroke="#3c3438" stroke-width="6.1" stroke-linejoin="round"/>',
      '        <path d="M 146 472 C 160 483, 181 482, 193 468 C 179 476, 161 476, 146 472 Z" fill="#c2863e" opacity="0.56"/>',
      '        <ellipse cx="160" cy="463" rx="6.5" ry="10.5" transform="rotate(14 160 463)" fill="#ca8f46" opacity="0.44"/>',
      '        <circle cx="184" cy="468" r="2.6" fill="#4b382c"/>',
      '        <circle cx="190" cy="464" r="2.4" fill="#4b382c"/>',
      '        <circle cx="195" cy="459" r="2.1" fill="#4b382c"/>',
      '      </g>',
      '      <!-- 头部整体（兔耳帽 + 脸 + 樱花粉分层刘海） -->',
      '      <g class="dpr-pet-head">',
      '        <!-- 左侧竖起兔耳（高挑柔弧 + 内侧暖灰影 + 根部折痕） -->',
      '        <g class="dpr-pet-ear-left">',
      '          <path d="M 88 272 C 92 243, 114 213, 149 197 C 167 189, 187 192, 188 206 C 189 220, 168 242, 134 264 Z" fill="url(#dpr-hood-white)" stroke="#3c3438" stroke-width="6.4" stroke-linejoin="round"/>',
      '          <path d="M 99 264 C 106 242, 124 220, 149 207 C 132 226, 120 244, 114 260 Z" fill="#d2cfc7" opacity="0.76"/>',
      '          <path d="M 103 260 L 109 257" fill="none" stroke="#3c3438" stroke-width="3.6" stroke-linecap="round"/>',
      '        </g>',
      '        <!-- 白色兔耳兜帽主体（左右底端自然收进发丝后方） -->',
      '        <path class="dpr-pet-hood" d="M 50 344 C 48 294, 92 257, 158 257 C 224 257, 274 291, 276 340 C 277 359, 269 376, 254 382 L 236 374 C 234 340, 198 310, 150 310 C 98 310, 66 328, 56 350 Z" fill="url(#dpr-hood-white)" stroke="#3c3438" stroke-width="6.6" stroke-linejoin="round"/>',
      '        <!-- 兜帽左侧与右侧暖灰立体阴影 -->',
      '        <path d="M 59 328 C 62 292, 96 268, 142 264 C 106 276, 80 298, 72 326 Z" fill="#d3d0c8" opacity="0.68"/>',
      '        <path d="M 232 292 C 254 307, 266 329, 264 354 C 262 366, 256 374, 246 378 C 250 356, 246 323, 232 292 Z" fill="#ccc8bf" opacity="0.82"/>',
      '        <!-- 兜帽手绘折痕小短线 -->',
      '        <path d="M 124 270 L 130 276 M 192 276 L 196 282" fill="none" stroke="#7d7673" stroke-width="2.5" stroke-linecap="round" opacity="0.6"/>',
      '        <!-- 右侧飘扬长兔耳（含原图淡粉内耳折影与暖灰底影） -->',
      '        <g class="dpr-pet-ear-right">',
      '          <path d="M 206 280 C 244 264, 298 249, 342 250 C 356 251, 356 267, 338 280 C 313 297, 266 300, 220 295" fill="url(#dpr-hood-white)" stroke="#3c3438" stroke-width="6.4" stroke-linecap="round" stroke-linejoin="round"/>',
      '          <path d="M 234 286 C 272 288, 310 284, 334 271 C 310 275, 272 277, 234 281 Z" fill="#f7d2d7" opacity="0.76"/>',
      '          <path d="M 224 291 C 266 294, 306 290, 332 277 C 306 284, 266 285, 224 285 Z" fill="#d0ccc4" opacity="0.78"/>',
      '          <path d="M 226 287 C 260 278, 294 274, 320 270" fill="none" stroke="#3c3438" stroke-width="3.6" stroke-linecap="round"/>',
      '          <path d="M 304 282 L 318 278 M 306 288 L 316 285" fill="none" stroke="#3c3438" stroke-width="2.6" stroke-linecap="round"/>',
      '        </g>',
      '        <!-- 脸颊轮廓与双耳（R6 像素锁定：左侧秀气收颊、圆润下巴与右侧小耳） -->',
      '        <path d="M 90 372 C 90 342, 116 322, 158 322 C 202 322, 224 340, 226 372 C 236 369, 248 373, 248 383 C 248 392, 236 397, 224 395 C 213 409, 189 415, 156 415 C 123 415, 101 406, 94 391 C 88 389, 86 383, 90 377 Z" fill="#ffefd5" stroke="#3c3438" stroke-width="5.2" stroke-linejoin="round"/>',
      '        <!-- 刘海投在额头顶部的柔和暖桃阴影 -->',
      '        <path d="M 96 359 C 124 367, 174 368, 214 361 C 200 374, 174 376, 150 376 C 124 376, 104 370, 96 359 Z" fill="#eac7b8" opacity="0.62"/>',
      '        <!-- 右耳内窝暖影与手绘耳廓折线 -->',
      '        <path d="M 228 381 C 233 377, 243 378, 244 385 C 243 391, 235 392, 227 389 Z" fill="#f2d2bf" opacity="0.65"/>',
      '        <path d="M 230 382 C 235 377, 243 378, 245 383" fill="none" stroke="#3c3438" stroke-width="3.2" stroke-linecap="round"/>',
      '        <!-- 羽化水彩珊瑚粉腮红（紧贴双颊底弧，边缘自然晕染进肤色） -->',
      '        <g class="dpr-pet-blush">',
      '          <ellipse cx="106" cy="396" rx="12.5" ry="8.8" fill="url(#dpr-cheek-blush)"/>',
      '          <ellipse cx="204" cy="394" rx="17.5" ry="11" fill="url(#dpr-cheek-blush)"/>',
      '        </g>',
      '        <!-- 右眼下标志性小泪痣 -->',
      '        <circle cx="199" cy="392" r="1.5" fill="#533c3b"/>',
      '        <!-- 常态水彩感梅子紫粉大眼睛（R6 像素锁定：紧贴刘海下沿、雕塑上睫毛、水彩虹膜、右上高光 + 光标追踪） -->',
      '        <g class="dpr-pet-eyes-open">',
      '          <!-- 左眼（3/4 视角自然微收，中心 117,379.5） -->',
      '          <g transform="translate(117, 379.5)">',
      '            <!-- 眼白 + 上睫毛投下的浅灰紫眼白阴影 -->',
      '            <ellipse cx="-1" cy="0.5" rx="13.8" ry="13" fill="#fffdfd"/>',
      '            <path d="M -13.8 -5 C -7 -13.5, 8 -13.5, 12.8 -4.5 C 7 -8, -7 -8, -13.8 -5 Z" fill="#dfd3d8" opacity="0.72"/>',
      '            <!-- 柔和梅子水彩虹膜（右上高光点，无生硬黑瞳孔） -->',
      '            <g class="dpr-pet-pupil-left">',
      '              <ellipse cx="0.6" cy="1.2" rx="10.4" ry="11.4" fill="url(#dpr-eye-iris)" stroke="#59464d" stroke-width="2.7"/>',
      '              <ellipse cx="0.6" cy="6.2" rx="7.6" ry="4.5" fill="#f6d5e0" opacity="0.88"/>',
      '              <ellipse cx="0.6" cy="0.2" rx="6.6" ry="7.4" fill="#a47789" opacity="0.9"/>',
      '              <path d="M -7 -4.5 C -3 -10, 5 -10, 8.2 -4.2 C 4.5 -6.2, -3.5 -6.2, -7 -4.5 Z" fill="#7c5667" opacity="0.65"/>',
      '              <circle cx="3.2" cy="-2.8" r="2.3" fill="#ffffff"/>',
      '            </g>',
      '            <!-- 雕塑感手绘变宽上睫毛 + 左侧翘起小睫毛 -->',
      '            <path d="M -16.2 -3.2 C -11 -16.2, 6.5 -17, 13.4 -4.5 C 14.2 -3.2, 12.5 -1.2, 10.8 -2.4 C 5.5 -9.5, -6.8 -9.5, -12.6 -0.8 C -14.2 0.6, -17 -1.2, -16.2 -3.2 Z" fill="#3c3438"/>',
      '            <path d="M -15.2 -3.2 L -21.8 -8.2 M -15.8 0.2 L -20.5 -1.4" fill="none" stroke="#3c3438" stroke-width="2.7" stroke-linecap="round"/>',
      '          </g>',
      '          <!-- 右眼（靠前主视眼，中心 181,377.5，更圆润饱满） -->',
      '          <g transform="translate(181, 377.5)">',
      '            <!-- 眼白 + 上睫毛投下的浅灰紫眼白阴影 -->',
      '            <ellipse cx="-1" cy="0.5" rx="17.2" ry="14.5" fill="#fffdfd"/>',
      '            <path d="M -17.2 -5.2 C -9 -15, 10 -15, 16.2 -4.2 C 9 -8.2, -8 -8.2, -17.2 -5.2 Z" fill="#dfd3d8" opacity="0.72"/>',
      '            <!-- 柔和梅子水彩虹膜（右上高光点，无生硬黑瞳孔） -->',
      '            <g class="dpr-pet-pupil-right">',
      '              <ellipse cx="-0.2" cy="1.4" rx="13.4" ry="13.4" fill="url(#dpr-eye-iris)" stroke="#59464d" stroke-width="2.8"/>',
      '              <ellipse cx="-0.2" cy="7.2" rx="9.8" ry="5.2" fill="#f6d5e0" opacity="0.9"/>',
      '              <ellipse cx="-0.2" cy="0.2" rx="8.4" ry="8.5" fill="#a47789" opacity="0.88"/>',
      '              <path d="M -9 -5.2 C -4 -11.5, 6 -11.5, 9.8 -4.8 C 5.2 -7, -4.5 -7, -9 -5.2 Z" fill="#7c5667" opacity="0.62"/>',
      '              <circle cx="4" cy="-3" r="2.7" fill="#ffffff"/>',
      '            </g>',
      '            <!-- 雕塑感手绘变宽上睫毛 + 右侧标志性上扬眼尾 -->',
      '            <path d="M -20.8 -4.2 C -13.5 -18.8, 10.8 -18.5, 19.8 -3.5 C 22 -2.8, 25 -2.2, 26.4 -2.4 C 24.8 0.8, 20.6 1.8, 17.4 0.2 C 11 -10.2, -8.5 -11, -17.4 -1.4 C -19.2 0, -22 -2, -20.8 -4.2 Z" fill="#3c3438"/>',
      '            <path d="M 16.8 -6.8 L 22.4 -9.8" fill="none" stroke="#3c3438" stroke-width="2.6" stroke-linecap="round"/>',
      '          </g>',
      '        </g>',
      '        <!-- 眨眼/开心弯眼表情 -->',
      '        <g class="dpr-pet-eyes-happy" opacity="0" fill="none" stroke="#3c3438" stroke-width="4.8" stroke-linecap="round">',
      '          <path d="M 103 381 Q 117 367 130 381"/>',
      '          <path d="M 163 379 Q 181 365 198 379"/>',
      '        </g>',
      '        <!-- 小虎牙元气大笑嘴（R6 像素锁定：圆润宽弧紧贴下巴线 + 暖桃大舌头 + 精致小白虎牙） -->',
      '        <g class="dpr-pet-mouth-happy">',
      '          <path d="M 136 397.5 C 143 395.5, 151.5 395.5, 158.5 393.8 C 168 392.8, 176.2 399, 177.2 407.5 C 177.6 413, 169.5 415.5, 156 415.5 C 142 415.5, 133.5 411.5, 133.8 404 C 134 400.5, 134.8 398.5, 136 397.5 Z" fill="#7a524d" stroke="#3c3438" stroke-width="4" stroke-linejoin="round"/>',
      '          <path d="M 141 412.5 C 142 402.5, 152 397.5, 162.5 398 C 171.8 398.5, 176.2 403.5, 176.2 408.5 C 175.8 413, 168 415, 156 415 C 147.5 415, 142.5 414, 141 412.5 Z" fill="#fdb1a4"/>',
      '          <path d="M 158.2 394.6 C 159.4 394.2, 161.2 394.2, 162.4 394.9 L 160.8 398.2 C 160.4 398.8, 159.8 398.8, 159.4 398.1 Z" fill="#ffffff" stroke="#3c3438" stroke-width="1.8" stroke-linejoin="round"/>',
      '        </g>',
      '        <!-- 拖拽时的小惊讶嘴 -->',
      '        <ellipse class="dpr-pet-mouth-surprised" opacity="0" cx="155" cy="404" rx="7.6" ry="8.6" fill="#f79c96" stroke="#3c3438" stroke-width="4"/>',
      '        <!-- 樱花粉羽状斜刘海（R6 像素锁定：发梢轻拂眼睫上沿 + 笔触感粗细分缕墨线） -->',
      '        <g class="dpr-pet-bangs">',
      '          <!-- 左侧垂落鬓角发丝 -->',
      '          <path d="M 83 372 C 64 382, 60 399, 69 410 C 66 397, 73 387, 88 379 Z" fill="url(#dpr-hair-pink)" stroke="#3c3438" stroke-width="4.5" stroke-linejoin="round"/>',
      '          <!-- 右侧垂落鬓角发丝（贴耳弧落） -->',
      '          <path d="M 239 356 C 256 372, 260 391, 249 406 C 250 392, 245 381, 234 371 Z" fill="url(#dpr-hair-pink)" stroke="#3c3438" stroke-width="4.5" stroke-linejoin="round"/>',
      '          <!-- 主刘海羽状块面（发梢下探至 y=365..368，自然轻拂双眉与上睫毛） -->',
      '          <path d="M 48 355 C 45 326, 80 302, 142 302 C 196 302, 242 326, 251 364 C 252 371, 246 374, 238 372 C 224 368, 211 366, 196 365 C 183 364, 170 361, 163 349 C 161 360, 151 365, 138 365 C 126 365, 113 363, 102 350 C 100 362, 92 368, 83 363 C 78 360, 75 354, 73 348 C 71 362, 63 370, 52 369 C 48 365, 48 360, 48 355 Z" fill="url(#dpr-hair-pink)" stroke="#3c3438" stroke-width="5.4" stroke-linejoin="round"/>',
      '          <!-- 刘海顶部柔粉暗晕与发梢暖粉渐层 -->',
      '          <path d="M 78 313 C 114 303, 166 304, 204 317 C 168 312, 118 311, 78 313 Z" fill="#f5a5a2" opacity="0.48"/>',
      '          <path d="M 76 356 C 90 364, 104 362, 116 359 C 128 364, 146 365, 162 360 C 176 364, 198 366, 220 366" fill="none" stroke="#f09796" stroke-width="6.2" stroke-linecap="round" opacity="0.44"/>',
      '          <!-- 柔和羽状奶油发环高光（还原原图柔和块面反光） -->',
      '          <ellipse cx="101" cy="331" rx="14" ry="7.8" transform="rotate(-18 101 331)" fill="#fff5f1" opacity="0.72"/>',
      '          <ellipse cx="144" cy="326" rx="21" ry="8.5" transform="rotate(-4 144 326)" fill="#fff5f1" opacity="0.7"/>',
      '          <ellipse cx="190" cy="334" rx="16" ry="7.8" transform="rotate(20 190 334)" fill="#fff5f1" opacity="0.7"/>',
      '          <ellipse cx="220" cy="350" rx="9.5" ry="5.5" transform="rotate(36 220 350)" fill="#fff5f1" opacity="0.64"/>',
      '          <!-- 手绘笔触感刘海分缕墨楔（还原原图左密右舒、上细下实笔锋） -->',
      '          <path d="M 103 326 C 95 342, 99 358, 117 364 C 107 363, 97 356, 95 345 C 94 336, 98 329, 103 326 Z" fill="#3c3438"/>',
      '          <path d="M 163 334 C 159 349, 165 361, 182 366 C 171 366, 161 360, 159 349 C 158 342, 160 337, 163 334 Z" fill="#3c3438"/>',
      '          <path d="M 66 338 C 61 348, 62 359, 69 366 M 82 334 C 77 346, 80 357, 89 364 M 126 353 C 132 361, 141 365, 151 363 M 189 343 C 192 355, 202 363, 218 367 M 212 350 C 221 359, 232 365, 244 370" fill="none" stroke="#3c3438" stroke-width="3.3" stroke-linecap="round"/>',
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
    var offset = eyeOffset(dx, dy, 4.6, 3.6);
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

  function createToggleSwitchElement(visible) {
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
    return btn;
  }

  function mountHomeToggleSwitch() {
    var visible = isPetVisible();
    var targets = [
      document.querySelector('[data-dpr-pet-switch-slot]'),
      document.querySelector('.dpr-home-hero-actions'),
      document.querySelector('.dpr-home-notice-card .dpr-home-panel-header'),
    ];
    targets.forEach(function (container) {
      if (!container || container.querySelector('[data-dpr-pet-toggle]')) return;
      container.appendChild(createToggleSwitchElement(visible));
    });
  }

  function observeHomeHeader() {
    mountHomeToggleSwitch();
    if (homeObserver || typeof MutationObserver !== 'function') return;
    homeObserver = new MutationObserver(function () {
      mountHomeToggleSwitch();
    });
    homeObserver.observe(document.body, { childList: true, subtree: true });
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
