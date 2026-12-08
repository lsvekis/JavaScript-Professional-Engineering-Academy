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
  const steps = [];
  if ($("gray").checked) steps.push({ name: "grayscale" });
  if ($("invert").checked) steps.push({ name: "invert" });
  const amount = Number($("bright").value);
  if (amount !== 0) steps.push({ name: "brightness", amount });
  if ($("threshold").checked) steps.push({ name: "threshold", amount: 128 });
  return steps;
}

// Applies the filters and repaints.
function render() {
  output = applyPipeline(source.data, currentSteps());
  paint(srcCtx, source.data);
  paint(outCtx, output);
  const b = Number($("bright").value);
  $("bright-value").textContent = b > 0 ? "+" + b : String(b);
  renderHistogram();
}

// Shows one pixel before and after.
function inspectPixel(x, y) {
  const i = (y * W + x) * 4;
  const rgb = (d) => [d[i], d[i + 1], d[i + 2]].join(", ");
  $("pixel").textContent = "Pixel (" + x + ", " + y + "): " + rgb(source.data) + " → " + rgb(output);
}

// Click to inspect.
function bindInspector() {
  $("output").addEventListener("click", (event) => {
    const box = $("output").getBoundingClientRect();
    const x = Math.min(W - 1, Math.floor(((event.clientX - box.left) / box.width) * W));
    const y = Math.min(H - 1, Math.floor(((event.clientY - box.top) / box.height) * H));
    inspectPixel(x, y);
  });
}

// Draws the histogram as labelled bars.
function renderHistogram() {
  const names = ["Dark", "Mid-dark", "Mid-light", "Light"];
  const parts = histogram(output);
  $("histogram").replaceChildren(...parts.map((p, i) => {
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = Math.max(p, 4) + "%";
    bar.textContent = names[i] + " " + p + "%";
    return bar;
  }));
  $("histogram").setAttribute("aria-label", parts.map((p, i) => names[i] + " " + p + "%").join(", "));
}

for (const id of ["gray", "invert", "bright", "threshold"]) $(id).addEventListener("input", render);
bindInspector();
render();
