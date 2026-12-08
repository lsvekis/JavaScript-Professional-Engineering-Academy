const fs = academy.fs({ "settings.json": "{\"theme\":\"dark\"}" });
async function loadJson(file, fallback) {
  try {
    return JSON.parse(await fs.readFile(file, "utf8"));
  } catch (error) {
    if (error.code === "ENOENT") return fallback;
    throw error;
  }
}
(async () => {
  console.log(await loadJson("settings.json", {}));
  console.log(await loadJson("missing.json", { theme: "light" }));
  try { await fs.readFile("missing.json", "utf8"); } catch (e) { console.log(e.code, "-", e.message); }
})();
