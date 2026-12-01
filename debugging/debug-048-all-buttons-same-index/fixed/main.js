const handlers = [];
for (let i = 0; i < 3; i++) {
  handlers.push(() => `open ${i}`);
}
const results = handlers.map((h) => h());
console.log(results.join(", "));
