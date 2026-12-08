const hash = (text) => { let h = 0; for (const ch of text) h = (h * 31 + ch.charCodeAt(0)) % 65536; return h.toString(16).padStart(4, "0"); };
const outputName = (file, content) => file.replace(".js", "." + hash(content) + ".js");
const a = outputName("app.js", "console.log('v1')");
const b = outputName("app.js", "console.log('v2')");
console.log("v1: " + a);
console.log("v2: " + b);
console.log("changed: " + (a !== b));
