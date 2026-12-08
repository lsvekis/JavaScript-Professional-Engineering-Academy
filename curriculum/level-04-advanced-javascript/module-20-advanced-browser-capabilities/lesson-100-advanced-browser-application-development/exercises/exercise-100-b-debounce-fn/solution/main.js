function debounce(fn, ms) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
const calls = [];
const save = debounce((text) => calls.push(text), 50);
save("a"); save("ab"); save("abc");
setTimeout(() => save("abcd"), 120);
await new Promise((r) => setTimeout(r, 250));
console.log(calls);
