function outline(el, depth = 0) {
  const lines = ["- ".repeat(depth) + el.tagName];
  for (const child of el.children) lines.push(...outline(child, depth + 1));
  return lines;
}
for (const line of outline(document.getElementById("page"))) console.log(line);
