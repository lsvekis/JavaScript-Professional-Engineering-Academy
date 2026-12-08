// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/filters.js")));
const { FILTERS, applyPipeline, brightness, grayscale, histogram, invert, luminance, makeTestImage, threshold } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Grayscale keeps alpha", () => {
  same(Array.from(grayscale(new Uint8ClampedArray([255, 0, 0, 255, 0, 0, 255, 128]))), [76, 76, 76, 255, 29, 29, 29, 128]);
});
test("Stage 1: Invert returns a copy", () => {
  same((() => { const d = new Uint8ClampedArray([10, 20, 30, 255]); return [Array.from(invert(d)), Array.from(d)]; })(), [[245, 235, 225, 255], [10, 20, 30, 255]]);
});
test("Stage 1: A pipeline runs steps in order", () => {
  same([Array.from(applyPipeline(new Uint8ClampedArray([255, 0, 0, 255]), [{ name: 'grayscale' }, { name: 'invert' }])), (() => { try { applyPipeline(new Uint8ClampedArray(4), [{ name: 'blur' }]); } catch (e) { return e.message; } })()], [[179, 179, 179, 255], "Unknown filter: blur"]);
});
test("Stage 2: Brightness clamps", () => {
  same([Array.from(brightness(new Uint8ClampedArray([250, 100, 0, 255]), 10)), Array.from(brightness(new Uint8ClampedArray([250, 100, 0, 255]), -20))], [[255, 110, 10, 255], [230, 80, 0, 255]]);
});
test("Stage 2: Threshold", () => {
  same(Array.from(threshold(new Uint8ClampedArray([200, 200, 200, 255, 10, 10, 10, 255]), 128)), [255, 255, 255, 255, 0, 0, 0, 255]);
});
test("Stage 3: Histogram bands", () => {
  same([histogram(new Uint8ClampedArray([0, 0, 0, 255, 255, 255, 255, 255, 100, 100, 100, 255, 255, 255, 255, 255])), histogram(makeTestImage(64, 48).data)], [[25, 25, 0, 50], [11, 39, 39, 11]]);
});
