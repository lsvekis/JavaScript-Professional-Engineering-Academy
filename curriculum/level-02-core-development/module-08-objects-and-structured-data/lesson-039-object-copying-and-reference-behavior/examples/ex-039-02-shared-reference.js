const original = { name: "Mug", price: 8 };
const alias = original;
alias.price = 6;
console.log(original.price);
console.log(alias === original);
