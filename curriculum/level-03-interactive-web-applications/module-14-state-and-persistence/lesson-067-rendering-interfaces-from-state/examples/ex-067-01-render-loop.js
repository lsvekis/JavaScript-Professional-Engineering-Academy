const state = { tasks: ["Plan"] };
const tasks = document.querySelector("#tasks");
function render() {
  tasks.replaceChildren(...state.tasks.map((t) => {
    const li = document.createElement("li");
    li.textContent = t;
    return li;
  }));
}
document.querySelector("#add").addEventListener("click", () => {
  state.tasks.push("Task " + (state.tasks.length + 1));
  render();
});
render();
document.querySelector("#add").click();
document.querySelector("#add").click();
console.log([...tasks.children].map((li) => li.textContent).join(" | "));
