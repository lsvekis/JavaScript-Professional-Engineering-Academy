const items = ["a", "b", "c", "d", "e"];
function getPage(list, page, size) {
  return list.slice((page - 1) * size, page * size);
}
console.log(getPage(items, 1, 2).join(","));
