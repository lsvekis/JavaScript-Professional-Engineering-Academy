const config = { taxRate: 0.08, currency: "$" };
const withTax = (amount, cfg) => amount * (1 + cfg.taxRate);
const show = (amount, cfg) => `${cfg.currency}${amount.toFixed(2)}`;
console.log(show(withTax(50, config), config));
console.log(show(withTax(50, { taxRate: 0.2, currency: "€" }), { currency: "€" }));
