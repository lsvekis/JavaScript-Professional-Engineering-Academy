function createStore(initial) {
  let value = initial;
  const observers = new Set();
  return {
    get: () => value,
    set(next) { const prev = value; value = next; for (const fn of [...observers]) fn(next, prev); },
    subscribe(fn) { observers.add(fn); return () => observers.delete(fn); }
  };
}
const seats = createStore(12);
const stop = seats.subscribe((now, before) => console.log("seats", before, "->", now));
seats.set(11);
seats.set(10);
stop();
seats.set(9);
console.log("final", seats.get());
