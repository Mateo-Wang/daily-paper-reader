const assert = require('node:assert/strict');
const fs = require('node:fs');

const pet = require('../app/momo-pet.js');
const html = fs.readFileSync('index.html', 'utf8');
const css = fs.readFileSync('app/app.css', 'utf8');
const src = fs.readFileSync('app/momo-pet.js', 'utf8');

function testDirectionAndEyeTracking() {
  assert.equal(pet.directionIndex(0, -100), 0, 'up should be direction 000');
  assert.equal(pet.directionIndex(100, 0), 4, 'right should be direction 090');
  assert.equal(pet.directionIndex(0, 100), 8, 'down should be direction 180');
  assert.equal(pet.directionIndex(-100, 0), 12, 'left should be direction 270');
  assert.equal(pet.directionIndex(0, 0), null, 'neutral vector should return null');

  assert.deepEqual(pet.eyeOffset(0, 0), { x: 0, y: 0 });
  const right = pet.eyeOffset(400, 0, 2.8, 2.2);
  assert.equal(right.x, 2.8);
  assert.equal(right.y, 0);
  const upLeft = pet.eyeOffset(-340, -340, 2.8, 2.2);
  assert.ok(upLeft.x < 0 && upLeft.y < 0);
}

function testLosslessSvgCharacterLayers() {
  const svg = pet.buildPetSvgMarkup();
  assert.ok(svg.includes('<svg class="dpr-pet-svg"'), 'pet should render a lossless inline SVG');
  assert.ok(svg.includes('dpr-pet-balloon-back'), 'SVG must include back heart balloon layer');
  assert.ok(svg.includes('dpr-pet-balloon-front'), 'SVG must include front heart balloon layer');
  assert.ok(svg.includes('dpr-pet-ear-left') && svg.includes('dpr-pet-ear-right'), 'SVG must include animated bunny ears');
  assert.ok(svg.includes('dpr-pet-pupil-left') && svg.includes('dpr-pet-pupil-right'), 'SVG must include cursor-tracking pupils');
  assert.ok(svg.includes('dpr-pet-eyes-happy'), 'SVG must include happy squint eyes for interactions');
  assert.ok(svg.includes('dpr-pet-arm-left') && svg.includes('dpr-pet-arm-right'), 'SVG must include animated bear paws');
  assert.ok(svg.includes('dpr-pet-leg-top') && svg.includes('dpr-pet-leg-bottom'), 'SVG must include animated bear legs');
  assert.ok(!src.includes('spritesheet.webp'), 'legacy owl spritesheet should no longer be referenced');
}

function testDragClampingAndPersistenceRatios() {
  assert.deepEqual(
    pet.normalizedPosition(-100, 900, 118, 134, 1280, 720),
    { x: 8, y: 578, xRatio: 0, yRatio: 1 },
  );
  const middle = pet.normalizedPosition(581, 293, 118, 134, 1280, 720);
  assert.ok(Math.abs(middle.xRatio - 0.5) < 0.01);
  assert.ok(Math.abs(middle.yRatio - 0.5) < 0.01);
}

function testToggleSwitchAndCssContract() {
  const momoLoad = html.indexOf("path: 'app/momo-pet.js'");
  const mainDeferredLoad = html.indexOf("path: 'app/chat.discussion.js'");
  assert.ok(momoLoad >= 0, 'the pet module should be loaded');
  assert.ok(momoLoad < mainDeferredLoad, 'the independent pet enhancement should be started separately');
  assert.ok(src.includes('data-dpr-pet-toggle'), 'homepage visibility toggle switch must be mounted');
  assert.ok(src.includes('window.DPRPetToggle'), 'global toggle API must be exposed');
  assert.ok(src.includes('dpr.pet.visible.v1'), 'visibility state should persist in localStorage');
  assert.match(css, /\.dpr-pet-switch/, 'homepage pet toggle switch styles must exist');
  assert.match(css, /@keyframes dpr-pet-float/, 'continuous float animation must exist');
  assert.match(css, /@media \(prefers-reduced-motion: reduce\)/, 'reduced motion must be supported');
  assert.match(css, /\.dpr-momo-pet\[hidden\]/, 'pet must support hiding cleanly');
  assert.match(css, /touch-action:\s*none/, 'dragging must be reliable on pointer devices');
}

testDirectionAndEyeTracking();
testLosslessSvgCharacterLayers();
testDragClampingAndPersistenceRatios();
testToggleSwitchAndCssContract();
console.log('balloon bunny SVG pet tests passed');
