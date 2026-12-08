const fs = academy.fs({ "config.json": "{\"port\": 8080}" });
async function start() {
  let port = 3000;
  const text = await fs.readFile("config.json", "utf8");
  port = JSON.parse(text).port;
  console.log("listening on", port);
}
start();
