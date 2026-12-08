const exporters = new Map();
const register = (name, fn) => { if (exporters.has(name)) throw new Error(name + " already registered"); exporters.set(name, fn); };
const exportRows = (format, rows) => {
  const fn = exporters.get(format);
  if (!fn) throw new Error("Formats: " + [...exporters.keys()].join(", "));
  return fn(rows);
};
register("csv", (rows) => rows.map((r) => Object.values(r).join(",")).join("\n"));
register("json", (rows) => JSON.stringify(rows));
const rows = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }];
console.log(exportRows("csv", rows));
console.log(exportRows("json", rows));
register("tsv", (r) => r.map((x) => Object.values(x).join("\t")).join("\n"));
try { exportRows("xml", rows); } catch (e) { console.log(e.message); }
