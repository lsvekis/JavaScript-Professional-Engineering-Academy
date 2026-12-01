const temps = [18, 24, 27, 22, 30, 19];
let warmDays = 0;
for (const t of temps) {
  if (t >= 25) warmDays++;
}
console.log(`${warmDays} warm days out of ${temps.length}`);
