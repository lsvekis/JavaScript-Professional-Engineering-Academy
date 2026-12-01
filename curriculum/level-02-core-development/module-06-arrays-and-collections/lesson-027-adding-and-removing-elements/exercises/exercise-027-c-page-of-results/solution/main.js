const results = ["r1", "r2", "r3", "r4", "r5", "r6", "r7"];
const PAGE_SIZE = 3;
function getPage(list, page, size) {
  const start = (page - 1) * size;
  return list.slice(start, start + size);
}
for (let p = 1; p <= 3; p++) console.log(getPage(results, p, PAGE_SIZE).join(","));
