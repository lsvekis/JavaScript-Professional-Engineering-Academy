// violations(modules, rules) where modules is { name: { layer, imports: [names] } } and rules is { layer: [layers it may import] }.
// Return "<from> (<layer>) may not import <to> (<layer>)" for each forbidden import, in module order then import order.
// Importing a module in the same layer is always allowed.
const rules = { ui: ["application"], application: ["domain", "data"], domain: [], data: ["domain"] };
const modules = {
  CartPage: { layer: "ui", imports: ["checkout", "cartRepo"] },
  checkout: { layer: "application", imports: ["Cart", "cartRepo"] },
  Cart: { layer: "domain", imports: ["prices", "checkout"] },
  prices: { layer: "domain", imports: [] },
  cartRepo: { layer: "data", imports: ["Cart"] }
};
for (const v of violations(modules, rules)) console.log(v);
