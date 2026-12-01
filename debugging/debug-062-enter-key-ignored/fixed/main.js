const form = document.getElementById("f");
const list = document.getElementById("list");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const li = document.createElement("li");
  li.textContent = form.elements.entry.value;
  list.append(li);
});
form.requestSubmit();
console.log("Items: " + list.children.length);
