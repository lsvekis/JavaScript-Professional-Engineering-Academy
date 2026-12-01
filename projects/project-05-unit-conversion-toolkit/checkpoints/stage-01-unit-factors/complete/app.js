// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const result = document.querySelector("#result");

function show(value, from, to) {
  const converted = convertUnits(value, from, to);
  result.textContent = Number.isNaN(converted) ? "These units measure different things." : value + " " + from + " = " + formatNumber(converted) + " " + to;
}

document.querySelector("#unit-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const value = Number(document.querySelector("#amount").value);
  if (!Number.isFinite(value) || document.querySelector("#amount").value.trim() === "") { result.textContent = "Enter a number."; return; }
  show(value, document.querySelector("#from").value, document.querySelector("#to").value);
});

document.querySelector("#quick-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const q = parseQuantity(document.querySelector("#quick").value);
  if (!q.ok) { result.textContent = q.error; return; }
  show(q.value, q.unit, document.querySelector("#quick-to").value);
});
