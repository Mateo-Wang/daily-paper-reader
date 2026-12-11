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

// 6. Verify single hero Open PDF button & removal of preview / right-column duplicate rows
const heroSection = plugin.slice(
  plugin.indexOf("lines.push('<div class=\"paper-hero-actions\">');"),
  plugin.indexOf("lines.push('</header>');"),
);
assert.ok(heroSection.includes('class="dpr-pdf-download-link"'), 'hero should keep the single Open PDF button');
assert.ok(heroSection.includes('打开 PDF'), 'hero button should be labeled 打开 PDF');
assert.ok(!heroSection.includes('data-pdf-preview-toggle'), 'hero should not render the redundant PDF preview button');
assert.ok(!plugin.includes('data-paper-pdf-row'), 'right metadata column should not render duplicate PDF/arXiv row');
assert.ok(themeCss.includes('body.dpr-paper-page .markdown-section .paper-hero a.dpr-pdf-download-link'), 'theme.css should enforce white text on primary accent hero Open PDF button');

console.log('paper PDF button unit tests passed (6 cases)');
