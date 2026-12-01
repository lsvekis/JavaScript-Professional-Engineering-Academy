function shippingLabel(order) {
  const name = order?.customer?.name ?? "Guest";
  const city = order?.customer?.address?.city ?? "No address";
  return `${name}, ${city}`;
}
console.log(shippingLabel({ customer: { name: "Ada", address: { city: "York" } } }));
console.log(shippingLabel({ customer: { name: "Alan" } }));
