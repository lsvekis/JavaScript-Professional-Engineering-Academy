// slotWidth(viewport, sizes): sizes is an array like [[600, "100vw"], [Infinity, "50vw"]]:
//   use the first entry whose max >= viewport; "Nvw" means N% of the viewport, "Npx" means N pixels.
// pickImage(candidates, viewport, dpr, sizes): smallest candidate with w >= slotWidth * dpr, or the largest.
const candidates = [{ src: "a-400.jpg", w: 400 }, { src: "a-800.jpg", w: 800 }, { src: "a-1600.jpg", w: 1600 }];
const sizes = [[600, "100vw"], [1000, "50vw"], [Infinity, "480px"]];
for (const [vw, dpr] of [[375, 2], [800, 1], [1400, 2], [1400, 4]]) console.log(vw, dpr, pickImage(candidates, vw, dpr, sizes));
