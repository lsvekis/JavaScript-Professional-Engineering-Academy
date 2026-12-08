const ctx = document.querySelector("#c").getContext("2d");
const dots = [{ x: 40, color: "#2563eb" }, { x: 100, color: "#16a34a" }, { x: 160, color: "#dc2626" }];
for (const d of dots) {
  ctx.beginPath();
  ctx.arc(d.x, 60, 15, 0, Math.PI * 2);
  ctx.fillStyle = d.color;
  ctx.fill();
}
const colorAt = (x) => Array.from(ctx.getImageData(x, 60, 1, 1).data.slice(0, 3)).join(",");
console.log(colorAt(40), "|", colorAt(160));
