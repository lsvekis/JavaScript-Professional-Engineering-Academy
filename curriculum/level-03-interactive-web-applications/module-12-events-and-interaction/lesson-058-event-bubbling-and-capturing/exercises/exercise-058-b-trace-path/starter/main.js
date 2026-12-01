const path = [];
for (const id of ["a", "b", "c"]) {
  const el = document.getElementById(id);
  // TODO: add a capture listener that pushes id + ":down"
  // TODO: add a bubble listener that pushes id + ":up"
}
document.getElementById("c").click();
console.log(path.join(" "));
