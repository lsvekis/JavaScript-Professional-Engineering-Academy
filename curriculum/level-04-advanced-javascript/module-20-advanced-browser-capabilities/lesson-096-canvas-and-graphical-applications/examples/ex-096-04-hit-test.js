const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
const targets = [{ name: "blue", x: 20, y: 20, w: 60, h: 40 }, { name: "red", x: 110, y: 50, w: 60, h: 40 }];
for (const t of targets) { ctx.fillStyle = t.name; ctx.fillRect(t.x, t.y, t.w, t.h); }
function toCanvas(event) {
  const rect = canvas.getBoundingClientRect();
  // subtract the border (clientLeft/clientTop) and scale in case CSS resizes the canvas
  const x = (event.clientX - rect.left - canvas.clientLeft) * (canvas.width / canvas.clientWidth);
  const y = (event.clientY - rect.top - canvas.clientTop) * (canvas.height / canvas.clientHeight);
  return { x, y };
}
canvas.addEventListener("click", (event) => {
  const p = toCanvas(event);
  const hit = targets.find((t) => p.x >= t.x && p.x <= t.x + t.w && p.y >= t.y && p.y <= t.y + t.h);
  console.log("click at", Math.round(p.x), Math.round(p.y), "->", hit ? hit.name : "nothing");
});
const rect = canvas.getBoundingClientRect();
for (const [x, y] of [[30, 30], [150, 70], [100, 10]]) {
  canvas.dispatchEvent(new MouseEvent("click", { clientX: rect.left + canvas.clientLeft + x, clientY: rect.top + canvas.clientTop + y }));
}
