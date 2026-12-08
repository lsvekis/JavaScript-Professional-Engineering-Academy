async function folderSize(fs, dir) {
  let total = 0;
  for (const entry of await fs.readdir(dir, { withFileTypes: true })) {
    const full = academy.path.join(dir, entry.name);
    total += entry.isDirectory() ? await folderSize(fs, full) : (await fs.stat(full)).size;
  }
  return total;
}
const fs = academy.fs({ "site/index.html": "<h1>Hi</h1>", "site/css/main.css": "body{}", "site/js/app.js": "go();", "site/js/lib/x.js": "1" });
folderSize(fs, "site").then((n) => console.log("site:", n, "bytes"));
