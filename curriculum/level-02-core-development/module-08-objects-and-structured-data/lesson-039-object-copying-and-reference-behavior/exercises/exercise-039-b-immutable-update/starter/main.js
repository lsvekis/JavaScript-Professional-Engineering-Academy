const state = { user: { name: "Ada", theme: "light" }, cart: [1, 2] };
// TODO: create next with user.theme = "dark" without changing state
console.log(state.user.theme, next.user.theme, next.cart === state.cart);
