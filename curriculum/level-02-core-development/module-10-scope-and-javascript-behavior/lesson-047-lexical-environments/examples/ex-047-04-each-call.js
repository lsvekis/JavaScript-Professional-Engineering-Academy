let calls = 0;
function makeId(prefix) {
  calls += 1;
  const id = `${prefix}-${calls}`;
  return id;
}
console.log(makeId("user"), makeId("order"));
console.log(calls);
