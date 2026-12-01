const form = document.querySelector("#todo");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const li = document.createElement("li");
  li.textContent = form.elements.task.value;
  document.querySelector("#list").append(li);
  form.reset();
});
form.elements.task.value = "Water plants";
form.requestSubmit();
console.log(document.querySelector("#list").textContent, JSON.stringify(form.elements.task.value));
