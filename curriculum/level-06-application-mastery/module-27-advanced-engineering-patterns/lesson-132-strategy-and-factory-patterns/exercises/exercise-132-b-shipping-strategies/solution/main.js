const strategies = {
  standard: (kg) => 4 + kg * 0.5,
  express: (kg) => 12 + kg,
  pickup: () => 0
};
function shippingCost(method, kg) {
  const s = strategies[method];
  if (!s) throw new Error("Unknown method: " + method);
  return s(kg);
}
for (const m of ["standard", "express", "pickup"]) console.log(m, shippingCost(m, 6));
