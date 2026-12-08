const classes = ["Yoga basics", "Power yoga", "Spin", "Pilates", "Yin yoga"];
const results = document.getElementById("results");
const status = document.getElementById("status");
function search(term) {
  const found = classes.filter((c) => c.toLowerCase().includes(term.toLowerCase()));
  results.replaceChildren(...found.map((c) => Object.assign(document.createElement("li"), { textContent: c })));
  status.textContent = found.length + (found.length === 1 ? " class found" : " classes found");
}
search("yoga");
console.log(status.getAttribute("aria-live"), "|", status.textContent, "|", results.children.length, "items");
search("spin");
console.log(status.textContent);
