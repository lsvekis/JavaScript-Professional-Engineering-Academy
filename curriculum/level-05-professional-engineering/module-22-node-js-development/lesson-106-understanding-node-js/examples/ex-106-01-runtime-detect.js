function describe(env) {
  if (typeof env.document === "object") return "browser page";
  if (env.process && env.process.versions && env.process.versions.node) return "Node.js " + env.process.versions.node;
  if (typeof env.importScripts === "function") return "web worker";
  return "unknown";
}
const browserPage = { document: {}, window: {} };
const node = { process: { versions: { node: "22.11.0" } } };
const worker = { importScripts() {} };
console.log(describe(browserPage));
console.log(describe(node));
console.log(describe(worker));
console.log(describe({}));
