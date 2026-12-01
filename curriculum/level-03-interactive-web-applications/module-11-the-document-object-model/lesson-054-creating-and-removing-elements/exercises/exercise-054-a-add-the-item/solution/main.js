const list = document.querySelector("#list");
const li = document.createElement("li");
li.textContent = "Eggs";
list.append(li);
console.log(list.children.length);
