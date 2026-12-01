const list = document.querySelector("#list");
const li = document.createElement("li");
li.textContent = "Book dentist";
console.log(list.children.length);
list.append(li);
console.log(list.children.length, list.lastElementChild.textContent);
