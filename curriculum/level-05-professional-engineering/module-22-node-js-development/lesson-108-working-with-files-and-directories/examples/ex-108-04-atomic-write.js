const fs = academy.fs({ "data/stock.json": "{\"pens\":10}" });
async function writeJsonAtomic(file, data) {
  const tmp = file + ".tmp";
  await fs.writeFile(tmp, JSON.stringify(data, null, 2));
  await fs.rename(tmp, file);
}
(async () => {
  const stock = JSON.parse(await fs.readFile("data/stock.json", "utf8"));
  stock.pens -= 3;
  await writeJsonAtomic("data/stock.json", stock);
  console.log(await fs.readdir("data"));
  console.log((await fs.readFile("data/stock.json", "utf8")).replace(/\s+/g, " "));
})();
