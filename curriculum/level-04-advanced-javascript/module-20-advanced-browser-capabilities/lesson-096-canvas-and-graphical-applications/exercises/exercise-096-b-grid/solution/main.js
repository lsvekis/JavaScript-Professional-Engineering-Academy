const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
function drawGrid(ctx, size) {
  const { width, height } = ctx.canvas;
  ctx.strokeStyle = "#000000";
  ctx.lineWidth = 1;
  let vertical = 0, horizontal = 0;
  for (let x = size; x < width; x += size) {
    ctx.beginPath(); ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, height); ctx.stroke();
    vertical++;
  }
  for (let y = size; y < height; y += size) {
    ctx.beginPath(); ctx.moveTo(0, y + 0.5); ctx.lineTo(width, y + 0.5); ctx.stroke();
    horizontal++;
  }
  return { vertical, horizontal };
}
console.log(drawGrid(ctx, 40));
