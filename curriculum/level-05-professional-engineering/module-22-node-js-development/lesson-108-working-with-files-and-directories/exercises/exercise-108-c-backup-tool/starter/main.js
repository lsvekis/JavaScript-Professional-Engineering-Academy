// backup(fs, srcDir, destDir) copies every .txt or .md file in srcDir (not subfolders) into destDir.
//  - create destDir if needed
//  - skip a file if destDir already has a file with the same name AND the same content
//  - resolve to { copied: [names], skipped: [names] } (names sorted)
const fs = academy.fs({
  "notes/a.md": "alpha", "notes/b.txt": "beta", "notes/c.png": "img",
  "backup/2026-12-07/a.md": "alpha"
});
backup(fs, "notes", "backup/2026-12-07").then((r) => console.log(JSON.stringify(r)));
