// missingVars(exampleText, env) returns the names listed in .env.example (NAME=... lines, ignoring comments)
// that are undefined or empty in env, in file order.
const example = "# copy to .env\nPORT=3000\nDATABASE_URL=\nAPI_KEY=your-key-here\n# optional\nLOG_LEVEL=info";
const env = { PORT: "8080", API_KEY: "", LOG_LEVEL: "debug" };
console.log(missingVars(example, env));
