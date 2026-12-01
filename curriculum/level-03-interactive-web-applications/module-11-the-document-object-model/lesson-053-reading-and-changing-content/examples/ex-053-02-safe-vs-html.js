const name = "<b>Ada</b>";
document.querySelector("#a").textContent = name;
document.querySelector("#b").innerHTML = name;
console.log(document.querySelector("#a").textContent);
console.log(document.querySelector("#b").textContent);
console.log(document.querySelector("#b").children.length);
