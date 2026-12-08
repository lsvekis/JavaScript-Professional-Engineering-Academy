function createPromptLibrary() {
  const items = new Map();
  const get = (name) => { const t = items.get(name); if (!t) throw new Error("Unknown template " + name); return t; };
  return {
    add(name, template) { if (items.has(name)) throw new Error("Template " + name + " exists"); items.set(name, { template, outcomes: [] }); },
    render(name, values) {
      const { template } = get(name);
      const keys = [...new Set([...template.matchAll(/\{(\w+)\}/g)].map((m) => m[1]))];
      const missing = keys.filter((k) => values[k] === undefined);
      if (missing.length) throw new Error("Missing values: " + missing.join(", "));
      return template.replace(/\{(\w+)\}/g, (_, k) => String(values[k]));
    },
    rate(name, accepted) { get(name).outcomes.push(Boolean(accepted)); },
    stats() {
      return [...items.entries()].sort(([a], [b]) => a.localeCompare(b)).map(([name, t]) => ({
        name, uses: t.outcomes.length,
        acceptance: t.outcomes.length ? Math.round((t.outcomes.filter(Boolean).length / t.outcomes.length) * 100) + "%" : "-"
      }));
    }
  };
}
const lib = createPromptLibrary();
lib.add("tests", "Write {count} unit tests for {fn} covering {edge}.");
lib.add("explain", "Explain this error for a {level} developer: {error}");
console.log(lib.render("tests", { count: 5, fn: "slugify", edge: "empty strings" }));
try { lib.render("explain", {}); } catch (e) { console.log(e.message); }
lib.rate("tests", true); lib.rate("tests", true); lib.rate("tests", false);
console.log(lib.stats());
