// filters.js · pixel filters. Each filter takes RGBA bytes and returns new bytes; nothing here touches a canvas.

// Pixels are RGBA bytes: [r, g, b, a, r, g, b, a, ...], like ImageData.data.
const luminance = (r, g, b) => Math.round(0.299 * r + 0.587 * g + 0.114 * b);
// A generated test image so the project needs no files: red grows left to right, green top to bottom.
function makeTestImage(width, height) {
  const data = new Uint8ClampedArray(width * height * 4);
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const i = (y * width + x) * 4;
      data[i] = Math.round((x / (width - 1)) * 255);
      data[i + 1] = Math.round((y / (height - 1)) * 255);
      data[i + 2] = 128;
      data[i + 3] = 255;
    }
  }
  return { width, height, data };
}
// The filters a pipeline can use, by name (the strategy pattern).
const FILTERS = {
  grayscale: (data) => grayscale(data),
  invert: (data) => invert(data),
  brightness: (data, amount) => brightness(data, amount),
  threshold: (data, level) => threshold(data, level),
};

// Grayscale copy.
function grayscale(data) {
  // TODO (stage 1): copy the array; for every pixel set r, g and b to luminance(r, g, b)
  return new Uint8ClampedArray(data);
}

// Inverted copy (alpha unchanged).
function invert(data) {
  // TODO (stage 1): copy; r, g, b become 255 minus themselves
  return new Uint8ClampedArray(data);
}

// Applies each step in order. steps: [{ name, amount }].
function applyPipeline(data, steps) {
  // TODO (stage 1): reduce over steps: FILTERS[step.name](data, step.amount); throw Error('Unknown filter: <name>') for a missing name
  return new Uint8ClampedArray(data);
}

// Brighter (or darker for a negative amount).
function brightness(data, amount) {
  // TODO (stage 2): copy; add amount to r, g and b (Uint8ClampedArray clamps to 0–255 for you)
  return new Uint8ClampedArray(data);
}

// Black and white at a brightness level.
function threshold(data, level = 128) {
  // TODO (stage 2): copy; each pixel becomes 255, 255, 255 when its luminance >= level, otherwise 0, 0, 0
  return new Uint8ClampedArray(data);
}

// Share of pixels in four brightness bands, as rounded percentages.
function histogram(data) {
  // TODO (stage 3): count pixels per band (luminance 0–63, 64–127, 128–191, 192–255) and return whole percentages
  return [0, 0, 0, 0];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { luminance, FILTERS, makeTestImage, grayscale, invert, applyPipeline, brightness, threshold, histogram };
}
