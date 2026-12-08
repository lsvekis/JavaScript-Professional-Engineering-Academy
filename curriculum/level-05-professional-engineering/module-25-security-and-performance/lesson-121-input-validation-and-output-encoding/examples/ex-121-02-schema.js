const schema = {
  email: { type: "string", max: 254, test: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v), message: "must be an email" },
  age: { type: "number", min: 13, max: 120 },
  plan: { type: "string", oneOf: ["free", "pro"] }
};
function parse(schema, input) {
  const data = {}, errors = [];
  for (const [key, rule] of Object.entries(schema)) {
    let v = input[key];
    if (typeof v === "string") v = v.trim().normalize("NFC");
    if (typeof v !== rule.type) { errors.push(key + " must be a " + rule.type); continue; }
    if (rule.type === "string" && rule.max && v.length > rule.max) errors.push(key + " is too long");
    else if (rule.type === "number" && (v < rule.min || v > rule.max)) errors.push(key + " must be " + rule.min + "-" + rule.max);
    else if (rule.oneOf && !rule.oneOf.includes(v)) errors.push(key + " must be one of " + rule.oneOf.join(", "));
    else if (rule.test && !rule.test(v)) errors.push(key + " " + rule.message);
    else data[key] = v;
  }
  return errors.length ? { ok: false, errors } : { ok: true, data };
}
console.log(JSON.stringify(parse(schema, { email: " ada@example.com ", age: 36, plan: "pro", role: "admin" })));
console.log(JSON.stringify(parse(schema, { email: "nope", age: "36", plan: "gold" })));
