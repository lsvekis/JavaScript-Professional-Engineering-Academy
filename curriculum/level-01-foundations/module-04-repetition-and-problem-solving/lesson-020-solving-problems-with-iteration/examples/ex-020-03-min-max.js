const changes = [-4, -12, -1, -7];
let lowest = changes[0];
let highest = changes[0];
for (const c of changes) {
  if (c < lowest) lowest = c;
  if (c > highest) highest = c;
}
console.log("Lowest:", lowest, "Highest:", highest);
