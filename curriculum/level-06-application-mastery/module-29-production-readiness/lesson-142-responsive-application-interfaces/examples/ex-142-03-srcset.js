const candidates = [{ file: "hall-480.jpg", w: 480 }, { file: "hall-960.jpg", w: 960 }, { file: "hall-1600.jpg", w: 1600 }];
function pick(slotCssPx, dpr) {
  const needed = slotCssPx * dpr;
  return (candidates.find((c) => c.w >= needed) ?? candidates.at(-1)).file;
}
const cases = [["phone, full width", 375, 3], ["phone, half width", 180, 2], ["laptop, 50vw", 640, 1], ["4K monitor, 50vw", 960, 2]];
for (const [label, slot, dpr] of cases) console.log(label.padEnd(18), pick(slot, dpr));
