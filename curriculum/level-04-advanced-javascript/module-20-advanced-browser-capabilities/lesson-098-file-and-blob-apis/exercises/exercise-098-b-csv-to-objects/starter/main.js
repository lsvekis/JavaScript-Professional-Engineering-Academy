// async parseCsvFile(file) reads the text and returns an array of objects keyed by the header row.
// Ignore empty lines; trim every cell; convert cells that look like numbers into numbers.
const file = new File(["name, price ,stock\nDesk lamp,24.99,12\n\nNotebook,4.5,40\n"], "products.csv", { type: "text/csv" });
const products = await parseCsvFile(file);
console.log(products);
