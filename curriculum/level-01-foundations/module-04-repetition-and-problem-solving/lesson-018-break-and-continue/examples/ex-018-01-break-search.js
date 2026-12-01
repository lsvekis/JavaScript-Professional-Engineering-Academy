const stock = [12, 0, 7, 0, 3];
let firstEmpty = -1;
for (let i = 0; i < stock.length; i++) {
  if (stock[i] === 0) {
    firstEmpty = i;
    break;
  }
}
console.log("First empty shelf:", firstEmpty);
