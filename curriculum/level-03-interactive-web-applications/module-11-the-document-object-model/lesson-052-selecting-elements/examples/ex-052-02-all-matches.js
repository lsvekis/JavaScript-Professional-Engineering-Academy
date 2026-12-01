const items = document.querySelectorAll(".item");
console.log(items.length);
items.forEach((li) => console.log(li.textContent));
console.log(document.querySelectorAll(".sold-out").length);
