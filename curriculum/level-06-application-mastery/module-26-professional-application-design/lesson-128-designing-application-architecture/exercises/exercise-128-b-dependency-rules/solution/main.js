function violations(modules, rules) {
  const out = [];
  for (const [name, m] of Object.entries(modules)) for (const dep of m.imports) {
    const to = modules[dep].layer;
    if (to !== m.layer && !rules[m.layer].includes(to)) out.push(`${name} (${m.layer}) may not import ${dep} (${to})`);
  }
  return out;
}
const rules = { ui: ["application"], application: ["domain", "data"], domain: [], data: ["domain"] };
const modules = {
  CartPage: { layer: "ui", imports: ["checkout", "cartRepo"] },
  checkout: { layer: "application", imports: ["Cart", "cartRepo"] },
  Cart: { layer: "domain", imports: ["prices", "checkout"] },
  prices: { layer: "domain", imports: [] },
  cartRepo: { layer: "data", imports: ["Cart"] }
};
for (const v of violations(modules, rules)) console.log(v);
