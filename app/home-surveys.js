/**
 * DPR Home Literature Surveys Reading Area
 *
 * Replaces the legacy AI Curated Topics block on the homepage with a dedicated
 * literature survey reading list. Supports uploading local HTML files with a
 * custom display name, saving them to `docs/surveys/<slug>.html` + updating
 * `docs/surveys/index.json` via either the local debug backend or GitHub
 * Contents API, and opening any survey directly via its link.
 */
(function (root, factory) {
  var api = factory(root || {});
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) {
    root.DPRHomeSurveys = api;
    api.autoInit(root);
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function (win) {
  'use strict';

  var INDEX_PATH = 'docs/surveys/index.json';
  var SURVEYS_DIR = 'docs/surveys';
  var MAX_FILE_BYTES = 20 * 1024 * 1024;
  var state = {
    surveys: [],
    loaded: false,
    loading: false,
    uploadOpen: false,
    uploading: false,
    statusText: '',
    statusTone: 'neutral',
    selectedFile: null,
    draftName: '',
    blobUrls: {},
  };

  function text(value) {
    return String(value == null ? '' : value);
  }

  function clean(value) {
    return text(value).trim();
  }

  function escapeHtml(value) {
    return text(value).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  function isLocalHost() {
    try {
      var host = clean(win.location && win.location.hostname).toLowerCase();
      return host === 'localhost' || host === '127.0.0.1' || host === '[::1]';
    } catch (e) {
      return false;
    }
  }

  function isHome() {
    var hash = text(win && win.location && win.location.hash);
    return !hash || hash === '#' || /^#\/?$/.test(hash);
  }

  function findContainer() {
    if (!win || !win.document) return null;
    return (
      win.document.querySelector('[data-dpr-home-surveys]') ||
      win.document.querySelector('[data-dpr-home-hotwords]') ||
      win.document.querySelector('.dpr-home-promo-card')
    );
  }

  function utf8ToBase64(str) {
    if (typeof Buffer !== 'undefined') return Buffer.from(String(str), 'utf8').toString('base64');
    var bytes = new TextEncoder().encode(String(str));
    var chunks = [];
    for (var i = 0; i < bytes.length; i += 0x8000) {
      chunks.push(String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)));
    }
    return win.btoa(chunks.join(''));
  }

  function base64ToUtf8(b64) {
    var compact = clean(b64).replace(/\s+/g, '');
    if (!compact) return '';
    if (typeof Buffer !== 'undefined') return Buffer.from(compact, 'base64').toString('utf8');
    var binary = win.atob(compact);
    var bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }

  function readGithubToken() {
    try {
      var secret = win.decoded_secret_private || {};
      if (secret.github && secret.github.token) return clean(secret.github.token);
    } catch (e) {}
    try {
      var raw = win.localStorage && win.localStorage.getItem('github_token_data');
      var parsed = raw ? JSON.parse(raw) : null;
      return clean(parsed && parsed.token);
    } catch (e) {
      return '';
    }
  }

  function parseGithubPagesLocation() {
    var loc = (win && win.location) || {};
    var host = clean(loc.hostname).toLowerCase();
    var match = host.match(/^([^.]+)\.github\.io$/i);
    if (!match) return null;
    var path = clean(loc.pathname).replace(/^\/+/, '');
    var repo = path.split('/')[0];
    return repo ? { owner: match[1], repo: repo } : null;
  }

  function resolveRepoContext() {
    var fromPages = parseGithubPagesLocation();
    var basePromise = fromPages
      ? Promise.resolve(fromPages)
      : win.fetch('docs/.repo-owner.json?dpr=' + Date.now(), { cache: 'no-store' })
          .then(function (res) { return res.ok ? res.json() : null; })
          .then(function (data) {
            return data && data.owner && data.repo
              ? { owner: clean(data.owner), repo: clean(data.repo) }
              : null;
          })
          .catch(function () { return null; });

    return basePromise.then(function (ctx) {
      if (!ctx || !ctx.owner || !ctx.repo) return null;
      var token = readGithubToken();
      var headers = { Accept: 'application/vnd.github+json' };
      if (token) headers.Authorization = 'Bearer ' + token;
      return win.fetch(
        'https://api.github.com/repos/' + encodeURIComponent(ctx.owner) + '/' + encodeURIComponent(ctx.repo),
        { headers: headers },
      )
        .then(function (res) { return res.ok ? res.json() : null; })
        .then(function (repo) {
          return {
            owner: ctx.owner,
            repo: ctx.repo,
            branch: clean(repo && repo.default_branch) || 'main',
          };
        })
        .catch(function () {
          return { owner: ctx.owner, repo: ctx.repo, branch: 'main' };
        });
    });
  }

  function githubHeaders(token) {
    var headers = {
      Accept: 'application/vnd.github+json',
      'X-GitHub-Api-Version': '2022-11-28',
      'Content-Type': 'application/json',
    };
    if (token) headers.Authorization = 'Bearer ' + token;
    return headers;
  }

  function contentsUrl(ctx, filePath) {
    return 'https://api.github.com/repos/' +
      encodeURIComponent(ctx.owner) + '/' +
      encodeURIComponent(ctx.repo) + '/contents/' +
      filePath.split('/').map(encodeURIComponent).join('/');
  }

  function normalizeSurvey(item) {
    if (!item || typeof item !== 'object') return null;
    var name = clean(item.name || item.title);
    var url = clean(item.url || item.path);
    if (!name || !url) return null;
    var filename = clean(item.filename) || url.split('/').pop() || '';
    return {
      id: clean(item.id) || ('survey-' + filename),
      name: name,
      filename: filename,
      original_filename: clean(item.original_filename) || filename,
      path: clean(item.path) || url,
      url: url,
      uploaded_at: clean(item.uploaded_at || item.date || ''),
    };
  }

  function normalizeIndex(raw) {
    var list = raw && Array.isArray(raw.surveys) ? raw.surveys : [];
    var seen = {};
    var surveys = [];
    list.forEach(function (item) {
      var normalized = normalizeSurvey(item);
      if (!normalized || seen[normalized.id]) return;
      seen[normalized.id] = true;
      surveys.push(normalized);
    });
    return surveys;
  }

  function buildStoredFilename(originalName, displayName) {
    var stem = clean(originalName || displayName).replace(/\.(?:html?|HTML?)$/, '');
    var slug = stem.replace(/[^a-zA-Z0-9]+/g, '-').replace(/^-+|-+$/g, '').toLowerCase().slice(0, 48) || 'survey';
    var now = new Date();
    var pad = function (n) { return String(n).padStart(2, '0'); };
    var stamp = now.getUTCFullYear() + pad(now.getUTCMonth() + 1) + pad(now.getUTCDate()) + '-' +
      pad(now.getUTCHours()) + pad(now.getUTCMinutes()) + pad(now.getUTCSeconds());
    var rand = Math.random().toString(16).slice(2, 8);
    return {
      id: 'survey-' + stamp + '-' + rand,
      filename: slug + '-' + stamp + '-' + rand + '.html',
    };
  }

  function fetchStaticIndex() {
    return win.fetch(INDEX_PATH + '?dpr=' + Date.now(), { cache: 'no-store' })
      .then(function (res) {
        if (res.status === 404) return { version: 1, updated_at: '', surveys: [] };
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(normalizeIndex);
  }

  function fetchSurveys() {
    if (isLocalHost()) {
      return win.fetch('/api/local/surveys?dpr=' + Date.now(), { cache: 'no-store' })
        .then(function (res) {
          if (!res.ok) throw new Error('local api unavailable');
          return res.json();
        })
        .then(function (payload) {
          if (!payload || !payload.ok) throw new Error('invalid local payload');
          return normalizeIndex(payload.data);
        })
        .catch(function () {
          return fetchStaticIndex();
        });
    }
    return resolveRepoContext().then(function (ctx) {
      var token = readGithubToken();
      if (!ctx || !token) return fetchStaticIndex();
      return win.fetch(
        contentsUrl(ctx, INDEX_PATH) + '?ref=' + encodeURIComponent(ctx.branch) + '&dpr=' + Date.now(),
        { headers: githubHeaders(token), cache: 'no-store' },
      )
        .then(function (res) {
          if (res.status === 404) return [];
          if (!res.ok) throw new Error('GitHub HTTP ' + res.status);
          return res.json().then(function (payload) {
            return normalizeIndex(JSON.parse(base64ToUtf8(payload.content || '{}')));
          });
        })
        .catch(function () {
          return fetchStaticIndex();
        });
    });
  }

  function uploadViaLocalApi(name, filename, content) {
    return win.fetch('/api/local/surveys', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: name, filename: filename, content: content }),
    }).then(function (res) {
      return res.json().catch(function () { return null; }).then(function (payload) {
        if (!res.ok || !payload || !payload.ok) {
          var err = new Error((payload && payload.error) || ('HTTP ' + res.status));
          err.status = res.status;
          throw err;
        }
        return {
          entry: normalizeSurvey(payload.entry),
          surveys: normalizeIndex(payload.data),
          backend: 'local',
        };
      });
    });
  }

  function uploadViaGithub(name, filename, content) {
    var token = readGithubToken();
    if (!token) {
      return Promise.reject(new Error('请先解锁 GitHub Token（或启动本地调试服务 bash scripts/local_debug.sh）后再上传。'));
    }
    return resolveRepoContext().then(function (ctx) {
      if (!ctx) throw new Error('无法识别目标 GitHub 仓库。');
      var generated = buildStoredFilename(filename, name);
      var filePath = SURVEYS_DIR + '/' + generated.filename;
      var nowIso = new Date().toISOString();
      var entry = {
        id: generated.id,
        name: name,
        filename: generated.filename,
        original_filename: filename || generated.filename,
        path: filePath,
        url: filePath,
        uploaded_at: nowIso,
      };
      return win.fetch(contentsUrl(ctx, filePath), {
        method: 'PUT',
        headers: githubHeaders(token),
        body: JSON.stringify({
          message: 'docs(surveys): upload ' + name,
          content: utf8ToBase64(content),
          branch: ctx.branch,
        }),
      }).then(function (res) {
        if (!res.ok) throw new Error('上传 HTML 文件到 GitHub 失败（HTTP ' + res.status + '）。');
        return win.fetch(
          contentsUrl(ctx, INDEX_PATH) + '?ref=' + encodeURIComponent(ctx.branch) + '&dpr=' + Date.now(),
          { headers: githubHeaders(token), cache: 'no-store' },
        );
      }).then(function (res) {
        if (res.status === 404) return { sha: '', surveys: [] };
        if (!res.ok) throw new Error('读取综述索引失败（GitHub HTTP ' + res.status + '）。');
        return res.json().then(function (payload) {
          var existing = [];
          try {
            existing = normalizeIndex(JSON.parse(base64ToUtf8(payload.content || '{}')));
          } catch (e) {}
          return { sha: clean(payload.sha), surveys: existing };
        });
      }).then(function (current) {
        var nextSurveys = [entry].concat(current.surveys);
        var nextPayload = {
          version: 1,
          updated_at: nowIso,
          surveys: nextSurveys,
        };
        var body = {
          message: 'docs(surveys): update index for ' + name,
          content: utf8ToBase64(JSON.stringify(nextPayload, null, 2) + '\n'),
          branch: ctx.branch,
        };
        if (current.sha) body.sha = current.sha;
        return win.fetch(contentsUrl(ctx, INDEX_PATH), {
          method: 'PUT',
          headers: githubHeaders(token),
          body: JSON.stringify(body),
        }).then(function (res) {
          if (!res.ok) throw new Error('更新综述索引失败（GitHub HTTP ' + res.status + '）。');
          if (typeof win.Blob === 'function' && win.URL && typeof win.URL.createObjectURL === 'function') {
            state.blobUrls[entry.id] = win.URL.createObjectURL(new win.Blob([content], { type: 'text/html;charset=utf-8' }));
          }
          return { entry: entry, surveys: nextSurveys, backend: 'github' };
        });
      });
    });
  }

  function uploadSurvey(name, filename, content) {
    var safeName = clean(name);
    if (!safeName) return Promise.reject(new Error('请填写文献综述名称。'));
    if (!clean(content)) return Promise.reject(new Error('所选 HTML 文件内容为空。'));
    if (isLocalHost()) {
      return uploadViaLocalApi(safeName, filename, content).catch(function (err) {
        if (readGithubToken()) return uploadViaGithub(safeName, filename, content);
        if (err && (err.status === 404 || err.status === 405 || err.status === 501)) {
          throw new Error('当前为纯静态本地预览，请使用 bash scripts/local_debug.sh 启动本地后端，或解锁 GitHub Token 后上传。');
        }
        throw err;
      });
    }
    return uploadViaGithub(safeName, filename, content);
  }

  function deleteSurvey(surveyId) {
    var target = state.surveys.find(function (item) { return item.id === surveyId; });
    if (!target) return Promise.resolve();
    if (isLocalHost()) {
      return win.fetch('/api/local/surveys/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: surveyId }),
      }).then(function (res) {
        return res.json().catch(function () { return null; }).then(function (payload) {
          if (!res.ok || !payload || !payload.ok) {
            throw new Error((payload && payload.error) || ('删除失败（HTTP ' + res.status + '）'));
          }
          state.surveys = normalizeIndex(payload.data);
          return state.surveys;
        });
      });
    }
    var token = readGithubToken();
    if (!token) return Promise.reject(new Error('请先解锁 GitHub Token 后再删除。'));
    return resolveRepoContext().then(function (ctx) {
      if (!ctx) throw new Error('无法识别目标 GitHub 仓库。');
      return win.fetch(
        contentsUrl(ctx, INDEX_PATH) + '?ref=' + encodeURIComponent(ctx.branch) + '&dpr=' + Date.now(),
        { headers: githubHeaders(token), cache: 'no-store' },
      ).then(function (res) {
        if (!res.ok) throw new Error('读取综述索引失败（HTTP ' + res.status + '）。');
        return res.json();
      }).then(function (payload) {
        var existing = normalizeIndex(JSON.parse(base64ToUtf8(payload.content || '{}')));
        var nextSurveys = existing.filter(function (item) { return item.id !== surveyId; });
        var nextPayload = { version: 1, updated_at: new Date().toISOString(), surveys: nextSurveys };
        return win.fetch(contentsUrl(ctx, INDEX_PATH), {
          method: 'PUT',
          headers: githubHeaders(token),
          body: JSON.stringify({
            message: 'docs(surveys): remove ' + target.name,
            content: utf8ToBase64(JSON.stringify(nextPayload, null, 2) + '\n'),
            sha: clean(payload.sha),
            branch: ctx.branch,
          }),
        }).then(function (res) {
          if (!res.ok) throw new Error('更新综述索引失败（HTTP ' + res.status + '）。');
          state.surveys = nextSurveys;
          return nextSurveys;
        });
      });
    });
  }

  function formatDate(iso) {
    var s = clean(iso);
    return s ? s.slice(0, 10) : '';
  }

  function renderPanel(container) {
    if (!container) return;
    var count = state.surveys.length;
    var subtitle = state.loading && !state.loaded
      ? '正在加载已上传的文献综述…'
      : (count ? '共 ' + count + ' 篇文献综述 · 点击名称直接跳转阅读' : '上传本地 HTML 文献综述并指定名称，形成固定跳转链接');

    var formHtml = '';
    if (state.uploadOpen) {
      var fileLabel = state.selectedFile ? state.selectedFile.name : '未选择文件（支持 .html / .htm）';
      formHtml =
        '<div class="dpr-home-surveys-uploader" data-dpr-survey-form>' +
        '<div class="dpr-home-surveys-field">' +
        '<label class="dpr-home-surveys-label" for="dpr-survey-file-input">选择本地 HTML 文件</label>' +
        '<div class="dpr-home-surveys-file-row">' +
        '<input id="dpr-survey-file-input" type="file" accept=".html,.htm,text/html" class="dpr-home-surveys-file-input" data-dpr-survey-file />' +
        '<button type="button" class="dpr-home-surveys-file-trigger" data-dpr-survey-pick-file>选择文件</button>' +
        '<span class="dpr-home-surveys-file-name" title="' + escapeHtml(fileLabel) + '">' + escapeHtml(fileLabel) + '</span>' +
        '</div></div>' +
        '<div class="dpr-home-surveys-field">' +
        '<label class="dpr-home-surveys-label" for="dpr-survey-name-input">展示名称（链接文字）</label>' +
        '<input id="dpr-survey-name-input" type="text" class="dpr-home-surveys-name-input" data-dpr-survey-name ' +
        'placeholder="例如：2026 自动驾驶世界模型与 VLA 综述" value="' + escapeHtml(state.draftName) + '" />' +
        '</div>' +
        '<div class="dpr-home-surveys-actions">' +
        '<button type="button" class="dpr-home-surveys-submit" data-dpr-survey-submit' + (state.uploading ? ' disabled' : '') + '>' +
        (state.uploading ? '上传中…' : '确认上传') + '</button>' +
        '<button type="button" class="dpr-home-surveys-cancel" data-dpr-survey-cancel' + (state.uploading ? ' disabled' : '') + '>取消</button>' +
        '</div>' +
        '</div>';
    }

    var statusHtml = state.statusText
      ? '<p class="dpr-home-surveys-status is-' + escapeHtml(state.statusTone || 'neutral') + '" role="status">' + escapeHtml(state.statusText) + '</p>'
      : '';

    var listHtml = '';
    if (count) {
      var items = state.surveys.map(function (item, index) {
        var href = state.blobUrls[item.id] || item.url;
        var num = String(index + 1).padStart(2, '0');
        var date = formatDate(item.uploaded_at);
        return (
          '<li class="dpr-home-surveys-item">' +
          '<a class="dpr-home-surveys-link" href="' + escapeHtml(href) + '" target="_blank" rel="noopener">' +
          '<span class="dpr-home-surveys-index">' + num + '</span>' +
          '<span class="dpr-home-surveys-name">' + escapeHtml(item.name) + '</span>' +
          (date ? '<span class="dpr-home-surveys-date">' + escapeHtml(date) + '</span>' : '') +
          '<span class="dpr-home-surveys-arrow" aria-hidden="true">↗</span>' +
          '</a>' +
          '<button type="button" class="dpr-home-surveys-delete" data-dpr-survey-delete="' + escapeHtml(item.id) + '" title="移除该条综述">删除</button>' +
          '</li>'
        );
      }).join('');
      listHtml = '<ul class="dpr-home-surveys-list" aria-label="已上传的文献综述列表">' + items + '</ul>';
    } else if (!state.loading) {
      listHtml =
        '<div class="dpr-home-surveys-empty">' +
        '<strong>暂无上传的文献综述</strong>' +
        '<span>点击右上角「+ 上传 HTML」选择本地 HTML 文件并指定展示名称，上传后即可直接点击跳转阅读。</span>' +
        '</div>';
    }

    container.classList.remove('dpr-home-promo-card', 'dpr-home-hotwords-card');
    container.classList.add('dpr-home-surveys-card', 'dpr-home-panel');
    container.setAttribute('data-dpr-home-surveys', '');
    container.innerHTML =
      '<div class="dpr-home-panel-header">' +
      '<div>' +
      '<p class="dpr-home-surveys-eyebrow">LITERATURE SURVEYS</p>' +
      '<h3 class="dpr-home-surveys-title">文献综述阅读区</h3>' +
      '<p class="dpr-home-surveys-range">' + escapeHtml(subtitle) + '</p>' +
      '</div>' +
      '<button type="button" class="dpr-home-surveys-upload-btn" data-dpr-survey-toggle-upload aria-expanded="' +
      (state.uploadOpen ? 'true' : 'false') + '">' +
      (state.uploadOpen ? '收起上传' : '+ 上传 HTML') +
      '</button>' +
      '</div>' +
      formHtml +
      statusHtml +
      listHtml;
  }

  function refresh() {
    if (!isHome()) return Promise.resolve(null);
    var container = findContainer();
    if (!container) return Promise.resolve(null);
    state.loading = true;
    renderPanel(container);
    return fetchSurveys()
      .then(function (surveys) {
        state.surveys = surveys;
        state.loaded = true;
        return surveys;
      })
      .catch(function () {
        state.loaded = true;
        return state.surveys;
      })
      .finally(function () {
        state.loading = false;
        renderPanel(findContainer());
      });
  }

  function handleFileSelect(file) {
    if (!file) return;
    if (!/\.html?$/i.test(file.name) && file.type && file.type.indexOf('html') === -1) {
      state.statusText = '请选择 .html 或 .htm 格式的文件。';
      state.statusTone = 'error';
      renderPanel(findContainer());
      return;
    }
    if (file.size > MAX_FILE_BYTES) {
      state.statusText = 'HTML 文件超过 20MB 限制，请压缩后再上传。';
      state.statusTone = 'error';
      renderPanel(findContainer());
      return;
    }
    state.selectedFile = file;
    if (!clean(state.draftName)) {
      state.draftName = file.name.replace(/\.(?:html?|HTML?)$/, '');
    }
    state.statusText = '';
    state.statusTone = 'neutral';
    renderPanel(findContainer());
  }

  function handleUploadSubmit() {
    var container = findContainer();
    var nameInput = container && container.querySelector('[data-dpr-survey-name]');
    if (nameInput) state.draftName = nameInput.value;
    var name = clean(state.draftName);
    if (!state.selectedFile) {
      state.statusText = '请先选择一个本地 HTML 文件。';
      state.statusTone = 'error';
      renderPanel(container);
      return;
    }
    if (!name) {
      state.statusText = '请填写该综述的展示名称。';
      state.statusTone = 'error';
      renderPanel(container);
      return;
    }
    state.uploading = true;
    state.statusText = '正在读取并保存 HTML 综述…';
    state.statusTone = 'neutral';
    renderPanel(container);

    var file = state.selectedFile;
    var readPromise = typeof file.text === 'function'
      ? file.text()
      : new Promise(function (resolve, reject) {
          var reader = new win.FileReader();
          reader.onload = function () { resolve(String(reader.result || '')); };
          reader.onerror = function () { reject(new Error('读取本地文件失败。')); };
          reader.readAsText(file, 'utf-8');
        });

    readPromise
      .then(function (htmlContent) {
        return uploadSurvey(name, file.name, htmlContent);
      })
      .then(function (result) {
        state.surveys = result.surveys;
        state.selectedFile = null;
        state.draftName = '';
        state.uploadOpen = false;
        state.statusTone = 'success';
        state.statusText = result.backend === 'github'
          ? '已上传至仓库（' + result.entry.path + '），现在即可点击阅读。'
          : '已保存至 ' + result.entry.path + '，现在即可点击阅读。';
      })
      .catch(function (err) {
        state.statusTone = 'error';
        state.statusText = (err && err.message) || '上传失败，请稍后重试。';
      })
      .finally(function () {
        state.uploading = false;
        renderPanel(findContainer());
      });
  }

  function autoInit(w) {
    if (!w || !w.document || w.__dprHomeSurveysInit) return;
    w.__dprHomeSurveysInit = true;

    w.document.addEventListener('click', function (event) {
      var toggle = event.target && event.target.closest && event.target.closest('[data-dpr-survey-toggle-upload]');
      if (toggle) {
        event.preventDefault();
        state.uploadOpen = !state.uploadOpen;
        if (!state.uploadOpen) {
          state.statusText = '';
          state.selectedFile = null;
          state.draftName = '';
        }
        renderPanel(findContainer());
        return;
      }

      var pickBtn = event.target && event.target.closest && event.target.closest('[data-dpr-survey-pick-file]');
      if (pickBtn) {
        event.preventDefault();
        var container = findContainer();
        var input = container && container.querySelector('[data-dpr-survey-file]');
        if (input) input.click();
        return;
      }

      var cancelBtn = event.target && event.target.closest && event.target.closest('[data-dpr-survey-cancel]');
      if (cancelBtn) {
        event.preventDefault();
        state.uploadOpen = false;
        state.selectedFile = null;
        state.draftName = '';
        state.statusText = '';
        renderPanel(findContainer());
        return;
      }

      var submitBtn = event.target && event.target.closest && event.target.closest('[data-dpr-survey-submit]');
      if (submitBtn) {
        event.preventDefault();
        handleUploadSubmit();
        return;
      }

      var deleteBtn = event.target && event.target.closest && event.target.closest('[data-dpr-survey-delete]');
      if (deleteBtn) {
        event.preventDefault();
        var id = deleteBtn.getAttribute('data-dpr-survey-delete');
        var target = state.surveys.find(function (item) { return item.id === id; });
        if (!target) return;
        if (typeof w.confirm === 'function' && !w.confirm('确认移除文献综述「' + target.name + '」？')) return;
        state.statusText = '正在移除…';
        state.statusTone = 'neutral';
        renderPanel(findContainer());
        deleteSurvey(id)
          .then(function () {
            state.statusText = '已移除「' + target.name + '」。';
            state.statusTone = 'success';
          })
          .catch(function (err) {
            state.statusText = (err && err.message) || '删除失败。';
            state.statusTone = 'error';
          })
          .finally(function () {
            renderPanel(findContainer());
          });
      }
    });

    w.document.addEventListener('change', function (event) {
      var target = event.target;
      if (target && target.matches && target.matches('[data-dpr-survey-file]')) {
        var file = target.files && target.files[0];
        handleFileSelect(file);
      }
    });

    w.document.addEventListener('input', function (event) {
      var target = event.target;
      if (target && target.matches && target.matches('[data-dpr-survey-name]')) {
        state.draftName = target.value;
      }
    });

    w.document.addEventListener('dpr-docsify-ready', function () { refresh(); });
    w.addEventListener('hashchange', function () {
      w.setTimeout(function () { refresh(); }, 0);
    });
    w.setTimeout(function () { refresh(); }, 0);
  }

  return {
    normalizeSurvey: normalizeSurvey,
    normalizeIndex: normalizeIndex,
    buildStoredFilename: buildStoredFilename,
    refresh: refresh,
    uploadSurvey: uploadSurvey,
    deleteSurvey: deleteSurvey,
    autoInit: autoInit,
  };
});
