const ranges = [{ name: "phone", min: 0 }, { name: "tablet", min: 600 }, { name: "desktop", min: 1024 }];
const layout = (w) => ranges.filter((r) => w >= r.min).at(-1).name;
for (const w of [599, 600, 767, 768, 1023, 1024]) console.log(w, layout(w));
