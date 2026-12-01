document.querySelectorAll("li[data-price]").forEach((li) => {
  if (Number(li.dataset.price) > 10) li.classList.add("expensive");
});
