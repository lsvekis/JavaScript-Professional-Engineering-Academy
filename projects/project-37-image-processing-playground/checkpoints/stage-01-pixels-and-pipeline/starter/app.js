// app.js · paints the images, reads the controls, inspects pixels and draws the histogram. You write this file.

const $ = (id) => document.querySelector("#" + id);
const W = 64;
const H = 48;
const srcCtx = $("source").getContext("2d", { willReadFrequently: true });
const outCtx = $("output").getContext("2d", { willReadFrequently: true });
let source = makeTestImage(W, H);
let output = source.data;
// Paints RGBA bytes onto a canvas.
function paint(ctx, data) {
  ctx.putImageData(new ImageData(new Uint8ClampedArray(data), W, H), 0, 0);
}
// Loads a chosen picture, scaled to 64 × 48 (provided).
$("file").addEventListener("change", async () => {
  const file = $("file").files[0];
  if (!file) return;
  const bitmap = await createImageBitmap(file);
  srcCtx.drawImage(bitmap, 0, 0, W, H);
  source = { width: W, height: H, data: srcCtx.getImageData(0, 0, W, H).data };
  render();
});

// The pipeline chosen in the controls.
function currentSteps() {
  // TODO (stage 1): steps in page order: grayscale, invert, brightness (when not 0, amount = Number(#bright)), threshold (amount 128)
}

// Applies the filters and repaints.
function render() {
  // TODO (stage 1): output = applyPipeline(source.data, currentSteps()); paint both canvases; show the brightness value (+20); renderHistogram()
}

// Shows one pixel before and after.
function inspectPixel(x, y) {
  // TODO (stage 2): #pixel: 'Pixel (x, y): r, g, b → r, g, b' from source.data and output
}

// Click to inspect.
function bindInspector() {
  // TODO (stage 2): a click on #output converts the mouse position to canvas pixels and calls inspectPixel
}

// Draws the histogram as labelled bars.
function renderHistogram() {
  // TODO (stage 3): four .bar divs with width = percent% and text 'Dark 25%', 'Mid-dark …', 'Mid-light …', 'Light …'; #histogram gets an aria-label listing them
}

for (const id of ["gray", "invert", "bright", "threshold"]) $(id).addEventListener("input", render);
bindInspector();
render();
