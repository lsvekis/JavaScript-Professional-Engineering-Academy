const tasks = [{ title: "Report", done: true }, { title: "Slides", done: false }];
const pending = (list) => list.filter((t) => !t.done);
function renderList(el, items) {
  el.replaceChildren(...items.map((t) => Object.assign(document.createElement("li"), { textContent: t.title })));
}
function renderTable(el, items) {
  el.replaceChildren(...items.map((t) => {
    const tr = document.createElement("tr");
    tr.append(Object.assign(document.createElement("td"), { textContent: t.title }), Object.assign(document.createElement("td"), { textContent: "pending" }));
    return tr;
  }));
}
renderList(document.querySelector("#list"), pending(tasks));
renderTable(document.querySelector("#table"), pending(tasks));
console.log(document.querySelector("#list").textContent, "|", document.querySelector("#table").textContent);
