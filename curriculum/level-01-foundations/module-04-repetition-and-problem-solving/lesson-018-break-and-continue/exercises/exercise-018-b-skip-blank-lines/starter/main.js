const lines = ["milk", "", "eggs", "   ", "bread"];
let count = 0;
for (const line of lines) {
  // TODO: skip blank lines with continue
  count++;
  console.log(count + ". " + line.trim());
}
