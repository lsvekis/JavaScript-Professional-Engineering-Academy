function createBreaker(fn, { threshold = 3, coolDown = 1000, clock = Date.now } = {}) {
  let failures = 0, openedAt = null;
  return function call(...args) {
    if (openedAt !== null) {
      if (clock() - openedAt < coolDown) return "fast fail (open)";
      openedAt = null;                       // half-open: let one try through
    }
    try { const r = fn(...args); failures = 0; return r; }
    catch (e) { failures++; if (failures >= threshold) openedAt = clock(); return "failed: " + e.message; }
  };
}
let t = 0, healthy = false;
const service = () => { if (!healthy) throw new Error("503"); return "ok"; };
const call = createBreaker(service, { clock: () => t });
for (let i = 0; i < 5; i++) console.log("t=" + t, call());
t = 1500; healthy = true;
console.log("t=" + t, call());
