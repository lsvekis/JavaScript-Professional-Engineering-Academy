const fs = academy.fs({ "downloads/photo.jpg": "x", "downloads/notes.txt": "y", "downloads/report.pdf": "z", "downloads/scan.JPG": "w" });
const path = academy.path;
async function organize(dir) {
  for (const entry of await fs.readdir(dir, { withFileTypes: true })) {
    if (!entry.isFile()) continue;
    const ext = path.extname(entry.name).slice(1).toLowerCase() || "other";
    await fs.mkdir(path.join(dir, ext), { recursive: true });
    await fs.rename(path.join(dir, entry.name), path.join(dir, ext, entry.name));
  }
}
organize("downloads").then(() => console.log(fs.tree()));
