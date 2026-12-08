async function stats(fs, file) {
  const text = await fs.readFile(file, "utf8");
  const body = text.endsWith("\n") ? text.slice(0, -1) : text;
  return { lines: body === "" ? 0 : body.split("\n").length, words: text.split(/\s+/).filter(Boolean).length, chars: text.length };
}
const fs = academy.fs({ "poem.txt": "Roses are red\nViolets are blue\n" });
stats(fs, "poem.txt").then((s) => console.log(`poem.txt: ${s.lines} lines, ${s.words} words, ${s.chars} chars`));
