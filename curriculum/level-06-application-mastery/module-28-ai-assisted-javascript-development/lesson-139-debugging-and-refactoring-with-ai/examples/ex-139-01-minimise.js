const buggyTotal = (items) => items.reduce((s, i) => s + i.price, 0) * (items.some((i) => i.code === "HALF") ? 0.5 : 1);
const isBad = (items) => buggyTotal(items) !== items.reduce((s, i) => s + i.price * (i.code === "HALF" ? 0.5 : 1), 0);
let input = [{ price: 10 }, { price: 4, code: "HALF" }, { price: 6 }, { price: 2 }, { price: 8 }];
console.log("start:", input.length, "items, bad:", isBad(input));
for (let i = input.length - 1; i >= 0; i--) {
  const smaller = input.filter((_, j) => j !== i);
  if (isBad(smaller)) input = smaller;
}
console.log("minimal:", input);
