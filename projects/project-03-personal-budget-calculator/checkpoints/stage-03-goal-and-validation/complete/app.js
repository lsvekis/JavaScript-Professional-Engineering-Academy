// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const form = document.querySelector("#budget-form");
const names = ["rate", "hours", "rent", "food", "transport", "other", "goal"];
const show = (id, text) => { document.querySelector("#" + id).textContent = text; };

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const v = {};
  let ok = true;
  for (const name of names) {
    const r = parseAmount(form[name].value);
    document.querySelector("#" + name + "-error").textContent = r.ok ? "" : r.error;
    form[name].setAttribute("aria-invalid", String(!r.ok));
    if (r.ok) v[name] = r.value; else ok = false;
  }
  if (!ok) { show("message", "Please fix the highlighted fields."); return; }
  const income = monthlyIncome(v.rate, v.hours);
  const expenses = totalExpenses(v.rent, v.food, v.transport, v.other);
  const left = remaining(income, expenses);
  const status = budgetStatus(income, expenses);
  show("income", formatMoney(income));
  show("expenses", formatMoney(expenses));
  show("left", formatMoney(left));
  show("status", status);
  document.querySelector("#status").className = status.split(" ")[0];
  show("rule", [ruleAmount(income, "needs"), ruleAmount(income, "wants"), ruleAmount(income, "savings")].map(formatMoney).join(" · "));
  const months = monthsToGoal(v.goal, left);
  show("goal-result", months === -1 ? "Not reachable: nothing is left to save" : months + (months === 1 ? " month" : " months") + " (saving " + savingsRate(income, left) + "% of income)");
  show("message", "Budget updated.");
});
