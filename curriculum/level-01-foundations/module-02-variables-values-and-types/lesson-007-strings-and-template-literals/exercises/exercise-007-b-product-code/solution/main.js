const productName = "  wireless mouse ";
const clean = productName.trim();
const code = clean.slice(0, 3).toUpperCase();
console.log(`Code: ${code}`);
console.log(`Name length: ${clean.length}`);
