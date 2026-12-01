function label(name, currency = "USD") {
  console.log(name, currency);
}
label("Price");
label("Price", "EUR");
function noDefault(a, b) {
  console.log(a, b);
}
noDefault(1);
