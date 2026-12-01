const sales = [[4, 6], [1, 5]];
for (let r = 0; r < sales.length; r++) {
  let rowTotal = 0;
  for (let c = 0; c < sales[r].length; c++) {
    rowTotal += sales[r][c];
  }
  console.log(`Store ${r + 1}: ${rowTotal}`);
}
