const temps = [18, 21, 26, 30];
let i = 0;
let found = false;
while (i < temps.length && !found) {
  found = temps[i] > 25;
  i++;
}
console.log(found, "at index", i - 1);
