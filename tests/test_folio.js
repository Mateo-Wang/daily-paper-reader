const assert = require('node:assert/strict');
const { dailyRows, matches, localRoute, searchRows } = require('../app/folio.js');

const route = '202612/19/2612.12345-paper';
assert.ok(localRoute(route));
assert.ok(localRoute('conference/iclr2026/paper'));
for (const bad of ['https://example.org', '202612/19/../bad', undefined, '#/research/README']) {
  assert.equal(localRoute(bad), false);
}

const paper = { route, title: 'V-JEPA 2', tags: [{ label: 'Dynamics' }], score: 9, evidence: '视频预测' };
const rows = dailyRows({ papers: [paper, { ...paper, route: route + '-2', score: 8,
  intake_tier: 'priority_reading', priority_rank: 1 }, { route: 'bad' }] });
assert.equal(rows.length, 2);
assert.equal(rows[0].route, route + '-2');
assert.ok(matches(rows[1], '  jepa   DYNAMICS 视频'));
assert.ok(matches({ ...rows[0], note: '待复现' }, '待复现 jepa'));
assert.equal(matches(rows[1], 'jepa 导航'), false);
assert.deepEqual(dailyRows({}), []);

const merged = searchRows({ papers: [{ ...rows[0], route, id: 'read' }] }, {
  days: [{ date: '2026-12-19', items: [
    { id: 'candidate', url: 'https://arxiv.org/abs/123', tag: 'VLA' },
    { id: 'read', url: 'https://arxiv.org/abs/456' },
    { id: 'invalid', url: 'javascript:alert(1)' },
  ] }],
}, { [route]: { note: '复现' } });
assert.equal(merged.length, 2);
assert.ok(matches(merged[0], '候选 vla'));
assert.ok(matches(merged[1], '复现'));
assert.equal(searchRows(null, null, {}).length, 0);
