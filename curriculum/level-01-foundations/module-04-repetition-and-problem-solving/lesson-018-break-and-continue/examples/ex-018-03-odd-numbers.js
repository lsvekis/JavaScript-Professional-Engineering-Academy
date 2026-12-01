let line = "";
for (let i = 1; i <= 9; i++) {
  if (i % 2 === 0) continue;
  line += i + " ";
}
console.log(line.trim());
