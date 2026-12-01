function createProduct(name, price, stock = 0) {
  if (typeof price !== "number" || !(price > 0)) throw new Error("Price must be a positive number");
  return { name: name.trim(), price, stock, inStock: stock > 0 };
}
console.log(createProduct(" Mug ", 8, 4));
console.log(createProduct("Jar", 5));
