async function toggleTodo(id) {
  const url = "https://api.example.com/todos/" + id;
  const todo = await (await fetch(url)).json();
  const res = await fetch(url, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ done: !todo.done })
  });
  const t = await res.json();
  return t.title + ": " + (t.done ? "done" : "not done");
}
console.log(await toggleTodo(1));
console.log(await toggleTodo(2));
