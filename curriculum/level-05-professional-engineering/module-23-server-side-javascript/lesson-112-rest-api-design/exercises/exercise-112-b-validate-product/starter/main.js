// validateProduct(body) returns an array of { field, message } (empty when valid), checking in this order:
//   name: string, 2-60 characters after trim           -> "must be 2-60 characters"
//   price: number greater than 0                        -> "must be a positive number"
//   category: one of "lamps", "desks", "chairs"         -> "must be one of lamps, desks, chairs"
//   tags (optional): array of strings                   -> "must be an array of strings"
console.log(JSON.stringify(validateProduct({ name: "X", price: 0, category: "beds", tags: ["a", 2] })));
console.log(JSON.stringify(validateProduct({ name: "Desk lamp", price: 34.5, category: "lamps" })));
