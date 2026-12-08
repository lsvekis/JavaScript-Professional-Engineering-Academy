const items = [{ price: "10" }, { price: 20 }];
const total = items.reduce((s, i) => s + i.price, 0);
const hypotheses = [
  { cause: "items is empty", test: () => items.length === 0 },
  { cause: "a price is a string", test: () => items.some((i) => typeof i.price === "string") },
  { cause: "reduce has no start value", test: () => false }
];
console.log("total:", total);
for (const h of hypotheses) console.log(h.test() ? "confirmed:" : "ruled out:", h.cause);
console.log("fixed total:", items.reduce((s, i) => s + Number(i.price), 0));
