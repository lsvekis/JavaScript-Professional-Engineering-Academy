const active = new Set();
function openWidget(name) {
  const id = setInterval(() => {}, 1000);
  active.add(id);
  return { close() { clearInterval(id); active.delete(id); console.log("closed " + name); } };
}
for (const n of ["a", "b", "c"]) openWidget(n).close();
console.log("active timers after close: " + active.size);
for (const id of active) clearInterval(id);
