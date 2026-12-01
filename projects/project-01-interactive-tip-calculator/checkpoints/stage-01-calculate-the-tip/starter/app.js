// app.js · connects the page to the logic in tip.js. Provided complete: you will write code like
// this yourself in Level 3 (DOM, events and forms). Your work for this project is in tip.js.
function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

function showErrors(errors) {
  for (const name of ["bill", "percent", "people"]) {
    const input = document.querySelector("#" + name);
    const message = errors[name] || "";
    document.querySelector("#" + name + "-error").textContent = message;
    input.setAttribute("aria-invalid", message ? "true" : "false");
  }
}

function showResult(bill, percent, people) {
  const tip = calculateTip(bill, percent);
  const total = totalWithTip(bill, percent);
  document.querySelector("#tip").textContent = formatMoney(tip);
  document.querySelector("#total").textContent = formatMoney(total);
  document.querySelector("#per-person").textContent = formatMoney(splitAmount(total, people));
  document.querySelector("#status").textContent = "Calculated for " + people + (people === 1 ? " person." : " people.");
}

document.querySelector("#tip-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.target;
  const result = validateInputs(form.bill.value, form.percent.value, form.people.value);
  showErrors(result.errors);
  if (!result.ok) {
    document.querySelector("#status").textContent = "Please fix the highlighted fields.";
    return;
  }
  showResult(result.values.bill, result.values.percent, result.values.people);
});
