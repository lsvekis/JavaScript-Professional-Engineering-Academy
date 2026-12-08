function validateProduct(body) {
  const errors = [];
  const add = (field, message) => errors.push({ field, message });
  const name = typeof body.name === "string" ? body.name.trim() : "";
  if (name.length < 2 || name.length > 60) add("name", "must be 2-60 characters");
  if (typeof body.price !== "number" || !(body.price > 0)) add("price", "must be a positive number");
  if (!["lamps", "desks", "chairs"].includes(body.category)) add("category", "must be one of lamps, desks, chairs");
  if (body.tags !== undefined && !(Array.isArray(body.tags) && body.tags.every((t) => typeof t === "string"))) add("tags", "must be an array of strings");
  return errors;
}
console.log(JSON.stringify(validateProduct({ name: "X", price: 0, category: "beds", tags: ["a", 2] })));
console.log(JSON.stringify(validateProduct({ name: "Desk lamp", price: 34.5, category: "lamps" })));
