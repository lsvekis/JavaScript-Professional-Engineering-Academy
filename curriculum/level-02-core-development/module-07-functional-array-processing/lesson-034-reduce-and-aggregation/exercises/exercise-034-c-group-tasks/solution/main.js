const tasks = [
  { title: "Design", owner: "Ada" },
  { title: "Build", owner: "Linus" },
  { title: "Test", owner: "Ada" },
  { title: "Ship", owner: "Grace" }
];
function groupBy(list, key) {
  return list.reduce((acc, t) => {
    if (!acc[t[key]]) acc[t[key]] = [];
    acc[t[key]].push(t.title);
    return acc;
  }, {});
}
const groups = groupBy(tasks, "owner");
for (const [owner, titles] of Object.entries(groups)) console.log(`${owner}: ${titles.join(", ")}`);
