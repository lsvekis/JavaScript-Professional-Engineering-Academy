const form = document.querySelector("#comment");
const list = document.querySelector("#comments");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = form.elements.text.value.trim();
  if (!text) return;
  const li = document.createElement("li");
  li.textContent = text;
  list.append(li);
  form.reset();
});
form.elements.text.value = "  Nice post! ";
form.requestSubmit();
form.requestSubmit();
console.log(list.children.length);
