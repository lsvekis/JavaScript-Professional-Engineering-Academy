const sales = [220, 480, 150, 510, 300];
const TARGET = 250;
let total = 0;
let daysOverTarget = 0;
let bestDay = sales[0];
for (const s of sales) {
  total += s;
  if (s > TARGET) daysOverTarget++;
  if (s > bestDay) bestDay = s;
}
console.log(`Total ${total}, ${daysOverTarget} days over target, best ${bestDay}`);
