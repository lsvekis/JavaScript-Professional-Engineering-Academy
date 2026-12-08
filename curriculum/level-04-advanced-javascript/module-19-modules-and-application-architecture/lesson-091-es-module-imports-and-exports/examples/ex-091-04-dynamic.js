const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const features = {
  chart: mod("export function render(data) { return 'chart with ' + data.length + ' points'; }"),
  table: mod("export function render(data) { return 'table with ' + data.length + ' rows'; }")
};
async function show(kind, data) {
  if (!features[kind]) return "unknown view: " + kind;
  const view = await import(features[kind]);
  return view.render(data);
}
console.log(await show("chart", [3, 5, 8]));
console.log(await show("table", [1, 2]));
console.log(await show("map", []));
