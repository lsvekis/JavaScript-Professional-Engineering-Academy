const canBook = (daysAhead) => daysAhead <= 7;
function onBookClick(event, ui) {
  if (!canBook(ui.daysAhead)) { ui.message = "Too far ahead"; return; }
  ui.message = "Booked";
}
const ui = { daysAhead: 9, message: "" };
onBookClick({}, ui);
console.log(ui.message);
console.log(typeof canBook === "function" ? canBook(7) + " " + canBook(8) : "no domain function");
