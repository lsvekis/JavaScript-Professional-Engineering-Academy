const fs = academy.fs({ "notes.txt": "" });
const path = academy.path;
async function save(file, text) {
  await fs.mkdir(path.dirname(file), { recursive: true });
  await fs.writeFile(file, text);
  console.log("saved " + file);
}
save(path.join("reports", "2026", "december.txt"), "Sales: 12").catch((e) => console.log(e.message));
