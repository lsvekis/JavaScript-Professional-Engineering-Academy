const process = academy.process({ script: "convert.js", args: ["data.xml"] });
const file = process.argv[2];
if (!file.endsWith(".csv")) {
  console.log("Only .csv files are supported");
}
console.log("exit code:", process.exitCode ?? 0);
