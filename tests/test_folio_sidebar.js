const assert = require('node:assert/strict');

let mobile = false;
const stored = new Map();
const events = [];
const classes = () => ({
  values: new Set(),
  remove(name) { this.values.delete(name); },
  toggle(name, on) { if (on) this.values.add(name); else this.remove(name); },
});
const button = { setAttribute(key, value) { this[key] = value; } };
const root = { classList: classes(), querySelector: () => button };
global.document = {
  readyState: 'loading',
  addEventListener() {},
  querySelector: () => root,
  body: { classList: classes() },
  dispatchEvent(event) { events.push(event.type); },
};
global.window = {
  matchMedia: () => ({ matches: mobile }),
  localStorage: { setItem(key, value) { stored.set(key, value); } },
};
const sidebar = require('../app/dpr-sidebar.js').__test;
assert.equal(sidebar.syncResponsiveSidebarMode(), true);
assert.equal(button['aria-label'], '展开侧边栏');
assert.equal(sidebar.toggleSidebarCollapsed(), false);
assert.equal(stored.get('folio.sidebar.collapsed'), '0');
assert.equal(sidebar.syncResponsiveSidebarMode(), false);
assert.equal(sidebar.toggleSidebarCollapsed(), true);
mobile = true;
assert.equal(sidebar.syncResponsiveSidebarMode(), false);
assert.equal(stored.get('folio.sidebar.collapsed'), '1');
mobile = false;
assert.equal(sidebar.syncResponsiveSidebarMode(), true);
assert.ok(document.body.classList.values.has('dpr-sidebar-v2-collapsed'));
assert.ok(sidebar.renderSidebarFooterControls(false).includes('data-sidebar-settings'));
sidebar.openSettingsPanel();
assert.deepEqual(events, ['dpr-reading-settings']);
