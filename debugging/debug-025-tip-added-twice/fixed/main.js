const tipFor = (bill, percent) => bill * percent / 100;
const totalWithTip = (bill, percent) => bill + tipFor(bill, percent);
function checkout(bill, percent) {
  const total = totalWithTip(bill, percent);
  return `Total: $${total.toFixed(2)}`;
}
const output = checkout(40, 25);
console.log(output);
