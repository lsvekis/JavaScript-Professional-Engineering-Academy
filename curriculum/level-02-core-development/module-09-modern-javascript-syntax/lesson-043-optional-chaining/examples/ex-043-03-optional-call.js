const plugins = [
  { name: "spellcheck", init() { return "spellcheck ready"; } },
  { name: "theme" }
];
for (const p of plugins) {
  console.log(p.name, p.init?.() ?? "no init");
}
