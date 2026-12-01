const form = document.querySelector("#order");
function readOrder(form) {
  const { product, qty, ship, gift } = form.elements;
  return { product: product.value.trim(), qty: Number(qty.value), ship: ship.value, gift: gift.checked };
}
console.log(JSON.stringify(readOrder(form)));
