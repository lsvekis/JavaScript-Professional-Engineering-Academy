const state = { classes: [{ id: 1, title: "Yoga", left: 1 }, { id: 2, title: "Spin", left: 0 }], message: "" };
const list = document.getElementById("classes");
const status = document.getElementById("status");
function render() {
  list.replaceChildren(...state.classes.map((c) => {
    const li = document.createElement("li");
    const button = Object.assign(document.createElement("button"), { textContent: c.left ? "Book " + c.title : c.title + " (full)", disabled: c.left === 0 });
    button.dataset.id = c.id;
    li.append(button);
    return li;
  }));
  status.textContent = state.message;
}
list.addEventListener("click", (e) => {
  const id = Number(e.target.closest("button")?.dataset.id);
  const c = state.classes.find((x) => x.id === id);
  if (!c || c.left === 0) return;
  c.left -= 1;
  state.message = "Booked " + c.title;
  render();
});
render();
list.querySelector("button").click();
console.log([...list.querySelectorAll("button")].map((b) => b.textContent + (b.disabled ? " [disabled]" : "")));
console.log(status.textContent);
