const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const handlers = {};
const route = '202612/19/2612.27831-jepa-sim';
let stored = JSON.stringify({ [route]: { saved: true, note: 'legacy text' } });
let root, respond;
const element = (children = {}) => ({
  isConnected: true,
  querySelector: selector => children[selector] || null,
  querySelectorAll: () => [],
  addEventListener() {},
  insertAdjacentHTML() {},
  removeAttribute() {},
  append(child) { child.parentElement = this; },
  before(child) { this.previous = child; },
  after(child) { this.next = child; },
  remove() { this.isConnected = false; },
});
const document = {
  body: { classList: { toggle() {}, contains: () => false } },
  addEventListener(name, fn) { handlers[name] = fn; },
  querySelector: selector => selector === '.markdown-section' ? root : null,
  createElement: () => element({
    '.folio-report': element(), '.folio-filter': element(), '.folio-list': element(),
    '.folio-brief': element(), '.folio-stats': element(),
  }),
};
vm.runInNewContext(fs.readFileSync('app/folio.js', 'utf8'), {
  document, window: {}, location: { hash: '#/' },
  localStorage: { getItem: () => stored, setItem: (_, data) => { stored = data; } },
  fetch(path) {
    if (!path.endsWith('_daily_state.json')) return Promise.resolve({ ok: false });
    return new Promise(resolve => { respond = resolve; });
  },
});
const navigate = detail => handlers['dpr-route-rendered']({ detail });

function home(revision) {
  const grid = element({
    '.dpr-home-dashboard-kicker': { textContent: '2026-12-19' },
    '.dpr-home-dashboard-meta': { textContent: revision },
  });
  const hero = element();
  root = element({ '.dpr-home-dashboard-grid': grid, '.dpr-home-hero': hero });
  navigate({ isHomePage: true });
  // Even while the JSON request is unresolved, only the new layout is mounted.
  assert.equal(hero.isConnected, false);
  assert.match(grid.previous.innerHTML, /今日研读/);
  assert.equal(grid.parentElement, grid.previous.querySelector('.folio-report'));
  return grid.previous;
}

(async () => {
  const first = home('morning');
  respond({ ok: true, json: () => ({ date: '20261219', papers: [{ route, title: 'JEPA-SIM' }] }) });
  await new Promise(resolve => setImmediate(resolve));
  assert.match(first.querySelector('.folio-list').innerHTML, /JEPA-SIM/);
  first.remove();

  const info = element();
  root = element({ '.paper-hero': element(), '.paper-meta-row': info });
  navigate({ isPaperPage: true, paperId: route });
  assert.equal(info.parentElement.open, true);
  assert.doesNotMatch(info.parentElement.next.innerHTML, /笔记|摘录/);
  assert.match(info.parentElement.next.innerHTML, /移出稍后读/);
  assert.equal(JSON.parse(stored)[route].note, 'legacy text');

  const back = home('morning');
  assert.match(back.querySelector('.folio-list').innerHTML, /JEPA-SIM/);
  back.remove();
  respond({ ok: false });
  const updated = home('evening');
  assert.equal(updated.querySelector('.folio-list').innerHTML, undefined);
  respond({ ok: false });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(updated.querySelector('.folio-brief').open, true);
})().catch(error => { console.error(error); process.exitCode = 1; });
