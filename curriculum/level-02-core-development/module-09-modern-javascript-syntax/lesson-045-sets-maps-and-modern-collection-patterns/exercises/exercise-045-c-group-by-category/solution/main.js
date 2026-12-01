function groupByCategory(items) {
  const groups = new Map();
  for (const { name, category } of items) {
    if (!groups.has(category)) groups.set(category, []);
    groups.get(category).push(name);
  }
  return groups;
}
function sharedTags(a, b) {
  const inB = new Set(b);
  return [...new Set(a)].filter((t) => inB.has(t));
}
console.log(groupByCategory([{ name: "Tea", category: "drink" }, { name: "Cake", category: "food" }, { name: "Juice", category: "drink" }]));
console.log(sharedTags(["js", "web", "js"], ["js", "css"]));
