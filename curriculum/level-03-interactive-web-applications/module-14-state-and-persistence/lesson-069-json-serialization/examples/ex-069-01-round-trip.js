const cart = [{ id: "lamp", qty: 2 }, { id: "mug", qty: 1 }];
localStorage.setItem("cart", JSON.stringify(cart));
console.log(localStorage.getItem("cart"));
const loaded = JSON.parse(localStorage.getItem("cart"));
console.log(loaded.length, loaded[1].id, loaded === cart);
