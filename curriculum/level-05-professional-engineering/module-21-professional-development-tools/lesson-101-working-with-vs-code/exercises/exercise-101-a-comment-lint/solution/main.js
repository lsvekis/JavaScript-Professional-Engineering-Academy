const source = ["const a = 1;", "// console.log('debug');", "console.log(a);", "  // console.log(a);"];
function noConsole(lines) {
  const hits = [];
  lines.forEach((line, i) => {
    if (line.trim().startsWith("//")) return;
    if (line.includes("console.log")) hits.push(i + 1);
  });
  return hits;
}
console.log("console.log on lines:", noConsole(source));
