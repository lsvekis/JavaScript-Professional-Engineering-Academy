const convert = (cell) => { const t = cell.trim(); return t !== "" && !isNaN(Number(t)) ? Number(t) : t; };
async function parseCsvFile(file) {
  const text = await file.text();
  const lines = text.split(/\r?\n/).filter((l) => l.trim());
  const headers = lines[0].split(",").map((h) => h.trim());
  return lines.slice(1).map((line) => {
    const cells = line.split(",");
    return Object.fromEntries(headers.map((h, i) => [h, convert(cells[i] ?? "")]));
  });
}
const file = new File(["name, price ,stock\nDesk lamp,24.99,12\n\nNotebook,4.5,40\n"], "products.csv", { type: "text/csv" });
const products = await parseCsvFile(file);
console.log(products);
