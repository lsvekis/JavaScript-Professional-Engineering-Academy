/**
 * Formats a price for display.
 * @param {number} amount  The amount in dollars.
 * @param {string} [currency="USD"]  An ISO currency code.
 * @returns {string}
 */
function formatPrice(amount, currency = "USD") {
  if (typeof amount !== "number") throw new TypeError("amount must be a number, got " + typeof amount);
  return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(amount);
}
console.log(formatPrice(24.99));
console.log(formatPrice(9.5, "EUR"));
try { formatPrice("12"); } catch (e) { console.log(e.message); }
