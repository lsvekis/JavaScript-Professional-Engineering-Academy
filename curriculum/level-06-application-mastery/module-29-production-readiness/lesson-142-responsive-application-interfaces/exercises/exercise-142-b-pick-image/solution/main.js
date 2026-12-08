function slotWidth(viewport, sizes) {
  const [, size] = sizes.find(([max]) => viewport <= max);
  return size.endsWith("vw") ? (parseFloat(size) / 100) * viewport : parseFloat(size);
}
function pickImage(candidates, viewport, dpr, sizes) {
  const needed = slotWidth(viewport, sizes) * dpr;
  const sorted = [...candidates].sort((a, b) => a.w - b.w);
  return (sorted.find((c) => c.w >= needed) ?? sorted.at(-1)).src;
}
const candidates = [{ src: "a-400.jpg", w: 400 }, { src: "a-800.jpg", w: 800 }, { src: "a-1600.jpg", w: 1600 }];
const sizes = [[600, "100vw"], [1000, "50vw"], [Infinity, "480px"]];
for (const [vw, dpr] of [[375, 2], [800, 1], [1400, 2], [1400, 4]]) console.log(vw, dpr, pickImage(candidates, vw, dpr, sizes));
