function renderTodos(list, todos) {
  const items = todos.map((t) => {
    const li = document.createElement("li");
    li.textContent = t.done ? `✓ ${t.text}` : t.text;
    if (t.done) li.classList.add("done");
    return li;
  });
  list.replaceChildren(...items);
  return items.length;
}
const list = document.querySelector("#todos");
const todos = [{ text: "Pay rent", done: true }, { text: "Call Sam", done: false }];
renderTodos(list, todos);
renderTodos(list, todos);
console.log(document.querySelectorAll("#todos li").length);
