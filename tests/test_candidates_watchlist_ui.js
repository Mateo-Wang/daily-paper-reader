const assert = require('node:assert/strict');
const fs = require('node:fs');
const watchlist = require('../app/candidates-watchlist.js');

const sample = {
  updated_at: '2026-12-12 05:30:00 UTC',
  days: [
    {
      date: '2026-12-12',
      items: [
        {
          id: '2612.07204',
          title: 'CS-WAM: Conformal Safety-Shielded Latent World-Action Models',
          summary: '把共形预测安全护盾引入潜空间世界动作模型，提供概率安全边界。',
          url: 'https://arxiv.org/pdf/2612.07204',
          tag: 'Autonomous Driving',
        },
        {
          id: '2612.09718',
          title: 'DexWAM: Learning General Dexterous World Action Model',
          summary: '用第一视角人类视频训出通用灵巧手世界动作模型。',
          url: 'https://arxiv.org/pdf/2612.09718',
          tag: 'Embodied Robotics',
        },
      ],
    },
    {
      date: '2026-12-11',
      items: [
        {
          id: '2612.15177',
          title: 'Atom-0.5: Continual Pretraining of World Action Models',
          summary: '基于人类视频持续预训练世界动作模型，提升泛化操控能力。',
          url: 'https://arxiv.org/pdf/2612.15177',
          tag: 'World Models & WAM',
        },
      ],
    },
  ],
};

function testHomeCardAndPageRender() {
  const norm = watchlist.normalizePayload(sample);
  assert.equal(norm.total_count, 3);
  assert.equal(norm.day_count, 2);

  const homeHtml = watchlist.renderHomeCardHtml(norm);
  assert.ok(homeHtml.includes('高质量候选'));
  assert.ok(homeHtml.includes('href="#/candidates/README"'));
  assert.ok(homeHtml.includes('CS-WAM'));
  assert.ok(homeHtml.includes('target="_blank"'));

  const pageHtml = watchlist.renderPageHtml(norm, { selectedDate: 'all', selectedTag: 'all', query: '' });
  assert.ok(pageHtml.includes('2026-12-12'));
  assert.ok(pageHtml.includes('2026-12-11'));
  assert.ok(pageHtml.includes('href="https://arxiv.org/pdf/2612.07204"'));

  const selected = watchlist.renderPageHtml(norm, { selectedDate: '2026-12-11', selectedTag: 'World Models & WAM' });
  assert.equal((selected.match(/<select /g) || []).length, 2);
  assert.ok(selected.includes('value="2026-12-11" selected'));
  assert.ok(selected.includes('value="World Models &amp; WAM" selected'));
  assert.ok(!selected.includes('CS-WAM'));

  const filtered = watchlist.filterDays(norm, { query: '共形', selectedDate: 'all', selectedTag: 'all' });
  assert.equal(filtered.total, 1);
  assert.equal(filtered.days[0].items[0].id, '2612.07204');

  const byTag = watchlist.filterDays(norm, { query: '', selectedDate: 'all', selectedTag: 'Embodied Robotics' });
  assert.equal(byTag.total, 1);
  assert.equal(byTag.days[0].items[0].id, '2612.09718');
}

function testWatchlistIsIsolatedFromSidebar() {
  const sidebar = fs.readFileSync('docs/_sidebar.md', 'utf8');
  assert.ok(!sidebar.includes('/candidates/'), 'candidates watchlist must NEVER be added to docs/_sidebar.md');

  const homeMd = fs.readFileSync('docs/README.md', 'utf8');
  assert.ok(homeMd.includes('data-dpr-home-candidates'), 'homepage must mount the candidates entry card');
  assert.ok(homeMd.includes('#/candidates/README'), 'homepage must link to the dedicated candidates page');

  const themeCss = fs.readFileSync('app/theme.css', 'utf8');
  assert.ok(
    themeCss.includes('grid-template-rows: auto !important;'),
    'dashboard grid must use auto rows so merging to 2 cards never leaves an empty ghost row',
  );
}

testHomeCardAndPageRender();
testWatchlistIsIsolatedFromSidebar();
console.log('candidates watchlist UI tests passed');
