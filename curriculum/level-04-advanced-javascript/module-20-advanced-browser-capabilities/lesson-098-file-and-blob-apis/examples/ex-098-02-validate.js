const MAX = 1024;
function checkFile(file) {
  if (file.size === 0) return "empty file";
  if (file.size > MAX) return "too large (" + file.size + " bytes, max " + MAX + ")";
  if (!file.name.toLowerCase().endsWith(".csv") && file.type !== "text/csv") return "not a CSV file";
  return "ok";
}
const files = [
  new File(["a,b\n1,2"], "data.csv", { type: "text/csv" }),
  new File(["x".repeat(5000)], "huge.csv", { type: "text/csv" }),
  new File(["GIF89a"], "photo.gif", { type: "image/gif" }),
  new File([], "blank.csv")
];
for (const f of files) console.log(f.name + ": " + checkFile(f));
