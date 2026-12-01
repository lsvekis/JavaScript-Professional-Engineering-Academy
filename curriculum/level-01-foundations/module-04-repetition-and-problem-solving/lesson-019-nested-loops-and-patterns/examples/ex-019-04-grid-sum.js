const sales = [
  [5, 3, 0],
  [2, 8, 4]
];
for (let r = 0; r < sales.length; r++) {
  let rowTotal = 0;
  for (let c = 0; c < sales[r].length; c++) {
    rowTotal += sales[r][c];
  }
  console.log(`Store ${r + 1}: ${rowTotal}`);
}
