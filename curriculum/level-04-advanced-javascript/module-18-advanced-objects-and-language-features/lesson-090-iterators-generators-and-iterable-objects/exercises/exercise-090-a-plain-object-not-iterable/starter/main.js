const scores = { ana: 7, bo: 9, cy: 4 };
try {
  for (const s of scores) console.log(s);
} catch (e) {
  console.log(e.name);
}
