const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
const values = [3, 8, 5, 10, 6];
function toPoints(values, width, height, padding) {
  const max = Math.max(...values);
  const step = (width - 2 * padding) / (values.length - 1);
  return values.map((v, i) => ({ x: Math.round(padding + i * step), y: Math.round(height - padding - (v / max) * (height - 2 * padding)) }));
}
function drawChart(ctx, points) {
  ctx.strokeStyle = "#2563eb";
  ctx.lineWidth = 2;
  ctx.beginPath();
  points.forEach((p, i) => (i === 0 ? ctx.moveTo(p.x, p.y) : ctx.lineTo(p.x, p.y)));
  ctx.stroke();
  ctx.fillStyle = "#1e3a8a";
  for (const p of points) { ctx.beginPath(); ctx.arc(p.x, p.y, 3, 0, Math.PI * 2); ctx.fill(); }
}
const points = toPoints(values, canvas.width, canvas.height, 10);
drawChart(ctx, points);
console.log(points.map((p) => p.x + "," + p.y).join(" "));
