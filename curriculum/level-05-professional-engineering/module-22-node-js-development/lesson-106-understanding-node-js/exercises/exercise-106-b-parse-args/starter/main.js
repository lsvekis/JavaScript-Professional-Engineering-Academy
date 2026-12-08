// parseArgs(argv) skips the first two entries and returns { positional: [...], options: {...} }.
//   --name=value  -> options.name = "value"
//   --flag        -> options.flag = true
//   anything else -> positional
const process = academy.process({ script: "todo.js", args: ["add", "Buy milk", "--priority=high", "--dry-run"] });
const parsed = parseArgs(process.argv);
console.log(JSON.stringify(parsed));
