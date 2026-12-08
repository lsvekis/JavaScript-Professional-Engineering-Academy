const BookingSchema = {
  id: { type: "string", required: true, pattern: /^bk_[a-z0-9]{6}$/ },
  memberId: { type: "number", required: true },
  classId: { type: "number", required: true },
  status: { type: "string", required: true, oneOf: ["booked", "waiting", "cancelled"] },
  priceCents: { type: "number", required: true, integer: true, min: 0 }
};
function validate(schema, record) {
  const errors = [];
  for (const [k, r] of Object.entries(schema)) {
    const v = record[k];
    if (v === undefined) { if (r.required) errors.push(k + " is required"); continue; }
    if (typeof v !== r.type) errors.push(k + " must be a " + r.type);
    else if (r.pattern && !r.pattern.test(v)) errors.push(k + " has the wrong format");
    else if (r.oneOf && !r.oneOf.includes(v)) errors.push(k + " must be one of " + r.oneOf.join("/"));
    else if (r.integer && !Number.isInteger(v)) errors.push(k + " must be a whole number");
    else if (r.min !== undefined && v < r.min) errors.push(k + " must be at least " + r.min);
  }
  for (const k of Object.keys(record)) if (!(k in schema)) errors.push(k + " is not allowed");
  return errors;
}
console.log(validate(BookingSchema, { id: "bk_a1b2c3", memberId: 1, classId: 10, status: "booked", priceCents: 1500 }));
console.log(validate(BookingSchema, { id: "42", memberId: "1", status: "done", priceCents: 15.5, note: "x" }));
