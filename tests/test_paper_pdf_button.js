const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const plugin = fs.readFileSync('app/docsify-plugin.js', 'utf8');
const themeCss = fs.readFileSync('app/theme.css', 'utf8');

// Extract and execute resolvePaperLinks directly from app/docsify-plugin.js
const match = plugin.match(/const resolvePaperLinks = [\s\S]*?return \{ pdfUrl, sourceUrl, isArxiv, arxivId \};\s*\};/);
assert.ok(match, 'resolvePaperLinks helper must exist in app/docsify-plugin.js');

const ctx = { URL, window: { location: { href: 'http://127.0.0.1:8765/' } } };
vm.createContext(ctx);
const resolvePaperLinks = vm.runInContext(`(${match[0].replace(/^const resolvePaperLinks = /, '').replace(/;\s*$/, '')})`, ctx);

// 1. Explicit pdf + source_url
const r1 = resolvePaperLinks({
  pdf: 'https://arxiv.org/pdf/2612.11222.pdf',
  source_url: 'https://arxiv.org/abs/2612.11222',
  paper_id: '2612.11222',
});
assert.equal(r1.pdfUrl, 'https://arxiv.org/pdf/2612.11222.pdf');
assert.equal(r1.sourceUrl, 'https://arxiv.org/abs/2612.11222');
assert.equal(r1.isArxiv, true);

// 2. Legacy note WITHOUT pdf field (only paper_id + source_url, e.g. 202612/10)
const r2 = resolvePaperLinks({
  source_url: 'https://arxiv.org/abs/2612.12009',
  paper_id: '2612.12009',
});
assert.equal(r2.pdfUrl, 'https://arxiv.org/pdf/2612.12009.pdf');
assert.equal(r2.sourceUrl, 'https://arxiv.org/abs/2612.12009');
assert.equal(r2.isArxiv, true);

// 3. Route-only fallback (neither pdf nor source_url nor paper_id)
const r3 = resolvePaperLinks({}, '202612/10/2612.13518-overdrive.md');
assert.equal(r3.pdfUrl, 'https://arxiv.org/pdf/2612.13518.pdf');
assert.equal(r3.sourceUrl, 'https://arxiv.org/abs/2612.13518');
assert.equal(r3.isArxiv, true);

// 4. Non-arXiv technical article (only source_url, no PDF)
const r4 = resolvePaperLinks({
  source_url: 'https://research.nvidia.com/labs/gear/gr00t-2/',
  paper_id: 'web-1234567890abcdef',
});
assert.equal(r4.pdfUrl, '');
assert.equal(r4.sourceUrl, 'https://research.nvidia.com/labs/gear/gr00t-2/');
assert.equal(r4.isArxiv, false);

// 5. Reject unsafe protocols
const r5 = resolvePaperLinks({
  pdf: 'javascript:alert(1)',
  source_url: 'data:text/html,evil',
});
assert.equal(r5.pdfUrl, '');
assert.equal(r5.sourceUrl, '');

// 6. The full-width details start open, with primary actions available even when closed.
const renderer = plugin.slice(plugin.indexOf('const renderPaperFromMeta ='), plugin.indexOf('// --- Docsify beforeEach'));
const render = vm.runInNewContext(renderer + '\nrenderPaperFromMeta', {
  ...ctx, resolvePaperLinks, escapeHtml: text => String(text).replaceAll('&', '&amp;'),
});
const paper = render({
  paper_id: '2612.11222', authors: 'A, B', affiliations: ['Lab A', 'Lab B'],
  tags: ['query:driving', 'keyword:generative_dynamics'], code_url: 'https://example.org/project',
});
const [actions, details] = paper.split('<details class="folio-info" open>');
assert.match(actions, /data-paper-favorite-toggle/);
assert.match(actions, /data-paper-pdf-link[^>]*>打开 PDF/);
assert.equal(paper.match(/data-paper-pdf-link/g).length, 1);
assert.doesNotMatch(paper, /data-pdf-preview-toggle/);
assert.match(details, /<summary>论文信息<\/summary>/);
assert.match(details, /<dt>作者<\/dt><dd>A, B<\/dd>/);
assert.match(details, /<dt>机构<\/dt><dd>Lab A · Lab B<\/dd>/);
assert.match(details, /Autonomous Driving.*World Models &amp; WAM/);
assert.match(details, /href="https:\/\/example.org\/project"/);
assert.match(details, /data-obsidian-connect.*data-obsidian-import disabled/);
const minimal = render({ source_url: 'https://example.org/post' });
assert.match(minimal, /打开原文/);
assert.doesNotMatch(minimal, /<dt>(机构|方向)<\/dt>/);
assert.ok(!plugin.includes('data-paper-pdf-row'), 'right metadata column should not render duplicate PDF/arXiv row');
assert.ok(themeCss.includes('body.dpr-paper-page .markdown-section .paper-hero a.dpr-pdf-download-link'), 'theme.css should enforce white text on primary accent hero Open PDF button');

console.log('paper PDF button unit tests passed (6 cases)');
