function parseArgs(argv) {
  const positional = [], options = {};
  for (const arg of argv.slice(2)) {
    if (arg.startsWith("--")) {
      const [key, ...rest] = arg.slice(2).split("=");
      options[key] = rest.length ? rest.join("=") : true;
    } else positional.push(arg);
  }
  return { positional, options };
}
const process = academy.process({ script: "todo.js", args: ["add", "Buy milk", "--priority=high", "--dry-run"] });
const parsed = parseArgs(process.argv);
console.log(JSON.stringify(parsed));
