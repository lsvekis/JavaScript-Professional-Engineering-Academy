const SIZE = 3;
for (let r = 1; r <= SIZE; r++) {
  const cells = [];
  for (let c = 1; c <= SIZE; c++) {
    cells.push(r * c);
  }
  console.log(cells.join(" "));
}
