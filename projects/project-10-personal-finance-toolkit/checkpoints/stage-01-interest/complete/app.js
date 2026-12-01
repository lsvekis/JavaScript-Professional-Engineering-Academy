// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);

// Reads and validates fields; returns the values or null after showing the errors.
function read(fields) {
  const values = {};
  let ok = true;
  for (const [id, max] of fields) {
    const r = parseNumber($(id).value, max);
    $(id + "-error").textContent = r.ok ? "" : r.error;
    $(id).setAttribute("aria-invalid", String(!r.ok));
    if (r.ok) values[id] = r.value; else ok = false;
  }
  return ok ? values : null;
}

$("save-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["s-amount", 1e9], ["s-rate", 100], ["s-years", 100]]);
  if (!v) return;
  const balance = compoundBalance(v["s-amount"], v["s-rate"], v["s-years"], 12);
  $("save-result").textContent = formatMoney(v["s-amount"]) + " grows to " + formatMoney(balance) + " (simple interest would give " + formatMoney(v["s-amount"] + simpleInterest(v["s-amount"], v["s-rate"], v["s-years"])) + ")";
});

$("loan-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["l-amount", 1e9], ["l-rate", 100], ["l-months", 600]]);
  if (!v || v["l-months"] < 1) return;
  const pay = monthlyPayment(v["l-amount"], v["l-rate"], v["l-months"]);
  $("loan-result").textContent = formatMoney(pay) + " a month · " + formatMoney(totalInterest(pay, v["l-months"], v["l-amount"])) + " of interest in total";
  $("schedule").textContent = scheduleText(v["l-amount"], v["l-rate"], v["l-months"], 3);
});

$("pay-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const v = read([["p-balance", 1e9], ["p-rate", 100], ["p-payment", 1e9]]);
  if (!v) return;
  const months = monthsToPayOff(v["p-balance"], v["p-rate"], v["p-payment"]);
  $("pay-result").textContent = months === -1 ? "The payment does not cover the interest." : months + " months (" + Math.floor(months / 12) + " years and " + (months % 12) + (months % 12 === 1 ? " month)" : " months)");
});
