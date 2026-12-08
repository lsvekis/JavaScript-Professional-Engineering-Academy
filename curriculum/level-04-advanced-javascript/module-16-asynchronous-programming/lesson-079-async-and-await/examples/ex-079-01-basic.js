const later = (ms, value) => new Promise((r) => setTimeout(() => r(value), ms));
async function loadProfile() {
  const name = await later(10, "Ada");
  const plan = await later(10, "Pro");
  return name + " (" + plan + ")";
}
const result = loadProfile();
console.log(result instanceof Promise);
console.log(await result);
