const wall = document.querySelector("#wall");
const message = document.querySelector("#msg").value;
wall.innerHTML += "<li>" + message + "</li>";
console.log("images on the wall:", wall.querySelectorAll("img").length);
