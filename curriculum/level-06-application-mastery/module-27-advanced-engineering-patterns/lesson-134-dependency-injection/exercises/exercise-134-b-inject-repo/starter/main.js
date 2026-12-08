// Refactor createCounterService so it receives { store } where store has get(key) and set(key, value).
// increment(key) adds 1 (missing keys start at 0) and returns the new value.
function createCounterService() {
  const store = new Map();        // hidden dependency
  return { increment: (key) => { const n = (store.get(key) ?? 0) + 1; store.set(key, n); return n; } };
}
const shared = new Map([["visits", 41]]);
const service = createCounterService({ store: shared });
console.log(service.increment("visits"));
console.log(service.increment("signups"));
console.log(shared.get("visits"), shared.get("signups"));
