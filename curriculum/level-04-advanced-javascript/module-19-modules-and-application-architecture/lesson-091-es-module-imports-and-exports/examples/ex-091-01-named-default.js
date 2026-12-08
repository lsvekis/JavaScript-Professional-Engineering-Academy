const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const pricing = await import(mod(`
  export const TAX = 0.13;
  export function withTax(amount) { return Math.round(amount * (1 + TAX) * 100) / 100; }
  export default function formatPrice(n) { return "$" + n.toFixed(2); }
`));
const { TAX, withTax, default: formatPrice } = pricing;
console.log(TAX, withTax(10));
console.log(formatPrice(withTax(24.99)));
console.log(Object.keys(pricing));
