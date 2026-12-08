const wall = document.querySelector("#wall");
const message = document.querySelector("#msg").value;
const li = document.createElement("li");
li.textContent = message;
wall.append(li);
console.log("images on the wall:", wall.querySelectorAll("img").length);
