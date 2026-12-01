const prices = [...document.querySelectorAll(".price")].map((el) => Number(el.textContent));
console.log(prices);
console.log(prices.reduce((a, b) => a + b, 0));
