function format(text) {
  const lines = text.split("\n").map((line) => line.replace(/^\t+/, (tabs) => "  ".repeat(tabs.length)).replace(/[ \t]+$/, ""));
  return lines.join("\n").replace(/\n{3,}/g, "\n\n").replace(/\s+$/, "") + "\n";
}
const messy = "function hi() {\n\treturn 1;   \n}\n\n\n\nhi();  \n\n";
console.log(JSON.stringify(format(messy)));
