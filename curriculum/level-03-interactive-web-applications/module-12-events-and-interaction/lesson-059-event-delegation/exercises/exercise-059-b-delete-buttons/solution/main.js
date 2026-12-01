const tags = document.querySelector("#tags");
tags.addEventListener("click", (event) => {
  const button = event.target.closest(".del");
  if (!button) return;
  button.closest("li").remove();
});
tags.querySelectorAll(".del")[0].click();
console.log(tags.children.length, tags.firstElementChild.firstChild.textContent.trim());
