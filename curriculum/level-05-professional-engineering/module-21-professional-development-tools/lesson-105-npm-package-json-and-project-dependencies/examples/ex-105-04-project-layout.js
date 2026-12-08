function scaffold(name) {
  const pkg = { name, version: "0.1.0", type: "module", main: "src/index.js", scripts: { start: "node src/index.js", test: "node --test", check: "npm run lint && npm test", lint: "eslint ." }, engines: { node: ">=20" }, devDependencies: { eslint: "^9.0.0" } };
  return {
    "package.json": JSON.stringify(pkg, null, 2),
    "src/index.js": "console.log('Hello from " + name + "');\n",
    "test/index.test.js": "import test from 'node:test';\n",
    ".gitignore": "node_modules/\n.env\n",
    "README.md": "# " + name + "\n"
  };
}
const files = scaffold("task-cli");
console.log(Object.keys(files).sort().join("\n"));
console.log(JSON.parse(files["package.json"]).scripts.check);
