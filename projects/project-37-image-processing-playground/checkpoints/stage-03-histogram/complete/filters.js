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
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    const v = luminance(out[i], out[i + 1], out[i + 2]);
    out[i] = out[i + 1] = out[i + 2] = v;
  }
  return out;
}

// Inverted copy (alpha unchanged).
function invert(data) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    out[i] = 255 - out[i];
    out[i + 1] = 255 - out[i + 1];
    out[i + 2] = 255 - out[i + 2];
  }
  return out;
}

// Applies each step in order. steps: [{ name, amount }].
function applyPipeline(data, steps) {
  return steps.reduce((current, step) => {
    const filter = FILTERS[step.name];
    if (!filter) throw new Error("Unknown filter: " + step.name);
    return filter(current, step.amount);
  }, new Uint8ClampedArray(data));
}

// Brighter (or darker for a negative amount).
function brightness(data, amount) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    out[i] += amount;
    out[i + 1] += amount;
    out[i + 2] += amount;
  }
  return out;
}

// Black and white at a brightness level.
function threshold(data, level = 128) {
  const out = new Uint8ClampedArray(data);
  for (let i = 0; i < out.length; i += 4) {
    const v = luminance(out[i], out[i + 1], out[i + 2]) >= level ? 255 : 0;
    out[i] = out[i + 1] = out[i + 2] = v;
  }
  return out;
}

// Share of pixels in four brightness bands, as rounded percentages.
function histogram(data) {
  const counts = [0, 0, 0, 0];
  for (let i = 0; i < data.length; i += 4) counts[Math.min(3, Math.floor(luminance(data[i], data[i + 1], data[i + 2]) / 64))]++;
  const total = data.length / 4 || 1;
  return counts.map((c) => Math.round((c / total) * 100));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { luminance, FILTERS, makeTestImage, grayscale, invert, applyPipeline, brightness, threshold, histogram };
}
