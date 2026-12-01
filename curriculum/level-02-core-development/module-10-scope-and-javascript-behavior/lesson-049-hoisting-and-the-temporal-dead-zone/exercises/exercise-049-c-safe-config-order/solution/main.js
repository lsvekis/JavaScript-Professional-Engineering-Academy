const DEFAULTS = { currency: "GBP", decimals: 2 };
function formatMoney(amount, options = DEFAULTS) {
  return `${amount.toFixed(options.decimals)} ${options.currency}`;
}
console.log(formatMoney(12.5));
console.log(formatMoney(3, { currency: "JPY", decimals: 0 }));
