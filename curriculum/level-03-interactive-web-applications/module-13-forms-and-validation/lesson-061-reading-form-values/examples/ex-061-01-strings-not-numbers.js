const qty = document.querySelector("#qty");
const price = document.querySelector("#price");
console.log(typeof qty.value, qty.value + price.value);
console.log(Number(qty.value) * Number(price.value));
console.log(qty.valueAsNumber + price.valueAsNumber);
