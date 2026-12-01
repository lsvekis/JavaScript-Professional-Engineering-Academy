const inputs = [
  { bill: "84", percent: "18", people: "4" },
  { bill: "abc", percent: "15", people: "2" },
  { bill: "50", percent: "20", people: "0" }
];
const parseInputs = (raw) => ({ bill: Number(raw.bill), percent: Number(raw.percent), people: Number(raw.people) });
function validate(values) {
  if (Number.isNaN(values.bill)) return { ok: false, error: "Bill must be a number" };
  if (values.people < 1) return { ok: false, error: "People must be at least 1" };
  return { ok: true };
}
function calculate(values) {
  const tip = values.bill * values.percent / 100;
  const total = values.bill + tip;
  return { tip, total, each: total / values.people };
}
const formatResult = (r) => `Tip $${r.tip.toFixed(2)}, total $${r.total.toFixed(2)}, each $${r.each.toFixed(2)}`;
for (const raw of inputs) {
  const values = parseInputs(raw);
  const check = validate(values);
  console.log(check.ok ? formatResult(calculate(values)) : `Error: ${check.error}`);
}
