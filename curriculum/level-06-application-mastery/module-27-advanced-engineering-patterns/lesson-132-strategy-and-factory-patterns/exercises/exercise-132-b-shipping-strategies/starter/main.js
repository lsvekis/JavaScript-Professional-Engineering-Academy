// Rewrite shippingCost using an object of strategies named standard, express and pickup.
// standard: 4 + 0.5 per kg; express: 12 + 1 per kg; pickup: 0. Unknown methods throw Error("Unknown method: <name>").
function shippingCost(method, kg) {
  if (method === "standard") return 4 + kg * 0.5;
  else if (method === "express") return 12 + kg;
  else if (method === "pickup") return 0;
}
for (const m of ["standard", "express", "pickup"]) console.log(m, shippingCost(m, 6));
