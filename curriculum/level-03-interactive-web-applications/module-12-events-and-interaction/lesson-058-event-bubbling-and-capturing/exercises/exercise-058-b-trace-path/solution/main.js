const path = [];
for (const id of ["a", "b", "c"]) {
  const el = document.getElementById(id);
  el.addEventListener("click", () => path.push(id + ":down"), { capture: true });
  el.addEventListener("click", () => path.push(id + ":up"));
}
document.getElementById("c").click();
console.log(path.join(" "));
