async function main(process, fs) {
  const args = process.argv.slice(2);
  if (args.includes("--help") || args.length === 0) { process.stdout.write("usage: wordcount <file> [--top=N]\n"); return; }
  const file = args.find((a) => !a.startsWith("--"));
  const top = Number((args.find((a) => a.startsWith("--top=")) || "--top=3").split("=")[1]);
  if (!Number.isInteger(top) || top < 1) { process.stderr.write("error: --top must be a positive whole number\n"); process.exitCode = 2; return; }
  let text;
  try { text = await fs.readFile(file, "utf8"); }
  catch (e) { process.stderr.write("error: cannot read " + file + " (" + e.code + ")\n"); process.exitCode = 1; return; }
  const counts = {};
  for (const w of text.toLowerCase().match(/[a-z']+/g) || []) counts[w] = (counts[w] || 0) + 1;
  Object.entries(counts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, top).forEach(([w, n]) => process.stdout.write(w + " " + n + "\n"));
}
const fs = academy.fs({ "story.txt": "The cat saw the dog. The dog saw a bird." });
(async () => {
  for (const args of [["story.txt", "--top=2"], ["nope.txt"], ["story.txt", "--top=zero"]]) {
    const p = academy.process({ script: "wordcount.js", args });
    await main(p, fs);
    console.log("exit", p.exitCode ?? 0);
  }
})();
