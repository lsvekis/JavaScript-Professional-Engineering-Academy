// app.js · connects the page to convert.js. Provided complete: you will write code like this in Level 3.

const form = document.querySelector("#convert-form");
const valueInput = document.querySelector("#value");
const errorEl = document.querySelector("#value-error");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const from = form.from.value, to = form.to.value;
  const parsed = parseTemperature(valueInput.value, from);
  errorEl.textContent = parsed.ok ? "" : parsed.error;
  valueInput.setAttribute("aria-invalid", String(!parsed.ok));
  if (!parsed.ok) { document.querySelector("#result").textContent = "–"; document.querySelector("#feel").textContent = ""; return; }
  const result = convert(parsed.value, from, to);
  document.querySelector("#result").textContent = parsed.value + " " + unitSymbol(from) + " = " + result + " " + unitSymbol(to);
  document.querySelector("#feel").textContent = "It feels: " + describeTemperature(convert(parsed.value, from, "C"));
});

document.querySelector("#table-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const f = event.target;
  document.querySelector("#table").textContent = conversionTable(Number(f.start.value), Number(f.end.value), Number(f.step.value)) || "Enter a start, an end and a step greater than 0.";
});
