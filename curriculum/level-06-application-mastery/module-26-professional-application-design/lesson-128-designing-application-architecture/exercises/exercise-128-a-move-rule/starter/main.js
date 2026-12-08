// The booking limit lives inside the click handler, so it cannot be tested without a page.
function onBookClick(event, ui) {
  const days = ui.daysAhead;
  if (days > 7) { ui.message = "Too far ahead"; return; }
  ui.message = "Booked";
}
const ui = { daysAhead: 9, message: "" };
onBookClick({}, ui);
console.log(ui.message);
console.log(typeof canBook === "function" ? canBook(7) + " " + canBook(8) : "no domain function");
