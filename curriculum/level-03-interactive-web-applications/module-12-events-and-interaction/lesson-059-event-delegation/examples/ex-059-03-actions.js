const cart = document.querySelector("#cart");
const qty = { 7: 1 };
const actions = {
  inc: (id) => { qty[id]++; console.log("qty", qty[id]); },
  remove: (id) => { delete qty[id]; console.log("removed", id); }
};
cart.addEventListener("click", (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const id = button.closest("li").dataset.id;
  actions[button.dataset.action](id);
});
cart.querySelector('[data-action="inc"]').click();
cart.querySelector('[data-action="remove"]').click();
console.log(JSON.stringify(qty));
