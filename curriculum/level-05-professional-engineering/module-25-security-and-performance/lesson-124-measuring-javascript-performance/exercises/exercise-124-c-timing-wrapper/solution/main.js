function timed(name, fn, clock = () => performance.now()) {
  const durations = [];
  const record = (d) => durations.push(d);
  function wrapper(...args) {
    const start = clock();
    const result = fn.apply(this, args);
    if (result && typeof result.then === "function") return result.finally(() => record(clock() - start));
    record(clock() - start);
    return result;
  }
  wrapper.stats = () => {
    const sorted = [...durations].sort((a, b) => a - b);
    return { name, calls: sorted.length, median: sorted.length ? sorted[Math.max(1, Math.ceil(sorted.length / 2)) - 1] : null, max: sorted.length ? sorted.at(-1) : null };
  };
  return wrapper;
}
let now = 0;
const clock = () => now;
const slowAdd = timed("add", (a, b) => { now += a; return a + b; }, clock);
console.log(slowAdd(5, 1), slowAdd(2, 2), slowAdd(9, 0));
console.log(JSON.stringify(slowAdd.stats()));
const fetchUser = timed("fetchUser", async (id) => { now += 40; return { id }; }, clock);
fetchUser(7).then((u) => console.log(u.id, JSON.stringify(fetchUser.stats())));
