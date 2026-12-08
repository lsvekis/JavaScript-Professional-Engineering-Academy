const root = { size: 10, children: [{ size: 20, children: [] }, { size: 30, children: [] }] };
function totalSize(folder) {
  let sum = folder.size;
  for (const child of folder.children) sum += totalSize(folder);
  return sum;
}
let total;
try { total = totalSize(root); } catch (e) { total = e.name; }
console.log(`Total: ${total}`);
