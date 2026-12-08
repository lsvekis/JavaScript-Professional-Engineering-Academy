const process = academy.process({ script: "convert.js", args: ["data.xml"] });
const file = process.argv[2];
if (!file.endsWith(".csv")) {
  console.error("Only .csv files are supported");
  process.exitCode = 1;
}
console.log("exit code:", process.exitCode ?? 0);
