const layerOf = { "ui/BookingPage": "ui", "app/bookClass": "application", "domain/Booking": "domain", "data/bookingRepo": "data" };
const order = ["ui", "application", "domain", "data"];
const imports = [
  ["ui/BookingPage", "app/bookClass"],
  ["app/bookClass", "domain/Booking"],
  ["app/bookClass", "data/bookingRepo"],
  ["domain/Booking", "ui/BookingPage"],
  ["data/bookingRepo", "domain/Booking"]
];
for (const [from, to] of imports) {
  const ok = order.indexOf(layerOf[to]) > order.indexOf(layerOf[from]) || (layerOf[from] === "data" && layerOf[to] === "domain");
  console.log(ok ? "ok  " : "BAD ", from, "->", to);
}
