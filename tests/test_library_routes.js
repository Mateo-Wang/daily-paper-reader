const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

async function checkRoute(file, selector, expected) {
  let mounted = false;
  let requests = 0;
  let renders = 0;
  let html;
  const listeners = {};
  const panel = {
    dataset: {},
    addEventListener() {},
    set innerHTML(value) { html = value; renders++; },
  };
  const context = {
    document: {
      addEventListener(name, handler) { listeners[name] = handler; },
      querySelector(query) { return mounted && query === selector ? panel : null; },
    },
    async fetch() {
      requests++;
      return { ok: true, json: async () => ({ days: [], axes: [], papers: [] }) };
    },
  };
  vm.runInNewContext(fs.readFileSync(file, 'utf8'), context);
  const navigate = listeners['dpr-route-rendered'];
  navigate();
  assert.equal(requests, 0, 'home should not fetch a hidden collection');
  mounted = true;
  navigate();
  await new Promise(resolve => setImmediate(resolve));
  assert.match(html, expected);
  const initial = renders;
  mounted = false;
  navigate();
  mounted = true;
  navigate();
  assert.equal(requests, 1, 'returning to the library should reuse loaded data');
  assert.equal(renders, initial + 1, 'returning to the page should render only once');
}

Promise.all([
  checkRoute('app/candidates-watchlist.js', '[data-dpr-candidates-page]', /按日期筛选/),
  checkRoute('app/research-map.js', '[data-dpr-research-map]', /研究脉络地图/),
]).catch(error => { console.error(error); process.exitCode = 1; });
