function parseOptions(args, schema) {
  const values = {}, positionals = [], byShort = {};
  for (const [name, rule] of Object.entries(schema)) { if ("default" in rule) values[name] = rule.default; if (rule.short) byShort[rule.short] = name; }
  let i = 0;
  while (i < args.length) {
    const arg = args[i++];
    if (!arg.startsWith("-")) { positionals.push(arg); continue; }
    let name, inline;
    if (arg.startsWith("--")) { [name, inline] = arg.slice(2).split(/=(.*)/s); } else name = byShort[arg.slice(1)];
    const rule = schema[name];
    if (!rule) throw new Error("Unknown option: " + arg);
    if (rule.type === "boolean") values[name] = true;
    else values[name] = inline !== undefined ? inline : args[i++];
  }
  return { values, positionals };
}
const schema = { json: { type: "boolean", short: "j", default: false }, limit: { type: "string", short: "n", default: "10" } };
console.log(JSON.stringify(parseOptions(["report.csv", "-j", "--limit", "5"], schema)));
