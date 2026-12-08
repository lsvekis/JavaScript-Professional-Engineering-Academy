async function countRows(file) {
  const text = await file.text();
  const rows = String(text).split("\n").filter((l) => l.includes(",")).slice(1);
  return "rows: " + rows.length + (rows.length ? "" : " (" + String(text) + ")");
}
const file = new File(["name,qty\nlamp,2\npen,10\n"], "stock.csv", { type: "text/csv" });
console.log(await countRows(file));
