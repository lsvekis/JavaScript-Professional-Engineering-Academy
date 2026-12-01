function validateBill(value) {
  if (Number.isNaN(value)) return { ok: false, error: "Enter a number" };
  if (value <= 0) return { ok: false, error: "Bill must be above 0" };
  return { ok: true, value };
}
console.log(validateBill(25).ok);
console.log(validateBill(-3).error);
console.log(validateBill(NaN).error);
