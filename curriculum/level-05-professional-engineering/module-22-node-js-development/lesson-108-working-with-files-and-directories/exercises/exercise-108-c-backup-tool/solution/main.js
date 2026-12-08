async function backup(fs, srcDir, destDir) {
  const path = academy.path;
  await fs.mkdir(destDir, { recursive: true });
  const copied = [], skipped = [];
  for (const name of await fs.readdir(srcDir)) {
    if (!/\.(txt|md)$/.test(name)) continue;
    const text = await fs.readFile(path.join(srcDir, name), "utf8");
    let existing = null;
    try { existing = await fs.readFile(path.join(destDir, name), "utf8"); } catch (e) { if (e.code !== "ENOENT") throw e; }
    if (existing === text) { skipped.push(name); continue; }
    await fs.writeFile(path.join(destDir, name), text);
    copied.push(name);
  }
  return { copied: copied.sort(), skipped: skipped.sort() };
}
const fs = academy.fs({
  "notes/a.md": "alpha", "notes/b.txt": "beta", "notes/c.png": "img",
  "backup/2026-12-07/a.md": "alpha"
});
backup(fs, "notes", "backup/2026-12-07").then((r) => console.log(JSON.stringify(r)));
