// timed(name, fn, clock) returns a wrapper with the same behaviour as fn (sync or async) that records
// the duration of every call using clock() (milliseconds). timed.report() is NOT needed; instead:
//   wrapper.stats() returns { name, calls, median, max } of recorded durations (median: nearest-rank p50)
// The clock is injected so tests are deterministic.
let now = 0;
const clock = () => now;
const slowAdd = timed("add", (a, b) => { now += a; return a + b; }, clock);
console.log(slowAdd(5, 1), slowAdd(2, 2), slowAdd(9, 0));
console.log(JSON.stringify(slowAdd.stats()));
const fetchUser = timed("fetchUser", async (id) => { now += 40; return { id }; }, clock);
fetchUser(7).then((u) => console.log(u.id, JSON.stringify(fetchUser.stats())));
