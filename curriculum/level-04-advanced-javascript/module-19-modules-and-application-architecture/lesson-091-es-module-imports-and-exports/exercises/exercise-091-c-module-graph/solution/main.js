const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const currencyUrl = mod(`
  export const RATES = { USD: 1, EUR: 0.9, JPY: 150 };
  export function convert(amount, to) {
    if (!(to in RATES)) throw new RangeError("Unknown currency " + to);
    return Math.round(amount * RATES[to] * 100) / 100;
  }
`);
const priceUrl = mod(`
  import { convert } from "${currencyUrl}";
  export default function priceTag(usd, code) { return usd + " USD = " + convert(usd, code) + " " + code; }
`);
const { default: priceTag } = await import(priceUrl);
console.log(priceTag(29.99, "EUR"));
console.log(priceTag(10, "JPY"));
