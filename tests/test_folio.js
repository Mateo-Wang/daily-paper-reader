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
assert.equal(matches({ ...rows[0], note: '待复现' }, '待复现 jepa'), false);
assert.equal(matches(rows[1], 'jepa 导航'), false);
assert.deepEqual(dailyRows({}), []);

const merged = searchRows({ papers: [{ ...rows[0], route, id: 'read' }] }, {
  days: [{ date: '2026-12-19', items: [
    { id: 'candidate', url: 'https://arxiv.org/abs/123', tag: 'VLA' },
    { id: 'read', url: 'https://arxiv.org/abs/456' },
    { id: 'invalid', url: 'javascript:alert(1)' },
  ] }],
});
assert.equal(merged.length, 2);
assert.ok(matches(merged[0], '候选 vla'));
assert.ok(matches(merged[1], 'jepa dynamics'));
assert.equal(searchRows(null, null).length, 0);

const { related, personalized, searchScore } = require('../app/folio.js');
const method = { route, id: 'a', title: 'Flow-Matching for Autonomous Driving', axes: ['driving', 'action_realtime'],
  authors: 'Alice Zou', affiliations: 'Tongji University（同济大学）', title_zh: '测试用中文题名', tags: ['Driving'] };
assert.ok(matches(method, '自动驾驶 同济大学 zou 流匹配'));
assert.ok(matches(method, '中文题名'));
assert.ok(matches({ title: 'Vision–Language–Action policies' }, 'VLA'));
assert.ok(matches({ title: '闭环规划' }, 'closed-loop'));
assert.ok(!matches({ title: 'World models' }, 'rl'));
assert.ok(searchScore(method, '流匹配') > searchScore({ summary: 'flow matching' }, '流匹配'));
const neighbor = { ...method, id: 'b', route: route + '-b', title: 'Closed Loop Flow Matching', score: 8.3 };
const unrelated = { ...neighbor, id: 'c', title: 'Driving without labels' };
const robot = { ...neighbor, id: 'd', axes: ['robotics', 'action_realtime'] };
const references = related(method, [method, neighbor, unrelated, robot, { ...neighbor, id: 'e', external_only: true }]);
assert.equal(references.length, 1);
assert.equal(references[0].paper.id, 'b');
assert.equal(references[0].reason, '流匹配');
assert.equal(related(method, Array.from({ length: 6 }, (_, i) => ({ ...neighbor, id: String(i) }))).length, 3);
const external = searchRows({ papers: [{ ...method, external_only: true, pdf_url: 'https://arxiv.org/pdf/1706.03762' }] });
assert.equal(external[0].route, '');
assert.equal(searchRows({ papers: [{ ...method, external_only: true, pdf_url: 'javascript:bad' }] }).length, 0);

const slate = [
  { route: 'one', tags: ['Robots'], score: 8.8, priority: true },
  { route: 'two', tags: ['Driving'], score: 8.7, priority: true },
  { route: 'three', tags: ['Driving'], score: 8.6, priority: false },
];
const reorder = (records, favorites = [], items = slate) =>
  personalized(items, [method], records, new Set(favorites)).map(p => p.route);
assert.deepEqual(reorder({ [route]: { visits: 1 } }), ['one', 'two', 'three']);
assert.deepEqual(reorder({ [route]: { visits: 2 } }), ['two', 'one', 'three']);
assert.deepEqual(reorder({ [route]: { saved: true } }), ['two', 'one', 'three']);
assert.deepEqual(reorder({}, [route]), ['two', 'one', 'three']);
assert.deepEqual(reorder({}, [route], [slate[0], slate[2]]), ['one', 'three']);
assert.deepEqual(reorder({}, [route], [{ ...slate[0], score: 9.6 }, slate[1]]), ['one', 'two']);
assert.equal(slate[0].score, 8.8);
assert.equal(slate[0].route, 'one');
assert.equal(matches({ title: 'Video generation', tags: ['World Models & WAM'] }, '世界动作模型'), false);
assert.ok(matches({ title: 'World Action Models', tags: ['World Models & WAM'] }, '世界动作模型'));
assert.deepEqual(reorder({}, ['arxiv:a']), ['two', 'one', 'three']);
