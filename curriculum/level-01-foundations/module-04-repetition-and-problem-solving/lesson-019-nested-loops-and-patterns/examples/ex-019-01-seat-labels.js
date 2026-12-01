const rows = ["A", "B", "C"];
for (const row of rows) {
  let line = "";
  for (let n = 1; n <= 4; n++) {
    line += `${row}${n} `;
  }
  console.log(line.trim());
}
