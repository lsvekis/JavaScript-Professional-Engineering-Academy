const form = document.getElementById("f");
const list = document.getElementById("list");
document.getElementById("add").addEventListener("click", (event) => {
  event.preventDefault();
  const li = document.createElement("li");
  li.textContent = form.elements.entry.value;
  list.append(li);
});
form.requestSubmit();
console.log("Items: " + list.children.length);
