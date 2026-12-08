const fs = academy.fs({ "app.log": "" });
async function log(message) {
  await fs.appendFile("app.log", message + "\n");
}
(async () => {
  await log("started");
  await log("user signed in");
  await log("stopped");
  console.log((await fs.readFile("app.log", "utf8")).trim().split("\n"));
})();
