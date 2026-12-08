// debounce(fn, ms) returns a function that delays calling fn until it has not been called for ms.
// fn receives the arguments of the LAST call. Each debounced function has its own timer.
const calls = [];
const save = debounce((text) => calls.push(text), 50);
save("a"); save("ab"); save("abc");
setTimeout(() => save("abcd"), 120);
await new Promise((r) => setTimeout(r, 250));
console.log(calls);
