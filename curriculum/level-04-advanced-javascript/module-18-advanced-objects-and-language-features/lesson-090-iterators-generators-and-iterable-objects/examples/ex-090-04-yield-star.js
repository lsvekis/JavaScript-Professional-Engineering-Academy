const menu = { label: "Home", children: [
  { label: "Shop", children: [{ label: "Lamps", children: [] }, { label: "Pens", children: [] }] },
  { label: "About", children: [] }
] };
function* walk(node, depth = 0) {
  yield "  ".repeat(depth) + node.label;
  for (const child of node.children) yield* walk(child, depth + 1);
}
for (const line of walk(menu)) console.log(line);
