function missingVars(exampleText, env) {
  return exampleText.split("\n").map((l) => l.trim()).filter((l) => l && !l.startsWith("#") && l.includes("="))
    .map((l) => l.slice(0, l.indexOf("=")).trim()).filter((name) => !env[name]);
}
const example = "# copy to .env\nPORT=3000\nDATABASE_URL=\nAPI_KEY=your-key-here\n# optional\nLOG_LEVEL=info";
const env = { PORT: "8080", API_KEY: "", LOG_LEVEL: "debug" };
console.log(missingVars(example, env));
