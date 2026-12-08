const fs = academy.fs({ "config.json": "{\"port\": 8080}" });
let port = 3000;
fs.readFile("config.json", "utf8").then((text) => { port = JSON.parse(text).port; });
console.log("listening on", port);
