function debounce(fn, ms) {
  let timer = null;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
const search = debounce((text) => console.log("Searching for: " + text), 40);
search("j");
search("ja");
search("jav");
setTimeout(() => search("java"), 10);
