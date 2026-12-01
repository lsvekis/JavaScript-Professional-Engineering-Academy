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
  if (billText.trim() === "" || !Number.isFinite(bill) || bill <= 0) {
    errors.bill = "Enter a bill amount greater than 0.";
  } else if (bill > 100000) {
    errors.bill = "Enter a bill of 100,000 or less.";
  }
  if (percentText.trim() === "" || !Number.isFinite(percent) || percent < 0 || percent > 100) {
    errors.percent = "Enter a tip from 0 to 100.";
  }
  if (!Number.isInteger(people) || people < 1 || people > 50 || peopleText.trim() === "") {
    errors.people = "Enter a whole number of people from 1 to 50.";
  }
  return { ok: Object.keys(errors).length === 0, errors, values: { bill, percent, people } };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, calculateTip, totalWithTip, splitAmount, validateInputs };
}
