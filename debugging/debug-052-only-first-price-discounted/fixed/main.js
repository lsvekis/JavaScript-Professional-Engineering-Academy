const prices = document.querySelectorAll(".price");
prices.forEach((el) => {
  el.textContent = (Number(el.textContent) * 0.9).toFixed(2);
});
console.log([...document.querySelectorAll(".price")].map((el) => el.textContent).join(", "));
