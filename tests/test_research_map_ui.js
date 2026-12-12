const assert = require('node:assert/strict');
const fs = require('node:fs');
const rmap = require('../app/research-map.js');

const realData = JSON.parse(fs.readFileSync('docs/research/map.json', 'utf8'));

function testRealResearchMapRenderAndFiltering() {
  const norm = rmap.normalizePayload(realData);
  assert.equal(norm.axes.length, 9);
  assert.ok(norm.total_papers >= 400);
  assert.equal(norm.latest_date, '2026-12-12');

  const html = rmap.renderMapHtml(norm, { activeAxis: 'driving', sortBy: 'latest', highOnly: false, query: '' });
  assert.ok(html.includes('研究脉络地图'));
  assert.ok(html.includes('自动驾驶与闭环规划'));
  assert.ok(html.includes('世界模型与生成动力学'));
  assert.ok(html.includes('data-rmap-axis="evaluation_science"'));
  assert.ok(html.includes('Flow Model Post-Training'));

  const topDriving = rmap.filterAxisPapers(norm, { activeAxis: 'driving', sortBy: 'score', highOnly: true, query: '' });
  assert.ok(topDriving.length > 0);
  assert.ok(topDriving.every((p) => p.score >= 8.5));
  for (let i = 1; i < topDriving.length; i++) {
    assert.ok(topDriving[i - 1].score >= topDriving[i].score);
  }

  const searched = rmap.filterAxisPapers(norm, { activeAxis: 'driving', sortBy: 'latest', highOnly: false, query: 'SWIFT' });
  assert.ok(searched.some((p) => p.title.includes('SWIFT')));

  const readme = fs.readFileSync('docs/research/README.md', 'utf8');
  assert.ok(readme.includes('data-dpr-research-map'), 'docs/research/README.md should mount interactive research map');
}

testRealResearchMapRenderAndFiltering();
console.log('research map UI tests passed');
