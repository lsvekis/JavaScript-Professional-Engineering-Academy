const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
ctx.fillStyle = "#ff0000"; ctx.fillRect(0, 0, 100, 120);
ctx.fillStyle = "#0000ff"; ctx.fillRect(100, 0, 100, 120);
const worker = new Worker(URL.createObjectURL(new Blob([`
  onmessage = (e) => {
    const px = new Uint8ClampedArray(e.data);
    for (let i = 0; i < px.length; i += 4) {
      const gray = Math.round(0.3 * px[i] + 0.59 * px[i + 1] + 0.11 * px[i + 2]);
      px[i] = px[i + 1] = px[i + 2] = gray;
    }
    postMessage(e.data, [e.data]);
  };
`], { type: "text/javascript" })));
async function grayscale(ctx) {
  const { width, height } = ctx.canvas;
  const image = ctx.getImageData(0, 0, width, height);
  const buffer = await new Promise((resolve) => {
    worker.addEventListener("message", (e) => resolve(e.data), { once: true });
    worker.postMessage(image.data.buffer, [image.data.buffer]);
  });
  ctx.putImageData(new ImageData(new Uint8ClampedArray(buffer), width, height), 0, 0);
}
await grayscale(ctx);
const at = (x, y) => Array.from(ctx.getImageData(x, y, 1, 1).data.slice(0, 3)).join(",");
console.log(at(50, 60));
console.log(at(150, 60));
