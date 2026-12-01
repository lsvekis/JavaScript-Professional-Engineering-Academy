let rating = 0;
const stars = document.querySelector("#stars");
stars.addEventListener("click", (event) => {
  const star = event.target.closest("[data-value]");
  if (!star) return;
  rating = Number(star.dataset.value);
  for (const s of stars.children) s.textContent = Number(s.dataset.value) <= rating ? "★" : "☆";
});
stars.children[2].click();
console.log([...stars.children].map((s) => s.textContent).join(""));
