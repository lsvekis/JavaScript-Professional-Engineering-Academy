const exitCodes = { "npm test": 1, "npm run build": 0, "npm run deploy": 0 };
const script = "npm test && npm run build && npm run deploy";
function run(script) {
  const ran = [];
  for (const part of script.split(/\s*(;|&&)\s*/)) {
    if (part === ";" || part === "&&") continue;
    const index = script.indexOf(part);
    const before = script.slice(0, index).trimEnd();
    if (before.endsWith("&&") && ran.length && exitCodes[ran[ran.length - 1]] !== 0) return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ") + "\nstopped: " + ran[ran.length - 1].split(" ").pop() + " failed";
    ran.push(part);
  }
  return "ran: " + ran.map((c) => c.split(" ").pop()).join(", ");
}
for (const line of run(script).split("\n")) console.log(line);
