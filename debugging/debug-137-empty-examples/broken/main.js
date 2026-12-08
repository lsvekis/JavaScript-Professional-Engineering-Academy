const examples = [["2,3", "5"], ["-1,1", "0"]];
const lines = examples.map(([input, output]) => { "- " + input + " -> " + output; });
console.log("Examples:\n" + lines.filter(Boolean).join("\n"));
