const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const counter = await import(mod(`
  export let count = 0;
  export function increment() { count++; }
`));
console.log(counter.count);
counter.increment();
counter.increment();
console.log(counter.count);
try { counter.count = 100; } catch (e) { console.log(e.name + ": imports are read-only"); }
console.log(counter.count);
