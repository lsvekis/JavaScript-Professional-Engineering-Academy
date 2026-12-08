const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
// 1. currencyUrl = mod(source) exporting: RATES = { USD: 1, EUR: 0.9, JPY: 150 } and convert(amount, to)
//    convert rounds to 2 decimals and throws RangeError("Unknown currency X") for unknown codes.
// 2. priceUrl = mod(source) that IMPORTS convert from currencyUrl (use the URL inside the source)
//    and exports default function priceTag(usd, code) -> "29.99 USD = 26.99 EUR"
// 3. Import priceUrl and print priceTag(29.99, "EUR") and priceTag(10, "JPY").
