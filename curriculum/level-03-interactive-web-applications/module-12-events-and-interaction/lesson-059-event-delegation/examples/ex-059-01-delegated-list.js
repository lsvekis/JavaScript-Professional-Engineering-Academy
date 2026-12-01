const todos = document.querySelector("#todos");
todos.addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (!item) return;
  console.log("Clicked item", item.dataset.id);
});
todos.querySelector("b").click();
todos.children[1].click();
