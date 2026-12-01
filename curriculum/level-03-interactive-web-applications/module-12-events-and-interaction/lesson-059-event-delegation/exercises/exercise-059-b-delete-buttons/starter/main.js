const tags = document.querySelector("#tags");
// TODO: one listener on #tags; when a .del button is clicked, remove its li
tags.querySelectorAll(".del")[0].click();
console.log(tags.children.length, tags.firstElementChild.firstChild.textContent.trim());
