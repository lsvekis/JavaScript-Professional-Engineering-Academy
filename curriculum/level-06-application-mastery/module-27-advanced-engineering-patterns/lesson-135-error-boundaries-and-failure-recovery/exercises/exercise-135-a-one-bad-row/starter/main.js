const lines = ["{\"name\":\"Ada\"}", "{oops}", "{\"name\":\"Sam\"}"];
const imported = [];
try {
  for (const line of lines) imported.push(JSON.parse(line).name);
} catch (e) {
  console.log("import failed");
}
console.log(imported);
