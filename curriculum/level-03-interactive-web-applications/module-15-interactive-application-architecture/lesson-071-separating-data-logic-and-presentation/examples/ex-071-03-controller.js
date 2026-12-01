// data
const state = { expenses: [] };
// logic
const parseAmount = (text) => { const n = Number(text); return Number.isFinite(n) && n > 0 ? n : null; };
const addExpense = (s, amount) => ({ ...s, expenses: [...s.expenses, amount] });
const sum = (s) => s.expenses.reduce((a, b) => a + b, 0);
// presentation
const form = document.querySelector("#f");
let current = state;
function render() { document.querySelector("#total").textContent = "Spent: $" + sum(current); }
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const amount = parseAmount(form.elements.amount.value);
  if (amount === null) return;
  current = addExpense(current, amount);
  render();
});
form.requestSubmit();
form.elements.amount.value = "abc";
form.requestSubmit();
console.log(document.querySelector("#total").textContent, current.expenses.length);
