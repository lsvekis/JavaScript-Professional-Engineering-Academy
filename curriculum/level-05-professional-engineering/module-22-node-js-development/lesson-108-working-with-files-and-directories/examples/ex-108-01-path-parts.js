const path = academy.path;
const file = path.join("reports", "2026", "..", "2027", "summary.csv");
console.log(file);
console.log(path.basename(file), "|", path.extname(file), "|", path.dirname(file));
console.log(path.basename(file, ".csv"));
console.log(path.resolve("reports", "a.csv"));
console.log(JSON.stringify(path.parse("/srv/app/index.html")));
