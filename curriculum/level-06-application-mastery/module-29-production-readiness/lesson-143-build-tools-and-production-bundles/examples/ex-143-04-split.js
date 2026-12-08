const chartModule = "export function chart(values) { return values.map((v) => '#'.repeat(v)).join('\\n'); }";
const url = "data:text/javascript," + encodeURIComponent(chartModule);
let loaded = false;
async function showReport(values) {
  const { chart } = await import(url);          // loaded on first use only
  loaded = true;
  return chart(values);
}
console.log("before click, chart loaded:", loaded);
showReport([3, 5, 2]).then((text) => { console.log(text); console.log("after click, chart loaded:", loaded); });
