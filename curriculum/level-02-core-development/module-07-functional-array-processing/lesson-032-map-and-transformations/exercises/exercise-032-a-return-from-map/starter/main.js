const names = ["ada", "grace"];
const capitalised = names.map((n) => {
  n[0].toUpperCase() + n.slice(1);
});
console.log(capitalised);
