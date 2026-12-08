const ranges = [{ name: "phone", min: 0, max: 599 }, { name: "tablet", min: 600, max: 767 }, { name: "tablet", min: 800, max: 1023 }, { name: "desktop", min: 1024, max: Infinity }];
const layout = (w) => ranges.find((r) => w >= r.min && w < r.max)?.name;
for (const w of [599, 600, 767, 768, 1023, 1024]) console.log(w, layout(w));
