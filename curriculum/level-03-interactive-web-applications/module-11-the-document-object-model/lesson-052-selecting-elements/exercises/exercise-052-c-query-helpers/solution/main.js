function textsOf(selector, root = document) {
  return [...root.querySelectorAll(selector)].map((el) => el.textContent.trim());
}
function countIn(sectionId, selector) {
  const section = document.getElementById(sectionId);
  if (!section) return 0;
  return section.querySelectorAll(selector).length;
}
console.log(textsOf(".task"));
console.log(countIn("todo", ".task"));
