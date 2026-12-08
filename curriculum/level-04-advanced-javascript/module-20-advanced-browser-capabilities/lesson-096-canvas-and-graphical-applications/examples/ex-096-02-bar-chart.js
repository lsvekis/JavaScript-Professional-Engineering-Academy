const canvas = document.querySelector("#c");
const ctx = canvas.getContext("2d");
const temps = [{ city: "Toronto", c: 4 }, { city: "Lisbon", c: 19 }, { city: "Oslo", c: 1 }];
const max = Math.max(...temps.map((t) => t.c));
const barWidth = 40, gap = 20, bottom = canvas.height - 20;
temps.forEach((t, i) => {
  const height = Math.round((t.c / max) * 80);
  const x = gap + i * (barWidth + gap);
  ctx.fillStyle = "#2563eb";
  ctx.fillRect(x, bottom - height, barWidth, height);
  ctx.fillStyle = "#111827";
  ctx.font = "11px sans-serif";
  ctx.fillText(t.city, x, bottom + 14);
  console.log(t.city + ": x=" + x + " height=" + height);
});
