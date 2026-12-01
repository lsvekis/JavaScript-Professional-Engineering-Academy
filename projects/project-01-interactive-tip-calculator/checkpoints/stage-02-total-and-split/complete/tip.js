// tip.js · the tip calculator's logic. Pure functions: no page access, so they can be tested.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

// Tip for a bill at a percentage, rounded to cents.
function calculateTip(bill, percent) {
  return roundMoney(bill * percent / 100);
}

// Bill plus tip.
function totalWithTip(bill, percent) {
  return roundMoney(bill + calculateTip(bill, percent));
}

// Each person's share, rounded UP to the next cent so the group never pays less than the total.
// Math.round first removes floating-point noise (89.1 * 100 is 8909.999999999999).
function splitAmount(total, people) {
  return Math.ceil(Math.round(total * 100) / people) / 100;
}

// Checks the three form fields. Form values are always text, so they are converted and checked here.
// Returns { ok, errors: { bill?, percent?, people? }, values: { bill, percent, people } }.
function validateInputs(billText, percentText, peopleText) {
  const errors = {};
  const bill = Number(billText);
  const percent = Number(percentText);
  const people = Number(peopleText);
  // TODO (stage 3): add a message to errors.bill, errors.percent or errors.people when a rule is broken:
  //   bill: a number greater than 0 and at most 100000
  //   percent: a number from 0 to 100
  //   people: a whole number from 1 to 50
  return { ok: Object.keys(errors).length === 0, errors, values: { bill, percent, people } };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, calculateTip, totalWithTip, splitAmount, validateInputs };
}
