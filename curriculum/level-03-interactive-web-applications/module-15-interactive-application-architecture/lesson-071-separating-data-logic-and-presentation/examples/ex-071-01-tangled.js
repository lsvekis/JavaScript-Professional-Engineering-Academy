// Tangled: rule, data and display in one function
function showTotalTangled() {
  const prices = [...document.querySelectorAll(".price")].map((el) => Number(el.textContent));
  document.querySelector("#a").textContent = "Total: " + prices.reduce((s, p) => s + p, 0);
}
showTotalTangled();
// Separated
const cart = [12, 30];                                   // data
const total = (prices) => prices.reduce((s, p) => s + p, 0); // logic
const renderTotal = (el, value) => { el.textContent = "Total: " + value; }; // presentation
renderTotal(document.querySelector("#b"), total(cart));
console.log(document.querySelector("#a").textContent, "|", document.querySelector("#b").textContent);
console.log(total([1, 2, 3]));
