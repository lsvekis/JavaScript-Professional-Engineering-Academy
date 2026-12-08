const lines = ["{\"name\":\"Ada\"}", "{oops}", "{\"name\":\"Sam\"}"];
const imported = [];
lines.forEach((line, i) => {
  try { imported.push(JSON.parse(line).name); }
  catch (e) { console.log("skipped line " + (i + 1)); }
});
console.log(imported);
