const parseAmount = (text) => Number(text.trim());
const addTip = (bill, percent) => bill + bill * percent / 100;
const formatMoney = (n) => `$${n.toFixed(2)}`;
function checkout(text, percent) {
  const bill = parseAmount(text);
  const total = addTip(bill, percent);
  return formatMoney(total);
}
console.log(checkout(" 40 ", 20));
