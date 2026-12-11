const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function testThemeCssStructureAndResponsiveTiers() {
  const css = fs.readFileSync('app/theme.css', 'utf8');
  const openBraces = (css.match(/\{/g) || []).length;
  const closeBraces = (css.match(/\}/g) || []).length;
  assert.equal(openBraces, closeBraces, 'theme.css braces must be balanced');

  // Verify all 4 unified responsive device tiers exist (iPhone 17 Pro Max 440px, iPad Mini 744/1133px, Desktop)
  assert.ok(css.includes('@media (max-width: 639px)'), 'Phone tier (<=639px) missing');
  assert.ok(css.includes('@media (min-width: 640px) and (max-width: 1023px)'), 'Tablet Portrait tier (640-1023px) missing');
  assert.ok(css.includes('@media (min-width: 1024px) and (max-width: 1365px)'), 'Tablet Landscape tier (1024-1365px) missing');
  assert.ok(css.includes('@media (min-width: 1366px)'), 'Desktop Wide tier (>=1366px) missing');

  // Verify overflow safety, iOS safe-area, and OLED dark mode
  assert.ok(css.includes('overflow-x: clip'), 'must prevent horizontal overflow');
  assert.ok(css.includes('env(safe-area-inset-top'), 'must support iOS safe-area top');
  assert.ok(css.includes('env(safe-area-inset-bottom'), 'must support iOS safe-area bottom');
  assert.ok(css.includes('body.dpr-dark'), 'must provide full dark mode palette');
  assert.ok(css.includes('.dpr-table-scroll'), 'must provide responsive table scroll container');
  assert.ok(css.includes('.katex-display'), 'must make KaTeX display formulas horizontally scrollable');
}

function testPureShellSyntaxAndIndexIntegrity() {
  const shellCode = fs.readFileSync('app/pure-shell.js', 'utf8');
  assert.doesNotThrow(() => new vm.Script(shellCode, { filename: 'app/pure-shell.js' }), 'pure-shell.js must parse cleanly');

  const html = fs.readFileSync('index.html', 'utf8');
  assert.ok(html.includes('viewport-fit=cover'), 'index.html must enable viewport-fit=cover');
  assert.ok(!html.includes('minimum=1.0'), 'index.html must not contain invalid minimum=1.0 viewport attr');
  assert.ok(!html.includes('<div id="secret-gate-overlay"'), 'index.html must not render legacy secret gate modal');

  // Verify every local app/*.js and app/*.css referenced in index.html actually exists on disk
  const paths = [...html.matchAll(/path:\s*'([^']+)'/g)].map((m) => m[1]);
  assert.ok(paths.length >= 10, 'index.html should load core assets');
  paths.forEach((assetPath) => {
    assert.ok(fs.existsSync(assetPath), `referenced asset must exist on disk: ${assetPath}`);
  });
}

function testHomepageAndSidebarCleaned() {
  const readme = fs.readFileSync('docs/README.md', 'utf8');
  assert.ok(readme.includes('dpr-home-hero'), 'homepage should render clean hero');
  assert.ok(readme.includes('data-dpr-home-surveys'), 'homepage should keep literature surveys');
  assert.ok(!readme.includes('dpr-home-frontier-card'), 'stale frontier card should be removed from homepage');
  assert.ok(!readme.includes('dpr-home-hotwords-card'), 'dead deepseek hotwords card should be removed');

  const sidebar = fs.readFileSync('docs/_sidebar.md', 'utf8');
  assert.ok(!sidebar.includes('dpr-frontier-sidebar'), 'stale frontier block should be removed from sidebar');
  assert.ok(sidebar.includes('* Daily Papers'), 'Daily Papers section must stay intact');
}

testThemeCssStructureAndResponsiveTiers();
testPureShellSyntaxAndIndexIntegrity();
testHomepageAndSidebarCleaned();
console.log('pure-shell & multi-device responsive tests passed');
