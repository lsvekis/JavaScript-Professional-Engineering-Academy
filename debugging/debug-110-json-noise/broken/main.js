const lines = [];
const stdout = { write: (t) => lines.push(t) };
const stderr = { write: () => {} };
function report(json) {
  stdout.write("Loading data...\n");
  const rows = [{ day: "Mon", sales: 4 }, { day: "Tue", sales: 7 }];
  stdout.write(json ? JSON.stringify(rows) : rows.map((r) => r.day + " " + r.sales).join("\n"));
}
report(true);
try { console.log("parsed " + JSON.parse(lines.join("")).length + " rows"); } catch (e) { console.log(e.name); }
