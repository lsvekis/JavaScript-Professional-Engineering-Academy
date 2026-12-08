// parseOptions(args, schema) -> { values, positionals }
// schema: { name: { type: "boolean" | "string", short?: "x", default?: any } }
//  --name, -x            boolean true
//  --name=value, --name value, -x value   for strings
//  unknown option -> throw Error("Unknown option: <arg>")
const schema = { json: { type: "boolean", short: "j", default: false }, limit: { type: "string", short: "n", default: "10" } };
console.log(JSON.stringify(parseOptions(["report.csv", "-j", "--limit", "5"], schema)));
