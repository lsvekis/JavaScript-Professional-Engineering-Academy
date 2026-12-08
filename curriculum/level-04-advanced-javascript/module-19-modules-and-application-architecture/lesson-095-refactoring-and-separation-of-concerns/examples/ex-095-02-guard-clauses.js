function canCheckoutNested(cart, user) {
  if (user) {
    if (cart.items.length > 0) {
      if (!user.blocked) { return "ok"; } else { return "account blocked"; }
    } else { return "cart is empty"; }
  } else { return "please sign in"; }
}
function canCheckout(cart, user) {
  if (!user) return "please sign in";
  if (cart.items.length === 0) return "cart is empty";
  if (user.blocked) return "account blocked";
  return "ok";
}
const cases = [[{ items: [1] }, null], [{ items: [] }, {}], [{ items: [1] }, { blocked: true }], [{ items: [1] }, {}]];
for (const [cart, user] of cases) console.log(canCheckout(cart, user), canCheckout(cart, user) === canCheckoutNested(cart, user));
