// Build an array called trace by pushing labels in the order they run:
// a synchronous "sync", a timer "task", a promise then "micro",
// and an async function that pushes "async start" then awaits and pushes "async end".
// After everything has run (await a 10 ms timer), print trace.join(", ").
// Expected: sync, async start, micro, async end, task
const trace = [];
