const items = ["a", "b", "c", "d", "e"];
function getPage(list, page, size) {
  return list.slice(page * size, page * size + size);
}
console.log(getPage(items, 1, 2).join(","));
