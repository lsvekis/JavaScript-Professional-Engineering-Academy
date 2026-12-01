const state = { user: { name: "Ada", theme: "light" }, cart: [1, 2] };
const next = { ...state, user: { ...state.user, theme: "dark" } };
console.log(state.user.theme, next.user.theme, next.cart === state.cart);
