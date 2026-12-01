const rules = {
  lineTotal: (line) => line.price * line.qty,
  cartTotal: (lines) => lines.reduce((s, l) => s + rules.lineTotal(l), 0),
  freeShipping: (lines) => rules.cartTotal(lines) >= 50
};
const check = (name, actual, expected) => console.log(actual === expected ? "pass" : "FAIL", name);
const lines = [{ price: 20, qty: 2 }, { price: 5, qty: 1 }];
check("cart total", rules.cartTotal(lines), 45);
check("no free shipping under 50", rules.freeShipping(lines), false);
check("free shipping at 50", rules.freeShipping([...lines, { price: 5, qty: 1 }]), true);
