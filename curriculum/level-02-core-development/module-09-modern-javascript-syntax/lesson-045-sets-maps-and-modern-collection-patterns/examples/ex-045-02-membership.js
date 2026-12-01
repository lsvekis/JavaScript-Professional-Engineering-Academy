const taken = new Set(["ada", "grace", "linus"]);
for (const name of ["alan", "grace"]) {
  console.log(name, taken.has(name) ? "taken" : "available");
}
taken.add("alan");
console.log(taken.size);
