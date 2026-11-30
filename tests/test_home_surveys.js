const assert = require('node:assert/strict');
const homeSurveys = require('../app/home-surveys.js');

const normalized = homeSurveys.normalizeIndex({
  version: 1,
  surveys: [
    { id: 's1', name: '自动驾驶世界模型综述', url: 'docs/surveys/wm.html', uploaded_at: '2026-11-30T01:00:00Z' },
    { id: 's1', name: '重复项', url: 'docs/surveys/wm.html' },
    { id: 'bad', name: '', url: 'docs/surveys/empty.html' },
  ],
});
assert.equal(normalized.length, 1);
assert.equal(normalized[0].name, '自动驾驶世界模型综述');
assert.equal(normalized[0].filename, 'wm.html');

const generated = homeSurveys.buildStoredFilename('World Model Survey 2026.html', '世界模型综述');
assert.match(generated.filename, /^world-model-survey-2026-\d{8}-\d{6}-[a-f0-9]{6}\.html$/);
assert.match(generated.id, /^survey-\d{8}-\d{6}-[a-f0-9]{6}$/);

const cnOnly = homeSurveys.buildStoredFilename('自动驾驶综述.html', '自动驾驶综述');
assert.match(cnOnly.filename, /^survey-\d{8}-\d{6}-[a-f0-9]{6}\.html$/);

console.log('home surveys tests passed');
