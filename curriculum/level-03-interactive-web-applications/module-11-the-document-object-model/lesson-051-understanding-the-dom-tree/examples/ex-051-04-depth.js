function depth(el) {
  let d = 0;
  while (el.parentElement) {
    d++;
    el = el.parentElement;
  }
  return d;
}
console.log(document.documentElement.tagName);
console.log(document.body.children.length);
console.log(depth(document.querySelector("p")));
