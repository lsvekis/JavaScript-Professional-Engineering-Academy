const scores = {
  ana: 7, bo: 9, cy: 4,
  *[Symbol.iterator]() {
    for (const [name, n] of Object.entries(this)) yield name + ": " + n;
  }
};
try {
  for (const s of scores) console.log(s);
} catch (e) {
  console.log(e.name);
}
