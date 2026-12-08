function createCounterService({ store }) {
  return { increment: (key) => { const n = (store.get(key) ?? 0) + 1; store.set(key, n); return n; } };
}
const shared = new Map([["visits", 41]]);
const service = createCounterService({ store: shared });
console.log(service.increment("visits"));
console.log(service.increment("signups"));
console.log(shared.get("visits"), shared.get("signups"));
