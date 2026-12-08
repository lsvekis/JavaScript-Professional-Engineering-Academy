function load(source) {
  const module = { exports: {} };
  new Function("module", "exports", source)(module, module.exports);
  return module.exports;
}
const prices = load(`
  const TAX = 0.13;                       // private
  function withTax(n) { return Math.round(n * (1 + TAX) * 100) / 100; }
  module.exports = { withTax };
`);
console.log(prices.withTax(10));
console.log("TAX visible?", "TAX" in prices);
